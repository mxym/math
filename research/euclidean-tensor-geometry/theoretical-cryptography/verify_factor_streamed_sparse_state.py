"""Gate-streamed certificate for coordinate-sparse memory, with no frozen dense state."""
from fractions import Fraction as F
from heapq import heappush,heapreplace
from itertools import combinations
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

# Previously verified static chart masks, held fixed. No color or layout search.
FROZEN=[(15,16,23816),(18,10,233524)]
RADBITS=44


def gate_chart(G,h,j):
    g=sum(1<<i for i in G)
    X=g&(~h if j&1 else h)
    C=g^X
    assert X.bit_count() in (1,2)
    return X,C


def streaming_values(D,X,C):
    """Yield all nonzero next numerators, in disjoint conditional fibers."""
    if X.bit_count()==1:
        # Exact reversible conditional bit swap.
        for x,u in D.items():
            yield x^(X if x&C==C else 0),u
        return
    a=X&-X
    b=X^a
    active=set()
    for x,u in D.items():
        if x&C!=C:
            yield x,2*u
        else:
            active.add(x&~X)
    for x in sorted(active):
        FIB=(0,a,b,X)
        v=[D.get(x|p,0) for p in FIB]
        t=(v[0]-v[1])-(v[2]-v[3])
        for z,u,s in zip(FIB,v,(-1,1,1,-1)):
            r=2*u+s*t
            if r:
                yield x|z,r


def root_interval(x):
    if not x:
        return F(0),F(0)
    den=1<<RADBITS
    a=isqrt((x.numerator*den**2)//x.denominator)
    return F(a,den),F(a+1,den)


def scan(D,X,C,K):
    H=[] # K largest squared amplitudes; ties use smaller labels.
    tot=cnt=0
    for x,u in streaming_values(D,X,C):
        v=u*u
        r=(v,-x,u)
        tot+=v
        cnt+=1
        if len(H)<K:
            heappush(H,r)
        elif r>H[0]:
            heapreplace(H,r)
    assert tot==sum(a*a for a in D.values())<<(2*(X.bit_count()-1))
    return H,tot,cnt


def support_seed(n,h):
    free=((1<<n)-1)^h
    D={}
    x=free
    while True:
        D[x]=1
        if not x:
            return D
        x=(x-1)&free


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen,M=set(),[]
        for _ in range(3):
            q=list(range(n));rng.shuffle(q)
            T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            ed={tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if ed&seen:break
            seen|=ed
            M.append(T)
        if len(M)==3:return M
    raise ValueError("generator exhausted")


def frozen_probe(n,d,h):
    K=1<<(n-2)
    D=support_seed(n,h)
    assert len(D)<=K
    q=0
    err=F(0)
    hist=[]
    M=frozen_matchings(n)
    for j in range(d-1):
        B=M[j%3]
        for k,G in enumerate(B):
            X,C=gate_chart(G,h,j)
            H,tot,cnt=scan(D,X,C,K)
            q+=X.bit_count()-1
            retained=sum(x[0] for x in H)
            loss=F(tot-retained,1<<(n-h.bit_count()+2*q))
            l,r=root_interval(loss)
            true_distance_lower=max(F(0),l-err)
            if loss:
                hist.append((j,k,G,cnt,q,loss,true_distance_lower,err+r))
            if true_distance_lower>F(1,40):
                return hist
            err+=r
            D={-i:u for b,i,u in H}
            assert len(D)<=K
    raise AssertionError("no certified stop in this probe")


def direct_small(n,D,X,C):
    """Tiny oracle via the actual rank-one projector matrix."""
    k=X.bit_count()
    q=1<<(k-1)
    N=1<<n
    v=[D.get(x,0) for x in range(N)]
    w=[]
    for y in range(N):
        if y&C!=C:
            w.append(q*v[y])
        else:
            b=y&~X
            w.append(q*v[y]-sum((-1)**((x^y)&X).bit_count()*v[x]
                                      for x in range(N) if x&~X==b))
    return {j:x for j,x in enumerate(w) if x}


def verify():
    r=Random(2026120108)
    for _ in range(48):
        n=r.randrange(3,8)
        g=r.sample(range(n),3)
        z=r.sample(g,r.randrange(1,3))
        X=sum(1<<w for w in z)
        C=sum(1<<w for w in g)^X
        D={j:x for j in range(1<<n) if (x:=r.choice((0,0,-5,-1,3,7)))}
        expect=direct_small(n,D,X,C)
        E=dict(streaming_values(D,X,C))
        assert expect==E
        K=1<<(n-2)
        H,tot,cnt=scan(D,X,C,K)
        assert {(-x,u) for z,x,u in H}==set(sorted(E.items(),key=lambda a:(-a[1]**2,a[0]))[:K])
    for n,d,h in FROZEN:
        hst=frozen_probe(n,d,h)
        data=[(j,k,c,q,x) for j,k,g,c,q,x,a,e in hst]
        expected={15:[(3,0,9692,7,F(4507,4194304))],
          18:[(3,0,65740,8,F(51,33554432)),(3,1,97858,9,F(684097,134217728))]}
        assert data==expected[n]
        print(n,d,"K",1<<(n-2))
        for j,k,G,c,q,x,a,e in hst:
            print("layer/gate",j,k,G,"stream count",c,"den exponent",q,"loss",x,
                  "true best sparse distance lower",float(a),"cumulative upper",float(e))
        assert hst[-1][-2]>({15:F(327,10000),18:F(701,10000)}[n])
    print("48 small exact matrix/top-K controls; no dense frozen vector or readout queried")


if __name__=="__main__":
    verify()
