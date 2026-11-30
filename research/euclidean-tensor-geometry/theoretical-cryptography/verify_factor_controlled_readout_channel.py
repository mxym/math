"""Rank-one readout certificate using a single controlled terminal channel."""
from fractions import Fraction as F
from random import Random
from statistics import median
from time import perf_counter
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase, raw_evolution
from verify_factor_paired_suffix_sectors import (
    BITS, feature_kernel, fixed_prefix, step, pruned, fwht, ceil_sqrt, sq, refexact
)
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

# Written integer directions (heuristically suggested by the leading
# singular vector; their quality is checked from finite rational sums).
LINE = {
    15:(4096,2186,3807,2032,2186,1178,2186,1178,3807,2186,3559,2032,2032,1178,2032,1178),
    18:(4096,2144,2144,1124,2144,1124,1124,591),
}

def prefix(n):
    M,S,T,D,P,Q,H=feature_kernel(n);N=len(P);w=LINE[n]
    assert len(w)==N
    s=sum(P[u]*w[u]**2 for u in range(N))
    assert s>0
    now=[sum(P[u]*w[u]*H[u][v] for u in range(N))/s for v in range(N)]
    assert any(now)
    U=[[w[u]*now[v] for v in range(N)] for u in range(N)]
    V=[[H[u][v]-U[u][v] for v in range(N)] for u in range(N)]
    assert all(not sum(P[u]*w[u]*V[u][v] for u in range(N)) for v in range(N))
    a=sum(P[u]*Q[v]*U[u][v]**2 for u in range(N) for v in range(N))
    e=sum(P[u]*Q[v]*V[u][v]**2 for u in range(N) for v in range(N))
    assert a+e==1 and F(1,1600)<e<1
    return fixed_prefix(n,M,S,T,D,U,V,e)

def perm_excluding(n,t,controls):
    bits=[j for j in range(n) if j not in controls and j!=t]+list(controls)
    Y=np.arange(1<<(n-1));ix=np.zeros(len(Y),dtype=np.int64)
    for j,v in enumerate(bits):
        ix|=((Y>>j)&1)<<v
    return ix

def plus(V,n,t,ix):
    # Omit the common diagonal phase, which always cancels in a squared norm.
    # The two high bits are controls. Output t=0 takes input 1 on 11 only.
    return np.concatenate([pruned(V[ix],n-1,n-3,np.arange(3)),
                           pruned(V[ix^(1<<t)],n-1,n-3,np.array([3]))]).ravel()

def channel(n,d):
    assert (n,d) in ((15,16),(18,10)) and BITS==21
    M,ph,e,P,R,N=prefix(n);lo=n//2+1;H=1<<(n-lo)
    E=np.array([i for i in range(H) if i != H//2])
    eP=eR=ceil_sqrt(F(1<<n,1<<(2*BITS+2)));par=0
    for j in range(2,d-1):
        P,pn,a,_=step(P,n,par,ph[j%3]);eP+=a
        R,rn,b,miss=step(R,n,par,ph[j%3],lo,E) if j==2 else step(R,n,par,ph[j%3])
        if j==2: early=miss
        eR+=b
        assert pn==rn;par=pn
    t=n//2;trip=next(q for q in M[(d-1)%3] if t in q)
    ix=perm_excluding(n,t,[x for x in trip if x!=t])
    z=plus(P,n,t,ix)
    r=plus(R,n,t,ix)
    assert len(z)==len(r)==1<<(n-1) and early>0
    scale=1<<(2*BITS+par+n-1)
    mphi=F(sq(z),scale);mpsi=F(sq(z+r),scale)
    bhat=2*mpsi-1;phat=2*mphi/(1-e)-1
    delta=eP+eR
    Epsi=2*delta*(2*ceil_sqrt(mpsi)+delta)
    Ephi=2*eP*(2*ceil_sqrt(mphi)+eP)/(1-e)
    physical=abs(bhat-phat)+Epsi+Ephi
    computed=abs(bhat-phat)+Epsi
    assert physical<=F(1,20)
    return {'e':e,'early':early,'bhat':bhat,'phat':phat,'Epsi':Epsi,'Ephi':Ephi,
            'physical':physical,'computed':computed,'trip':trip,'eP':eP,'eR':eR}

def self_test():
    rng=Random(996351)
    for _ in range(100):
        n=rng.randrange(4,10);T=rng.sample(range(n),3);t,u,v=T
        other=rng.sample([x for x in range(n) if x!=t],3)
        X=np.arange(1<<n);ix=perm_excluding(n,t,[u,v])
        V=np.array([rng.randrange(-32,34) for x in X],dtype=np.int64)
        W=fwht(V.copy(),n)*phase(X,[T,other]).astype(np.int64)
        # Twice what the routed, unnormalized (n-1)-wire Walsh returns,
        # because the direct circuit uses two unnormalized target H gates.
        exact=W[ix]+W[ix^(1<<t)]
        calc=2*plus(V,n,t,ix)*phase(ix,[other]).astype(np.int64)
        assert np.array_equal(exact,calc)

def show(n,d,z):
    print(n,d,'rank 1; circuit gates on readout',z['trip'],
          'exact retained physical bound rounded up',
          F((z['physical']*10**9).__ceil__(),10**9),
          'computed retained-only bound rounded up', F((z['computed']*10**9).__ceil__(),10**9),
          'prefix discarded mass',z['e'], 'early strict loss',z['early'],
          'corrected and projected estimates',float(z['bhat']),float(z['phat']),flush=True)

def benchmark(n,d):
    tr=[]
    for _ in range(3):
        t=perf_counter();z=channel(n,d);tr.append(perf_counter()-t)
    refs=[]
    # Only the reference-time / observed-error path uses the full circuit.
    for _ in range(3):
        t=perf_counter();a=raw_evolution(matchings(n),n,d,np.arange(1<<n));refs.append(perf_counter()-t)
    assert abs(a-float(refexact(n)))<1e-12
    assert abs(z['bhat']-refexact(n))<=z['Epsi']
    assert abs(z['phat']-refexact(n))<=z['computed']
    show(n,d,z)
    print({j:float(z[j]) for j in ('e','early','eP','eR','Epsi','Ephi','physical','computed')},
          'observed diff partial original/retained scale',float(abs(z['bhat']-refexact(n))),
          float(abs(z['phat']-refexact(n))),
          'median certificate and base seconds',median(tr),median(refs),flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([], ['--benchmark'])
    if sys.argv[1:]:self_test()
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:benchmark(n,d)
        else:show(n,d,channel(n,d))
