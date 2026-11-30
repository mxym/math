"""Exact Coxeter rewrite limits for fixed real CCZ/H inputs and one Z readout."""
import numpy as np
import sys
from statistics import median
from time import perf_counter, process_time
from random import Random
from fractions import Fraction as F
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import gamma
from verify_factor_alternating_fourier_frame import run as fast

if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def generators(S):
    nbr=[[] for _ in S];adj=[set() for _ in S]
    for i,(p,g) in enumerate(S):
        for j,(q,h) in enumerate(S):
            c=len(set(g).intersection(h))
            if p!=q and c:
                # m=4 if overlap one, otherwise m=infinity. The latter
                # uses the symmetric geometric entry -1, not sqrt(3).
                nbr[i].append((j,c==1));adj[i].add(j)
    return nbr,adj

def word(n,M,d):
    t=(0,(n//2,))
    C=[((j&1,tuple(sorted(g))),j) for j in range(d) for g in M[j%len(M)]]
    S=sorted({g for g,j in C}|{t});I={g:i for i,g in enumerate(S)}
    P=I[t];A={i for i,(a,g) in enumerate(S) if a==1}
    nbr,adj=generators(S);B=set(range(len(S)))-adj[P]-{P}
    return S,nbr,adj,[(I[g],j) for g,j in C],A,B,P

def sign(a,b):
    if not a:return (b>0)-(b<0)
    if not b or (a>0)==(b>0):return (a>0)-(a<0)
    return ((a>0)-(a<0)) if a*a>2*b*b else ((b>0)-(b<0))
def descent(w,s,nbr):
    X=[0]*len(nbr);Y=[0]*len(nbr);X[s]=1;last=None
    for k in range(len(w)-1,-1,-1):
        i=w[k][0];x,y=-X[i],-Y[i]
        for j,c in nbr[i]:
            if c:x+=2*Y[j];y+=X[j]
            else:x+=2*X[j];y+=2*Y[j]
        a,b=X[i],Y[i]
        if sign(a,b)>0 and sign(x,y)<0:
            assert a==1 and b==0 and x==-1 and y==0
            assert sum(bool(x or y) for x,y in zip(X,Y))==1
            last=k
        X[i],Y[i]=x,y
    J={sign(x,y) for x,y in zip(X,Y)}-{0}
    assert len(J)==1,(J,w,s)
    if J=={-1}:
        assert last is not None
        return last
    return None
def reduced(w,nb):
    U=[]
    for occurrence in w:
        k=descent(U,occurrence[0],nb)
        if k is None:U.append(occurrence)
        else:U.pop(k)
    return U
def double(w,nb,A,B):
    w=list(w);ct=[0,0]
    while True:
        for h,T in enumerate((B,A)):
            v=w if h==0 else w[::-1]
            for s in sorted(T):
                k=descent(v,s,nb)
                if k is not None:
                    v.pop(k)
                    w=v if h==0 else v[::-1]
                    ct[h]+=1
                    break
            else:continue
            break
        else:return w,ct
def commute_trim(w,adj,A,B):
    w=list(w);ct=[0,0]
    while True:
        x=ct[:]
        for h,T in enumerate((A,B)):
            U=set();V=[]
            for row in w if h==0 else reversed(w):
                s=row[0]
                if s in T and not adj[s]&U:ct[h]+=1;continue
                U.add(s);V.append(row)
            w=V if h==0 else V[::-1]
        if x==ct:return w,ct

def macro_blockers(S,W):
    """Count repeat intervals still containing the same-support opposite gate."""
    I={g:i for i,g in enumerate(S)}
    slots={}
    for j,(s,k) in enumerate(W):slots.setdefault(s,[]).append(j)
    total=blocked=0
    for s,js in slots.items():
        p,g=S[s];t=I.get((p^1,g))
        for i,j in zip(js[:-1],js[1:]):
            total+=1
            blocked+=int(any(w==t for w,k in W[i+1:j]))
    return total,blocked

def compile_word(n,M,d,method,diagnostic=False):
    S,nb,adj,W,A,B,P=word(n,M,d)
    if method==0:V,ct=commute_trim(W,adj,A,B)
    else:
        # W is written in chronological order, i.e. as abstract U^T.
        # Double therefore tests right descents against output B and
        # left descents against input A.
        U=reduced(W,nb);V,ct=double(U,nb,A,B)
    if diagnostic:
        Q=commute_trim(W,adj,A,B)[0]
        E=W+[(P,-1)]+W[::-1]
        R=reduced(E,nb);J,z=double(R,nb,A,A)
        assert U==W and V==Q and len(R)==len(J)==2*len(V)+1
        a,b=macro_blockers(S,V);assert a==b
        return S,V,(len(W),len(U),len(V),len(E),len(R),len(J),tuple(ct),z,(a,b))
    return S,V

def evaluate(n,S,V):
    X=np.arange(1<<n,dtype=np.int32);T=np.ones(len(X));cache={};nref=0
    order=list(range(n-1,-1,-1))
    assert all(u<=v for (_,u),(_,v) in zip(V,V[1:]))
    from itertools import groupby
    for bank,gs in groupby(V,key=lambda z:z[1]):
        gates=[S[g][1] for g,j in gs]
        if bank&1:
            sites=[w for g in gates for w in g]
            dest=sites+[w for w in order if w not in sites]
            if dest!=order:
                T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in dest]).reshape(-1))
                order=dest
            for i in range(len(gates)):
                A=T.reshape(-1,8,1<<(n-3-3*i));Z=[A[:,k,:] for k in range(8)]
                R=Z[0].copy()
                for k,y in enumerate(Z[1:],1):
                    if k.bit_count()&1:R-=y
                    else:R+=y
                R*=.25
                for k,u in enumerate(Z):
                    if k.bit_count()&1:u+=R
                    else:u-=R
                nref+=1
        else:
            key=(tuple(order),tuple(gates))
            if key not in cache:
                index={w:n-1-j for j,w in enumerate(order)}
                cache[key]=phase(X,[tuple(index[w] for w in g) for g in gates])
            T*=cache[key]
    t=n-1-order.index(n//2)
    R=T.reshape(-1,2,1<<t)
    def norm(x):
        y=x.ravel(order='K');return float(y@y)
    z=(norm(R[:,0,:])-norm(R[:,1,:]))/len(T)
    delta=gamma(32*nref+4)
    return z,delta*(2+delta)+4*gamma(2*(1<<n)+8)*(1+delta)**2

def local_matrix(n,s,p):
    # Exact independent normalized H/diagonal realization modulo p.
    axis,g=s;N=1<<n;X=np.arange(N,dtype=np.int64)
    flag=sum(1<<w for w in g)
    D=np.where((X&flag)==flag,-1,1)
    if axis==0:return np.diag(D)%p
    H=np.array([[(-1)**((x&y).bit_count()&1) for y in range(N)] for x in range(N)],dtype=np.int64)
    return (H@(D[:,None]*H)*pow(N,-1,p))%p

def check_small():
    p=65521;n=6;N=1<<n
    S=[(0,(0,1,2)),(1,(0,3,4)),(1,(1,3,5)),(1,(2,4,5)),
       (0,(3,4,5)),(1,(2,3,4)),(0,(3,))]
    G=[local_matrix(n,s,p) for s in S]
    nb,adj=generators(S);I=np.eye(N,dtype=np.int64)
    def prod(v):
        R=I
        for s,_ in v:R=(G[s]@R)%p
        return R
    for i in range(len(S)):
        for j in range(len(S)):
            if j not in adj[i]:assert np.array_equal((G[i]@G[j])%p,(G[j]@G[i])%p)
            if (j,True) in nb[i]:
                C=(G[i]@G[j])%p;D=(C@C)%p;assert np.array_equal((D@D)%p,I)
    # The whole opposite-axis macro need not have disjoint support:
    # commuting external X-controls may still overlap.
    wmacro=[(i,j) for j,i in enumerate([0,1,2,3]*4)]
    assert len(reduced(wmacro,nb))==len(wmacro)
    X=prod([(u,j) for j,u in enumerate((1,2,3))])
    R=(G[0]@X)%p;U=(R@R)%p
    assert not np.array_equal(U,I)
    assert np.array_equal((U@U)%p,I)
    w=[(i,j) for j,i in enumerate([0,1]*4)]
    assert reduced(w,nb)==[] and np.array_equal(prod(w),I)
    A={i for i,(a,g) in enumerate(S) if a==1}
    out=6
    B=set(range(len(S)))-adj[out]-{out}
    W=Random(721081)
    for _ in range(40):
        w=[(W.randrange(len(S)-1),j) for j in range(W.randrange(4,22))]
        u=reduced(w,nb);v,_=double(u,nb,A,B)
        W0=prod(w);U0=prod(u);V0=prod(v)
        assert np.array_equal(W0,U0)
        a=W0.sum(axis=1)%p;b=V0.sum(axis=1)%p
        shift=1<<S[out][1][0]
        z=np.where(np.arange(N)&shift,-1,1)
        assert ((a*z)@a-(b*z)@b)%p==0
        for i in B:assert descent(v,i,nb) is None
        for i in A:assert descent(v[::-1],i,nb) is None
    return 40

def bench(n,d):
    D=1<<n;truth=refexact(n);time=[[] for _ in range(3)];plan=[[] for _ in range(3)];cpu=[[] for _ in range(3)]
    check=compile_word(n,matchings(n),d,1,True)
    W,V=check[0:2]
    prev=compile_word(n,matchings(n),d,0);assert (W,V)==prev
    for i in range(9):
        for j in [(i+b)%3 for b in range(3)]:
            start=perf_counter();task=process_time();M=matchings(n)
            if j==0:a,e,*_=fast(n,M,d,True)
            else:
                S,R=compile_word(n,M,d,j-1)
                plan[j].append(perf_counter()-start)
                a,e=evaluate(n,S,R)
            cpu[j].append(process_time()-task);time[j].append(perf_counter()-start)
            assert abs(F(a)-truth)<=e
    print(n,d,'word and echo lengths and boundary descents, macro-blocked intervals',check[2],flush=True)
    print('original, commute-trimmed, full-Coxeter full median wall ms',[round(1000*median(s),3) for s in time],
          'CPU medians',[round(1000*median(s),3) for s in cpu],
          'cold build+compile ms',[round(1000*median(s),3) for s in plan[1:]],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('independent modular matrix controls',check_small(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)
