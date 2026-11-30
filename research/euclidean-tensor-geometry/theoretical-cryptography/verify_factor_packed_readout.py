"""Packed fixed-point certification for the two frozen rank-one witnesses."""
from fractions import Fraction as F
from statistics import median
from random import Random
from time import perf_counter
import numpy as np
import sys
from verify_factor_nonflat_matching_gram import phase, vals, matchings, raw_evolution
from verify_factor_paired_suffix_sectors import feature_kernel, step, ceil_sqrt, sq, refexact
from verify_factor_controlled_readout_channel import LINE, channel, plus, perm_excluding
if not __debug__: raise RuntimeError("Use ordinary Python mode.")
BITS=22

def fastprefix(n,bits):
    M,S,T,D,P,Q,H=feature_kernel(n);w=LINE[n];N=len(w);A,B=M[:2];k=len(A)
    np0=16**(len(S)//3);nq0=16**(len(T)//3);
    p=[int(x*np0) for x in P];q=[int(x*nq0) for x in Q]
    assert all(F(i,np0)==x for i,x in zip(p,P)) and all(F(i,nq0)==x for i,x in zip(q,Q))
    s=sum(pi*wi**2 for pi,wi in zip(p,w))
    t=[sum(p[u]*w[u]*H[u][v] for u in range(N)) for v in range(N)]
    U=[[wu*tv for tv in t] for wu in w];V=[[s*H[u][v]-U[u][v] for v in range(N)] for u in range(N)]
    assert s>0 and any(t)
    e=1-F(sum(qv*tv**2 for qv,tv in zip(q,t)),s*np0*nq0)
    assert 0<e<1
    assert all(not sum(p[u]*w[u]*V[u][v] for u in range(N)) for v in range(N))
    den=s*4**k
    def table(K):
        return np.array([[[ (2*((1<<bits)*3**j)*z+den)//(2*den) for z in row] for row in K]
                         for j in range(k+1)],dtype=np.int64)
    X=np.arange(1<<n,dtype=np.int32)
    wgt=np.zeros(len(X),dtype=np.int8);sgn=np.zeros(len(X),dtype=bool)
    for a,b,c in A:
        z=X&((1<<a)+(1<<b)+(1<<c))
        wgt+=(z==0)
        sgn^=(z!=0)&((((z>>a)^(z>>b)^(z>>c))&1)==0)
    ps=[]
    for i,G in enumerate(M):
        ph=np.zeros(len(X),dtype=bool)
        for g in G:
            z=vals(X,g);ph^=z
            if i==1 and g not in D:sgn^=z
        ps.append(np.where(ph,-1,1).astype(np.int8))
    u=np.zeros(len(X),dtype=np.int8);v=u.copy()
    for i,g0 in enumerate(D):
        g=set(g0);u+=vals(X,g&S)*(1<<i);v+=vals(X,g&T)*(1<<i)
    pos=np.where(sgn,-1,1).astype(np.int8)
    return M,ps,e,table(U)[wgt,u,v]*pos,table(V)[wgt,u,v]*pos

def pack(P,R):
    return P.astype(np.uint64)+(R.astype(np.uint64)<<32)
def unpack(Z):
    pp=Z.astype(np.int32)
    rr=(Z>>32).astype(np.int32)
    rr+=(pp<0)
    return pp,rr


def fwht_inplace(V,n):
    for j in range(n):
        T=V.reshape(-1,2,1<<j);u=T[:,0,:].copy();v=T[:,1,:]
        np.add(u,v,out=T[:,0,:]);np.subtract(u,v,out=v)
    return V

def packed(n,d):
    assert (n,d) in ((15,16),(18,10))
    t0=perf_counter();M,ph,e,P,R=fastprefix(n,BITS)
    lo=n//2+1;H=1<<(n-lo);E=np.array([i for i in range(H) if i!=H//2])
    eps=[ceil_sqrt(F(1<<n,1<<(2*BITS+2+s))) for s in range(2)]
    # At most d rounding allowances; pruning can only decrease each
    # trajectory's norm. Every intermediate unnormalized Walsh level
    # increases it by at most the full bank's factor.
    norm=max(ceil_sqrt(e),ceil_sqrt(1-e))+d*eps[0]
    for s in range(1+n%2):
        assert norm*ceil_sqrt(F(1<<(2*BITS+s+n))) < (1<<31)-512
    prefix=perf_counter()-t0;t0=perf_counter()
    P,p,a,_=step(P,n,0,ph[2],bits=BITS)
    R,r,b,early=step(R,n,0,ph[2],lo,E,bits=BITS)
    assert p==r and early>0
    par=p;eP=eps[0]+a;eR=eps[0]+b
    first=perf_counter()-t0;t0=perf_counter()
    Z=pack(P,R);del P,R
    for j in range(3,d-1):
        new=(par+n)&1;s=(par+n-new)//2
        P,R=unpack(fwht_inplace(Z,n))
        for u in (P,R):
            u+=1<<(s-1);u>>=s;u*=ph[j%3]
        Z=pack(P,R)
        par=new;eP+=eps[par];eR+=eps[par]
    mid=perf_counter()-t0;t0=perf_counter()
    target=n//2;trip=next(q for q in M[(d-1)%3] if target in q)
    ix=perm_excluding(n,target,[x for x in trip if x!=target])
    z,r=unpack(plus(Z,n,target,ix))
    z=z.astype(np.int64);r=r.astype(np.int64)
    tail=perf_counter()-t0;t0=perf_counter()
    D=1<<(2*BITS+par+n-1)
    # Norm of the sum <= sqrt(2)+2*d*eps[0] by the orthogonal input split.
    assert (ceil_sqrt(F(2))+2*d*eps[0])**2*D < 1<<63
    mphi=F(sq(z),D);mpsi=F(sq(z+r),D)
    bhat=2*mpsi-1;phat=2*mphi/(1-e)-1
    delta=eP+eR
    Epsi=2*delta*(2*ceil_sqrt(mpsi)+delta)
    Ephi=2*eP*(2*ceil_sqrt(mphi)+eP)/(1-e)
    physical=abs(bhat-phat)+Epsi+Ephi
    assert physical<=F(1,20)
    return {'e':e,'early':early,'physical':physical,'bhat':bhat,'phat':phat,
            'Epsi':Epsi,'Ephi':Ephi,'parts':[prefix,first,mid,tail,perf_counter()-t0]}

def faster_baseline(n,d):
    # Give the one-route direct vector the same allocation-free inner
    # butterfly operations. Defer the global power-of-two scale to the bias.
    M=matchings(n);X=np.arange(1<<n,dtype=np.int32);A=np.ones(len(X),dtype=np.float64)
    ph=[phase(X,q) for q in M]
    for j in range(d):
        A*=ph[j%3]
        if j+1<d:fwht_inplace(A,n)
    return float(A@A[X^(1<<(n//2))])*2.0**(-n*d)

def self_test():
    rng=Random(370095)
    for _ in range(100):
        n=rng.randrange(3,10);k=1<<n
        P=np.array([rng.randrange(-2**19,2**19) for i in range(k)],dtype=np.int64)
        R=np.array([rng.randrange(-2**19,2**19) for i in range(k)],dtype=np.int64)
        q,z=unpack(fwht_inplace(pack(P,R),n))
        def ref(a):
            return [sum(int(v)*(-1)**((x&y).bit_count()&1) for x,v in enumerate(a)) for y in range(k)]
        assert q.tolist()==ref(P) and z.tolist()==ref(R)
    for n in (15,18):
        for lo,hi in [(-2**31,2**31-1),(2**31-1,-2**31),(-1,1),(0,0)]:
            p,r=unpack(pack(np.array([lo]),np.array([hi])));assert (int(p[0]),int(r[0]))==(lo,hi)

def print_result(n,d,x):
    print(n,d,'physical bound up',F((x['physical']*10**9).__ceil__(),10**9),
          'rank-one line loss mass',x['e'],'early strict slab loss',x['early'],
          'partial original and trial bias estimates',float(x['bhat']),float(x['phat']),flush=True)

def benchmark(n,d):
    methods=[lambda:packed(n,d),lambda:channel(n,d),lambda:faster_baseline(n,d),
             lambda:raw_evolution(matchings(n),n,d,np.arange(1<<n))]
    stats=[[] for _ in methods];stages=[]
    for rep in range(7):
        for i in [(j+rep)%len(methods) for j in range(len(methods))]:
            t=perf_counter();x=methods[i]();stats[i].append(perf_counter()-t)
            # All external checks occur after the estimation and its timing.
            if i==0:
                z=x;stages.append(x['parts'])
                assert abs(x['bhat']-refexact(n))<=x['Epsi']
                assert abs(x['phat']-refexact(n))<=abs(x['bhat']-x['phat'])+x['Epsi']
            if i==1:
                assert 'e' in x
            if i>=2:
                assert abs(x-float(refexact(n)))<1e-12
    print_result(n,d,z)
    print('prefix / first / middle / terminal / scalar check median ms',
          [round(1000*median(v),3) for v in zip(*stages)],
          'total packed / prior certificate / tuned baseline / prior baseline median ms',
          [round(1000*median(v),3) for v in stats],
          'original and trial observed error',float(abs(z['bhat']-refexact(n))),float(abs(z['phat']-refexact(n))),flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([], ['--benchmark'])
    if sys.argv[1:]:self_test()
    for n,d in [(15,16),(18,10)]:
        if sys.argv[1:]:benchmark(n,d)
        else:print_result(n,d,packed(n,d))
