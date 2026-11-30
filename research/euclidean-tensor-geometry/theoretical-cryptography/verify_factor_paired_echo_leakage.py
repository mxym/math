from itertools import combinations
from math import comb,sqrt,isqrt
from fractions import Fraction as F
from time import perf_counter,process_time
from statistics import median
from random import Random
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import gamma
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError('ordinary Python mode required')

def TAPE(n,M,d):
    G=[]
    for j in range(d):
        if j&1:G.append(('D',tuple(tuple(g) for g in M[j%len(M)])))
        else:G.extend(('R',sum(1<<w for w in g)) for g in M[j%len(M)])
    return G+[('X',1<<(n//2))]+G[::-1]

def LABELS(n):
    t=n//2;w=max(k for k in range(n) if 2*sum(comb(n-1,i) for i in range(k+1))<=1<<(n-2))
    H=[j for j in range(n) if j!=t]
    U=np.array([sum(1<<i for i in a) for k in range(w+1) for a in combinations(H,k)],dtype=np.int32)
    C=np.sort(np.r_[U,U^(1<<t)])
    return C,w

def PLAN(C,g,n,w):
    P,idx,ct=np.unique(C&~g,return_inverse=True,return_counts=True)
    s=1.-2.*(np.bitwise_count(C&g)&1)
    mask=(1<<n)-1-(1<<(n//2))
    xs=[0];j=g
    while j:xs.append(j);j=(j-1)&g
    H=np.bitwise_or(P[:,None],np.array(xs,dtype=np.int32)[None,:])
    missing=np.bitwise_count(H&mask)>w
    I,J=np.nonzero(missing)
    K=H[I,J];sort=K.argsort()
    K=K[sort];Q=I[sort]
    Sz=-.25*(1.-2.*(np.bitwise_count(K&g)&1))
    assert np.array_equal(np.bincount(Q,minlength=len(P)),8-ct)
    return idx,s,8-ct,K,Q,Sz

def PAIR(tape,a,b,iq,jq):
    u=iq.copy();fac=np.ones(len(u))
    for kind,x in tape[a+1:b]:
        if kind=='X':u^=x
        else:
            assert kind=='D'
            fac*=phase(u,x)
    _,i,j=np.intersect1d(u,jq,assume_unique=True,return_indices=True)
    return i,j,fac[i]

def solve(n,M,d):
    C,w=LABELS(n);tape=TAPE(n,M,d);A={x:PLAN(C,x,n,w) for s,x in set(tape) if s=='R'}
    phases={x:phase(C,x) for s,x in set(tape) if s=='D'}
    V=np.zeros(len(C));V[0]=1;Xflip=np.searchsorted(C,C^(1<<(n//2)))
    mar=[j for j,(c,x) in enumerate(tape) if c=='R']
    exact=[];P=[]
    for kind,x in tape:
        if kind=='D':V*=phases[x]
        elif kind=='X':V=V[Xflip]
        else:
            I,s,m,*_=A[x]
            z=np.bincount(I,weights=s*V,minlength=len(m))
            P.append(z);exact.append(float((z*z)@m)/16)
            V-=s*z[I]*.25
    L=len(exact)
    g=gamma(32*(L+1))
    p_err=g*(2+g)+gamma(3*len(C)+8)*(1+g)**2
    norms=[sqrt_up(F(s)+p_err) for s in exact]
    prefix=[F(0)]
    for u in norms:prefix.append(prefix[-1]+u)
    far=sum(norms[i]*prefix[L-i-2] for i in range(L-2))
    # Palindrome: the dual defect at j is the primal defect at L-1-j.
    covered=[];near_charge=F(0);cache={}
    for p in range(L-1):
        q=p+1
        i,j=mar[p],mar[q];a=tape[i][1];b=tape[j][1]
        _,_,_,key,ip,sg=A[a]
        _,_,_,target,jp,tg=A[b]
        B=(a,b,tuple(tape[i+1:j]))
        if B not in cache:cache[B]=PAIR(tape,i,j,key,target)
        a,b,s=cache[B]
        left=P[p][ip[a]]*sg[a]*s
        right=P[L-1-q][jp[b]]*tg[b]
        covered.append(F(float(left@right)))
        near_charge+=norms[p]*norms[L-1-q]
    near=sum(covered)
    near_err=g*(2+g)+gamma(2*(1<<n)+8)*(1+g)**2
    center=F(float(V[0]))+near
    radius=far+g+(L-1)*near_err
    return len(C),w,center,radius,near,near_charge,far,F(float(V[0]))


def sqrt_up(x):
    assert x>=0;D=10**12
    z=isqrt((x.numerator*D*D)//x.denominator)
    if F(z*z,D*D)<x:z+=1
    return F(z,D)

def mirror_witness(n,M,w):
    # First reflected bank acts on untouched disjoint triples of |0>.
    # The truncation is monotone during this bank, so independent
    # weight generating polynomials certify its exact first-exit mass.
    hist=[F(1)];leaks=[]
    for G in M[0]:
        a=(10,4,2) if n//2 in G else (9,3,3,1)
        A=[F(q,16) for q in a];assert sum(A)==1
        nex=[F(0)]*(w+1);leak=F(0)
        for i,x in enumerate(hist):
            for j,y in enumerate(A):
                if i+j>w:leak+=x*y
                else:nex[i+j]+=x*y
        hist=nex;leaks.append(leak)
    k=max(range(len(leaks)),key=lambda i:leaks[i])
    return k,leaks[k]

def mod(a,p):
    a=F(a);return (a.numerator*pow(a.denominator,-1,p))%p

def small():
    p=65521;R=Random(375657);c=0;n=6;N=1<<n
    H=np.array([[(-1)**((i&j).bit_count()&1) for i in range(N)] for j in range(N)],dtype=np.int64)
    C,_=LABELS(n);sel=np.zeros(N,dtype=np.int64);sel[C]=1
    I=np.eye(N,dtype=np.int64);e=I[:,0]
    ids=np.arange(N,dtype=np.int32)
    for _ in range(16):
        d=R.choice((4,6));M=[]
        for j in range(3):
            s=R.sample(range(n),n);M.append([tuple(s[i:i+3]) for i in range(0,n,3)])
        tape=TAPE(n,M,d);G=[];mark=[]
        for i,(op,x) in enumerate(tape):
            if op=='R':
                D=np.where((ids&x)==x,-1,1)
                U=(H@(D[:,None]*H)*pow(N,-1,p))%p;mark.append(i)
            elif op=='D':U=np.diag(phase(ids,x).astype(np.int64))%p
            else:U=I[ids^x]
            G.append(U)
        # Exact finite-field calculation of independently obtained
        # projected and omitted subvectors, used only for controls.
        V=e.copy();W=e.copy();E=[]
        for U in G:
            Y=(U@V)%p;E.append(Y*(1-sel));V=Y*sel
            W=(U@W)%p
        assert all(np.array_equal(a,b) for a,b in zip(G,G[::-1]))
        pairs=near=0
        for h,i in enumerate(mark):
            T=E[i].copy()
            for j in range(i+1,len(G)):
                f=int((E[len(G)-1-j]@T)%p);pairs=(pairs+f)%p
                if h+1<len(mark) and j==mark[h+1]:near=(near+f)%p
                T=(G[j]@T)%p
        assert (int(V[0])+pairs)%p==W[0]
        est=solve(n,M,d)
        assert mod(est[-1],p)==V[0] and mod(est[4],p)==near
        c+=1
    return c

def bench(n,d):
    A=[[],[]];B=[[],[]];y=refexact(n)
    for i in range(7):
        for j in (i&1,(i&1)^1):
            w=perf_counter();q=process_time();M=matchings(n)
            if j:s=solve(n,M,d)
            else:v,e,*_=fast(n,M,d,True)
            A[j].append(perf_counter()-w);B[j].append(process_time()-q)
            if not j:assert abs(F(v)-y)<=e
    cells,w,b,r,z,v,far,raw=s
    k,p=mirror_witness(n,matchings(n),w)
    assert r>F(1,20) and p>F(1,20)
    print(n,d,'stored codes, cutoff',cells,w,'projected bias',float(raw), 'signed corrected center',float(b),
          'adjacent signed sum vs independent charge',float(z),float(v),
          'remaining charge',float(far),'total radius',float(r),flush=True)
    print('analytic first-bank mirror slot and norm product',k,p,float(p),
          'observed center deviation (not certificate)',float(abs(b-y)),flush=True)
    print('complete frame and candidate median wall ms',[1000*median(t) for t in A],
          'CPU medians',[1000*median(t) for t in B],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('exact dense modular echo controls',small(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)
