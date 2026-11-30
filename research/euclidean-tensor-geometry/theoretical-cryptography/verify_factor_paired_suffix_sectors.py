"""Paired-sector suffix certificate, on the original two frozen nonflat inputs."""
from fractions import Fraction as F
from math import isqrt
from statistics import median
from time import perf_counter
from random import Random
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, distribution, vals, phase, raw_evolution
if not __debug__: raise RuntimeError("Use ordinary Python mode.")
BITS = 21

def ceil_sqrt(x, b=48):
    assert x >= 0
    return F(isqrt((x.numerator << (2*b))//x.denominator)+1, 1<<b) if x else F(0)

def solve(A,B):
    N=len(A)
    X=[list(a)+list(b) for a,b in zip(A,B)]
    for i in range(N):
        assert X[i][i]>0
        X[i]=[a/X[i][i] for a in X[i]]
        for j in range(N):
            if j==i:continue
            v=X[j][i]; X[j]=[a-v*b for a,b in zip(X[j],X[i])]
    return [a[N:] for a in X]

# Written witnesses on frozen balanced cuts. Numerical proposals are not
# called by the verifier; these matrices are checked by exact elimination.
WITNESSES = {
    (15,13): [[0,0,0],[1,0,0],[0,0,0],[-1,0,0],[0,1,0],[0,0,-1],[0,-1,0],[0,0,1],
              [0,0,0],[-1,0,0],[0,0,0],[1,0,0],[0,-1,0],[0,0,1],[0,1,0],[0,0,-1]],
    (18,6): [[0,2],[-197,-63],[-72,-63],[4096,856],[269,-63],[-1100,856],[-2996,856],[0,-4096]]
}

def feature_kernel(n):
    M=matchings(n); A,B=M[:2]
    blocks=(0,1) if n==15 else (0,2,4)
    S={x for i in blocks for x in A[i]};T=set(range(n))-S
    D=[g for g in B if set(g)&S and set(g)&T]
    p=distribution([g for i,g in enumerate(A) if i in blocks],[set(g)&S for g in D])
    q=distribution([g for i,g in enumerate(A) if i not in blocks],[set(g)&T for g in D])
    P=[F(a,sum(p)) for a in p];Q=[F(a,sum(q)) for a in q]
    N=len(p); H=[[(-1)**((u&v).bit_count()&1) for v in range(N)] for u in range(N)]
    return M,S,T,D,P,Q,H

def prefix(n, rank):
    M,S,T,D,P,Q,H=feature_kernel(n)
    N=len(P)
    W=WITNESSES[(n,rank)];m=N-rank
    assert len(W)==N and all(len(row)==m for row in W)
    A0=[[sum(P[u]*W[u][i]*W[u][j] for u in range(N)) for j in range(m)] for i in range(m)]
    B0=[[sum(P[u]*W[u][i]*H[u][v] for u in range(N)) for v in range(N)] for i in range(m)]
    C=solve(A0,B0)
    D0=[[sum(W[u][i]*C[i][v] for i in range(m)) for v in range(N)] for u in range(N)]
    H0=[[H[u][v]-D0[u][v] for v in range(N)] for u in range(N)]
    assert all(not sum(P[u]*W[u][i]*H0[u][v] for u in range(N)) for i in range(m) for v in range(N))
    er=sum(P[u]*Q[v]*D0[u][v]**2 for u in range(N) for v in range(N))
    keep=sum(P[u]*Q[v]*H0[u][v]**2 for u in range(N) for v in range(N))
    assert er+keep==1 and 0<er<1
    return fixed_prefix(n,M,S,T,D,H0,D0,er)

def fixed_prefix(n,M,S,T,D,H0,D0,er):
    A,B=M[:2];N=len(H0)
    X=np.arange(1<<n); k=len(A); z=np.zeros(len(X),dtype=np.int64)
    sign=np.ones(len(X),dtype=np.int64)
    for g in A:
        m0=sum(1<<x for x in g); xx=X&m0; z+=(xx==0)
        odd=np.zeros(len(X),dtype=bool)
        for x in g:odd^=vals(X,[x])
        sign*=np.where((xx==0)|odd,1,-1)
    sign*=phase(X,[g for g in B if g not in D]).astype(np.int64)
    u=np.zeros(len(X),dtype=np.int64);v=u.copy()
    for j,g0 in enumerate(D):
        g=set(g0);u+=vals(X,g&S)*(1<<j);v+=vals(X,g&T)*(1<<j)
    def fixed(K):
        t=np.array([[[round(K[a][b]*F((1<<BITS)*3**i,4**k)) for b in range(N)]
                      for a in range(N)] for i in range(k+1)],dtype=np.int64)
        return sign*t[z,u,v]
    rs=np.array([phase(X,t).astype(np.int64) for t in M])
    return M, rs, er, fixed(H0), fixed(D0), N

def fwht(V,n):
    for j in range(n):
        T=V.reshape(-1,2,1<<j);t=T[:,0,:].copy()
        T[:,0,:]=t+T[:,1,:];T[:,1,:]=t-T[:,1,:]
    return V

def high(W,J):
    # Pruned high-index FWHT. No arithmetic is spent on an omitted leaf array.
    m=len(W)
    if not len(J):return np.empty((0,W.shape[1]),dtype=np.int64)
    if len(J)==m:
        V=W.copy();w=V.shape[1]
        for j in range(m.bit_length()-1):
            T=V.reshape(-1,2,(1<<j)*w);t=T[:,0,:].copy()
            T[:,0,:]=t+T[:,1,:];T[:,1,:]=t-T[:,1,:]
        return V
    h=m//2
    A=J[J<h];B=J[J>=h]-h;parts=[]
    if len(A):parts.append(high(W[:h]+W[h:],A))
    if len(B):parts.append(high(W[:h]-W[h:],B))
    return parts[0] if len(parts)==1 else np.concatenate(parts)

def pruned(V,n,lo,J):
    U=fwht(V.copy(),lo)
    return high(U.reshape(1<<(n-lo),1<<lo),J)

def sq(V):
    z=V.ravel()
    return int(z@z)

def step(V,n,par,ph,lo=None,J=None,bits=BITS):
    # Integer unnormalized Walsh before rescaling; accumulated error is rational.
    # The forward Euclidean norm is unchanged before pruning and rounding.
    old=sq(V)
    if J is None:
        W=fwht(V.copy(),n)*ph
    else:
        W=pruned(V,n,lo,J)*ph.reshape(-1,1<<lo)[J]
    sn=sq(W); missing=F((old<<n)-sn,1<<(2*bits+par+n))
    assert missing>=0 and (J is not None or not missing)
    new=(par+n)&1; s=(par+n-new)//2
    rounded=(W+(1<<(s-1)))>>s; delta=W-(rounded<<s)
    err=ceil_sqrt(missing)+ceil_sqrt(F(sq(delta),1<<(2*bits+par+n)))
    if J is not None:
        V=np.zeros_like(V);V.reshape(-1,1<<lo)[J]=rounded
    else:V=rounded
    return V,new,err,missing

def masses(W,prefinal,shift,outscale):
    return F(sq(prefinal),1<<(outscale-shift))-F(sq(W),1<<outscale)

def sectors(n,d,rank,phi_drop=None,r_keep=None,early_drop=None):
    assert (n,d,rank) in ((15,16,13),(18,10,6)) and BITS==21
    M,ph,e,P,R,N=prefix(n,rank);lo=n//2+1;H=1<<(n-lo)
    Pa=np.arange(H)
    if phi_drop is None:phi_drop=(H-1,)
    if r_keep is None:r_keep=tuple(range(H//2 if n==15 else H*7//8))
    if early_drop is None:early_drop=(H-1,) if n==18 else tuple(range(H//4, H//2))
    A=np.array([int(j) for j in Pa if j not in phi_drop]);B=np.array([int(j) for j in r_keep if j not in phi_drop])
    E=np.array([int(j) for j in Pa if j not in early_drop])
    assert 0<len(B)<=len(A)<H and 0<len(E)<H
    angle=ceil_sqrt(F(1<<n,1<<(2*BITS+2)));eP=eR=angle; par=0; first_loss=None
    for j in range(2,d-1):
        P,pnext,ep,_=step(P,n,par,ph[j%3]);eP+=ep
        R,prnext,er,missing=step(R,n,par,ph[j%3],lo,E) if j==2 else step(R,n,par,ph[j%3])
        if j==2:first_loss=missing
        eR+=er;assert pnext==prnext;par=pnext
    # Final H + diagonal gates. Both masks commute with X on the target.
    Q=pruned(P,n,lo,A)*ph[(d-1)%3].reshape(-1,1<<lo)[A]
    S=pruned(R,n,lo,B)*ph[(d-1)%3].reshape(-1,1<<lo)[B]
    qB=Q[np.searchsorted(A,B)]
    outscale=2*BITS+par+n; ds=1<<outscale
    X=np.arange(1<<lo)^(1<<(n//2))
    bhat=F(int(Q.ravel()@Q[:,X].ravel()),ds)
    chat=F(int(S.ravel()@qB[:,X].ravel()),ds)
    ap=masses(Q,P,n,outscale);ac=masses(qB,P,n,outscale);bc=masses(S,R,n,outscale)
    assert 0<=ap<=ac and 0<=bc
    an=F(sq(P),1<<(outscale-n));bn=F(sq(R),1<<(outscale-n))
    eb=eP*(ceil_sqrt(1-e)+ceil_sqrt(an))+ap
    ec=eR*ceil_sqrt(1-e)+eP*ceil_sqrt(bn)+ceil_sqrt(ac*bc)
    center=bhat+2*chat;bound=eb+2*ec+e
    phicent=bhat/(1-e);rawcert=bound+abs(center-phicent)
    # This is the rank claim for the *exact* normalized projected state.
    physcert=2*(abs(chat)+ec)+e+e*min(F(1),(abs(bhat)+eb)/(1-e))
    assert e>F(1,1600) and physcert<=F(1,20) and bound<=rawcert<=F(1,20)
    assert first_loss>0
    keys=('e','first_loss','eP','eR','ap','ac','bc','bhat','chat','eb','ec','center','bound','phicent','rawcert','physcert','N')
    local=locals()
    out={k:local[k] for k in keys}
    out.update(mask_counts=(len(E),len(A),len(B),H))
    return out

def refexact(n):
    return {15:F(265563071560977371675,2361183241434822606848),
             18:F(42647995605099,281474976710656)}[n]
def verify_prune():
    rng=Random(303431)
    for _ in range(75):
        n=rng.randrange(2,10);lo=rng.randrange(1,n);N=1<<(n-lo)
        V=np.array([rng.randrange(-200,200) for j in range(1<<n)],dtype=np.int64)
        J=np.array(sorted(rng.sample(range(N),rng.randrange(1,N))),dtype=np.int64)
        direct=np.array([sum(int(v)*(-1)**((i&j).bit_count()&1) for i,v in enumerate(V)) for j in range(1<<n)])
        assert np.array_equal(pruned(V,n,lo,J),direct.reshape(N,1<<lo)[J])
def show(n,d,r,z):
    print(n,d,r,z['N'],'slabs (early resid, final kept, final resid, full)',z['mask_counts'],
          'square lost at cut',z['e'],'raw certificate rounded upward',
          F((z['rawcert']*10**9).__ceil__(),10**9),
          'exact normalized state certificate rounded upward', F((z['physcert']*10**9).__ceil__(),10**9),
          'bias allowance corrected',float(z['bound']),'bias estimate corrected',float(z['center']),
          'normalized retained',float(z['phicent']),flush=True)

def results(n,d,r):
    zs=[]
    for _ in range(3):
        t=perf_counter();z=sectors(n,d,r);zs.append(perf_counter()-t)
    aa=[]
    # The independent dense controls start only after certificate construction.
    for _ in range(3):
        t=perf_counter();a=raw_evolution(matchings(n),n,d,np.arange(1<<n));aa.append(perf_counter()-t)
    assert abs(a-float(refexact(n)))<1e-12
    assert abs(z['center']-refexact(n))<=z['bound']
    assert abs(z['phicent']-refexact(n))<=z['rawcert']
    show(n,d,r,z)
    print({k:float(z[k]) for k in ('e','first_loss','eP','eR','ap','ac','bc','bhat','chat','eb','ec')},
          'observed corrected and normalized',float(abs(z['center']-refexact(n))),float(abs(z['phicent']-refexact(n))),
          'certificate estimate / uncompressed reference median seconds',median(zs),median(aa),flush=True)
    return z

if __name__=='__main__':
    assert sys.argv[1:] in ([], ['--benchmark'])
    if sys.argv[1:]:verify_prune()
    for n,d,r in [(15,16,13),(18,10,6)]:
        if sys.argv[1:]:results(n,d,r)
        else:show(n,d,r,sectors(n,d,r))
