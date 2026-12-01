"""Exact operator-Schmidt purity screen on the actual four-bank readout."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import numpy as np
from scipy import sparse

if not __debug__:
    raise RuntimeError("Run without -O")


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen,M=set(),[]
        for _ in range(3):
            q=list(range(n));rng.shuffle(q)
            T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            e={tuple(sorted(v)) for t in T for v in combinations(t,2)}
            if e&seen:break
            seen|=e
            M.append(T)
        if len(M)==3:return M
    raise ValueError("generator exhausted")


def update(R,A,n,j,g):
    # Labels R=a+(b<<n) stand for the real orthogonal Pauli basis X^a Z^b.
    # This function stores twice the exact local adjoint to remain integral.
    G=sum(1<<i for i in g)
    C=(R>>n if j&1 else R)&G
    RR=[R];AA=[A*(1+(C==0))]
    D=G
    while D:
        S=C&D
        parity=((S>>g[0])^(S>>g[1])^(S>>g[2]))&1
        sound=(C!=0)&(parity==0)
        if np.any(sound):
            RR.append(R[sound]^(D if j&1 else D<<n))
            AA.append(A[sound]*((-1)**(1+D.bit_count())))
        D=(D-1)&G
    a=np.concatenate(RR);b=np.concatenate(AA)
    h=np.argsort(a,kind="stable");a=a[h]
    jumps=np.r_[0,np.flatnonzero(a[1:]!=a[:-1])+1]
    re=np.add.reduceat(b[h],jumps)
    take=re!=0
    return a[jumps[take]],re[take]


def observable(n,M,d):
    assert d>=5 and d%2==0
    R=np.array([1<<(n+n//2)],dtype=np.int64)
    A=np.array([1],dtype=np.int64)
    den=1
    for j in range(d-1,d-5,-1):
        a=int(np.bitwise_or.reduce(R))
        active=(a&((1<<n)-1))|(a>>n)
        for g in M[j%3]:
            if active&sum(1<<i for i in g):
                R,A=update(R,A,n,j,g)
                den*=2
    assert den**4<=1<<60 and int(A@A)==den**2
    return R,A,den


def pack(R,n,H):
    X=R&((1<<n)-1);Z=R>>n
    a=np.zeros_like(X)
    for k,i in enumerate(H):
        a|=(((X>>i)&1)|(((Z>>i)&1)<<1))<<(2*k)
    return a


def cut_purity(n,R,A,den,T):
    U=[i for i in range(n) if i not in T]
    x=pack(R,n,T);y=pack(R,n,U)
    xx,X=np.unique(x,return_inverse=True)
    yy,Y=np.unique(y,return_inverse=True)
    C=sparse.coo_matrix((A,(X,Y)),shape=(len(xx),len(yy))).tocsr()
    assert C.nnz==len(A)
    if len(yy)<len(xx):C=C.T.tocsr()
    gram=(C@C.T).data
    # Each absolute row inner product <= den^2, and the full sum of
    # squared entries <= den^4 by unit Hilbert-Schmidt normalization.
    return F(int(gram@gram),den**4)


def exact_local_matrix(n,G,j,p):
    L=1<<n;mask=sum(1<<i for i in G)
    T=np.zeros((L,L),dtype=np.int64)
    if not j&1:
        for x in range(L):T[x,x]=(-1)**int(x&mask==mask)
    else:
        q=pow(4,-1,p)
        for x in range(L):
            for y in range(L):
                if x&~mask==y&~mask:
                    T[x,y]=int(x==y)-q*(-1)**((x^y)&mask).bit_count()
    return T%p


def direct_small(n,M,d,p):
    L=1<<n
    O=np.diag([(-1)**(j>>(n//2)&1) for j in range(L)]).astype(np.int64)
    for j in range(d-1,d-5,-1):
        for g in M[j%3]:
            T=exact_local_matrix(n,g,j,p)
            O=(T@O%p)@T%p
    return O


def reconstructed(n,R,A,den,p):
    L=1<<n
    O=np.zeros((L,L),dtype=np.int64)
    u=pow(den,-1,p)
    for s,w in zip(map(int,R),map(int,A)):
        a,b=s&(L-1),s>>n
        for j in range(L):O[j^a,j]+=u*w*(-1)**(b&j).bit_count()
    return O%p


def frozen_probe(n,d):
    M=frozen_matchings(n)
    R,A,den=observable(n,M,d)
    prev=M[(d-5)%3]
    m=len(prev);k=m//2
    table=[]
    for ids in combinations(range(m),k):
        if m%2==0 and 0 not in ids: # complementary cuts are duplicates
            continue
        T=sorted(i for j in ids for i in prev[j])
        table.append((cut_purity(n,R,A,den,T),T))
    assert len(table)==10
    c=F(1,20)
    best,Q=max(table)
    assert 8*best < (1-c*c)**2
    return len(R),den,best,Q


def verify():
    r=Random(2026120109)
    p=65521
    for _ in range(24):
        n=r.choice((3,6))
        M=[]
        for j in range(3):
            t=r.sample(range(n),n)
            M.append([tuple(t[i:i+3]) for i in range(0,n,3)])
        d=r.choice((6,8,10))
        z=observable(n,M,d)
        assert np.array_equal(reconstructed(n,*z,p),direct_small(n,M,d,p))
        R,A,den=z
        T=tuple(range(n//2))
        x=pack(R,n,T);y=pack(R,n,tuple(range(n//2,n)))
        W=np.zeros((4**(n//2),4**(n-n//2)),dtype=np.int64)
        W[x,y]=A
        C=W@W.T
        assert cut_purity(n,R,A,den,T)==F(int(np.sum(C**2)),den**4)
    expected={
        15:(159137,16384,F(8246673,67108864)),
        18:(210985,32768,F(3394261,33554432)),
    }
    for n,d in [(15,16),(18,10)]:
        k,s,p,Q=frozen_probe(n,d)
        assert (k,s,p)==expected[n]
        print(n,d,"Pauli coefficients",k,"denominator",s,
              "largest purity over 10 natural cuts",p,"maximizer",Q,
              "uniform error lower",float((1-(8*float(p))**.5)**.5))
    print("24 independent small exact local-matrix and dense Gram checks")
    print("No complete frozen wavefunction or exact frozen bias queried.")


if __name__=="__main__":
    verify()
