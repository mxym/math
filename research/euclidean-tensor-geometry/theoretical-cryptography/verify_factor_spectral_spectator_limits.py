"""Readout-compatible spectator subspaces before the last forward CCZ."""
from fractions import Fraction as F
from collections import Counter
from time import perf_counter
from statistics import median
import numpy as np
import sys
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_two_bank_readout_cone import gamma
from verify_factor_three_bank_readout_cone import geometry
from verify_factor_mixed_readout_chart import reflect_wires
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_packed_readout import fwht_inplace
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def groups(n,M,d,G):
    U=set(G[3]);s=len(U);z={w:n-1-i for i,w in enumerate(G[5])}
    x=np.arange(1<<(n-s),dtype=np.int32)
    C=[]
    for g in M[(d-4)%len(M)]:
        a=set(g)-U
        if a and len(a)<3:C.append(sum(1<<(z[w]-s) for w in a))
    h=sum(((x&m)==m)*(1<<i) for i,m in enumerate(C))
    return C,[np.flatnonzero(h==i) for i in sorted(set(h.tolist()))]

def plan(n,M,d,full=False):
    G=geometry(n,M,d);s=len(G[3]);z={w:n-1-i for i,w in enumerate(G[5])}
    C,A=groups(n,M,d,G)
    Ms=[[tuple(z[w] for w in g) for g in B] for B in M]
    X=np.arange(1<<n,dtype=np.int32);D=[phase(X,B) for B in Ms]
    v=np.ones(len(X),dtype=np.float64);r=0
    assert d%2==0
    for j in range(d-4):
        if j&1:r+=sum(reflect_wires(v,n,g,lambda i:True) for g in Ms[j%len(M)])
        else:v*=D[j%len(M)]
    v=v.reshape(-1,1<<s)
    V=[v[I] for I in A]
    Gs=[(q@q.T)*2.0**(-n) for q in V]
    assert all(np.array_equal(g,g.T) for g in Gs)
    Qs=[np.linalg.eigvalsh(a) for a in Gs]
    e=gamma(32*r+4)
    # Uniform operator-norm error on any of the Gram blocks.
    margin=e*(2+e)+gamma(2*(1<<s)+2)*(1+e)**2
    if not full:return C,A,Gs,Qs,margin
    v*=D[(d-4)%len(M)].reshape(v.shape)
    H=(v@v.T)*2.0**(-n)
    assert np.array_equal(H,H.T)
    return (C,A,Gs,Qs,margin),H

def negative(g,t):
    r=len(g)
    A=[[F(float(g[i,j]))-(t if i==j else 0) for j in range(r)] for i in range(r)]
    n=0
    for k in range(r):
        v=A[k][k]
        assert v
        n+=v<0
        for i in range(k+1,r):
            z=A[i][k]/v
            for j in range(i,r):A[i][j]=A[j][i]=A[i][j]-z*A[k][j]
    return n

def intervals(g,q,err):
    # Floats propose intervals only. Their locations are checked by
    # exact rational inertia, with outward bound for the input Gram.
    K=1<<40;rad=1<<12;out=[]
    for i,a in enumerate(q):
        mid=round(float(a)*K)
        lo=F(mid-rad,K);hi=F(mid+rad,K)
        assert negative(g,lo)<=i<negative(g,hi)
        out.append((max(F(0),lo-err),hi+err))
    return out


def cap(I):
    L=sorted(low for low,hi in I);H=sorted(hi for low,hi in I)
    r=0;tot=F(0)
    while r<len(H) and tot+H[r]<=F(1,20):
        tot+=H[r];r+=1
    lo=sum(L[:r+1])
    assert lo>F(1,20)
    return r,tot,lo

def certify(P):
    C,A,G,Q,err=P
    return cap([x for g,q in zip(G,Q) for x in intervals(g,q,err)])

def all_spectrum(g,err):
    # A second check for the unrestricted spectator-only projector
    # *after* the diagonal bank; no need to commute that projection earlier.
    k=len(g);e,q=np.linalg.eigh(g)
    D=1<<22;v=np.rint(q*D).astype(np.int64)
    V=v.astype(np.float64)/D
    T=v.T@v-(D*D)*np.eye(k,dtype=np.int64)
    z=F(int(np.max(np.sum(np.abs(T),axis=1))),D*D)
    assert z<=F(1,1000)
    c=V.T@g@V
    A=[[abs(F(float(c[i,j]))-(F(float(e[i])) if i==j else 0)) for j in range(k)] for i in range(k)]
    E=max(max(map(sum,A)),max(map(sum,zip(*A))))
    rnd=4*k*k*gamma(4*k+4)*(1+z)*(1+err)
    emax=E+rnd+z*(2+z)+(1+z)*err
    return cap([(max(F(0),F(float(t))-emax),F(float(t))+emax) for t in e])
def same_readout_kernel(n,M,d):
    t,q,r,U,active,order,gates,z=geometry(n,M,d);s=len(U);V=np.arange(1<<s,dtype=np.int32)
    phase_tbl=phase(V,gates).astype(np.int64)
    chi=lambda b:1-2*((V>>z[b])&1)
    R=[]
    for a in range(4):
        su=(2-chi(q[0])) if a==0 else (-chi(q[0]) if a<3 else chi(q[0]))
        for b in range(4):
            sv=(2-chi(r[0])) if b==0 else (-chi(r[0]) if b<3 else chi(r[0]))
            k=(1<<z[t])|sum(1<<z[q[1+j]] for j in range(2) if a>>j&1)
            k|=sum(1<<z[r[1+j]] for j in range(2) if b>>j&1)
            row=((8 if not(a or b) else 0)-su*sv)*phase_tbl*phase_tbl[V^k]
            r1=fwht_inplace(row.astype(np.int64),s)
            assert all((int(i)&k).bit_count()%2==0 for i in np.flatnonzero(r1))
            mask=V&k
            for shift in (16,8,4,2,1):mask^=mask>>shift
            r2=1-2*(mask&1)
            R.append((k,r1,r2))
    P=[]
    for g in M[(d-4)%3]:
        h=set(g)&set(U)
        if h and len(h)<3:P.append(sum(1<<z[x] for x in h))
    tags=sum(((V&p)==p) << i for i,p in enumerate(P))
    W=set();max_entries=[]
    for a in range(len(V)):
        terms=[int(r1[a])*r2 for k,r1,r2 in R if r1[a]]
        if not terms:continue
        k=sum(terms)
        z0=tags^tags[V^a]
        W.update(z0[k!=0].tolist())
    N=[k for k in range(1<<len(P)) if all(not ((g&k).bit_count()&1) for g in W)]
    return P,W,N

def self_test():
    a=np.array([[2.,1.],[1.,2.]])
    assert [negative(a,F(t,2)) for t in [0,3,7]]==[0,1,2]
    b=intervals(a,np.array([1.,3.]),F(0))
    assert b[0][0]<1<b[0][1] and b[1][0]<3<b[1][1]

def report(n,d):
    tt=perf_counter();M=matchings(n)
    guard= same_readout_kernel(n,M,d)
    assert guard[2]==[0] and len(guard[1])==(1<<len(guard[0]))
    P,H=plan(n,M,d,True);p=perf_counter()-tt
    t=perf_counter();r,up,lo=certify(P);q=perf_counter()-t
    rr,u2,l2=all_spectrum(H,P[-1]);assert rr=={15:1,18:23}[n]
    C,A,*_ =P
    diag=n==15 and all(len(i)==1 for i in A)
    assert r=={15:1,18:17}[n] and (n!=15 or diag)
    print(n,d,'high features, readout-independent kernel',C,guard[2],'class sizes',sorted(Counter(map(len,A)).items()),
          'maximum discard',r,'upper accepted and lower rejected',float(up),float(lo),
          'unrestricted postphase discard, upper and lower',rr,float(u2),float(l2),
          'prefix+numeric Gram, inertia seconds',p,q,flush=True)

def bench(n,d):
    x=[];y=[]
    for j in range(5):
        for k in (j%2,1-j%2):
            t=perf_counter();M=matchings(n)
            if k==0:
                P,H=plan(n,M,d,True);certify(P);all_spectrum(H,P[-1])
                x.append(perf_counter()-t)
            else:fast(n,M,d,True);y.append(perf_counter()-t)
    print(n,'spectral feasibility without contraction / fastest existing complete ms',1000*median(x),1000*median(y),flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    self_test()
    for n,d in ((15,16),(18,10)):
        report(n,d)
        if sys.argv[1:]:bench(n,d)
