"""Exact first-two-bank nonflat autocorrelation without a state vector."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def mask(T):
    return sum(1<<i for i in T)


def bits(x):
    while x:
        a=x&-x
        yield a
        x^=a


def subsets(M):
    q=M
    while True:
        yield q
        if not q:return
        q=(q-1)&M


def parity(x):
    return (-1)**x.bit_count()


def lc_tables(B,a,b):
    """All local sums with an arbitrary subset of pinned coordinates."""
    tables=[]
    for G in B:
        M=mask(G)
        s={x:parity(x&b)*(-1)**(int(x==M)+int((x^(a&M))==M))
           for x in subsets(M)}
        T={}
        for free in subsets(M):
            fixed=M^free
            for y in subsets(fixed):
                T[fixed,y]=sum(s[y|z] for z in subsets(free))
        tables.append((M,T))
    return tables


def x_autocorr(A,B,a,b):
    """P=X^a Z^b on the X-chart state after D_A then R_B."""
    if (a&b).bit_count()&1:
        return F(0),0
    T=lc_tables(B,a,b)
    S=[mask(r) for r in A]
    def rec(j,k,v,w):
        if j==len(S):
            y=w
            for M,h in T:
                y*=h[k&M,v&M]
                if not y:break
            return y,1
        M=S[j]
        p,c=rec(j+1,k,v,w)
        if a&M:
            r,g=rec(j+1,k|M,v,-4*w)
            u,h=rec(j+1,k|M,v|(a&M),-4*w)
            return p+r+u,c+g+h
        r,g=rec(j+1,k|M,v,8*w)
        return p+r,c+g
    p,g=rec(0,0,0,parity(a))
    return F(p,16**len(A)),g



def x_pair_product_reference(A,B,a,b):
    """Independent source amplitude expansion refactored over B blocks."""
    S=[mask(G) for G in A]
    J=[(0,1)]
    for Q in S:
        J.extend((j|Q,-4*k) for j,k in list(J))
    T=[]
    for G in B:
        M=mask(G);f=a&M
        L={}
        for jl in subsets(M):
            for jr in subsets(M):
                v=0
                for x in subsets(M):
                    y=x^f
                    if not x&jr and not y&jl:
                        v+=parity(x^y^(x&b))*(-1)**(int(x==M)+int(y==M))
                L[jl,jr]=v
        T.append((M,L))
    Z=0
    for l,p in J:
        for r,q in J:
            v=p*q
            for M,L in T:
                v*=L[l&M,r&M]
                if not v:break
            Z+=v
    return F(Z,16**len(A))


def adj_pauli(o,G,reflected):
    """Twice the exact Pauli adjoint, using local derivative with 2 nonzero points."""
    M=mask(G);Z={}
    def add(s,t,c):
        Z[s,t]=Z.get((s,t),0)+c
    for (a,b),c in o.items():
        u=(b if reflected else a)&M
        if not u:
            add(a,b,2*c)
        else:
            for v in subsets(M):
                if (v&u).bit_count()&1:continue
                w=c if not v else -parity(v)*c
                add(a^v if reflected else a,b if reflected else b^v,w)
    return {s:t for s,t in Z.items() if t}


def prefix_bias(n,M,d,reference=False):
    """Known physical readout after a SHORT true prefix d>=2, not the frozen endpoint."""
    assert 2<=d<=5
    t=1<<(n//2)
    R={(t,0) if d&1 else (0,t):1}
    den=1
    for j in reversed(range(2,d)):
        act=0
        for a,b in R:act|=a|b
        for G in M[j%len(M)]:
            if act&mask(G):
                R=adj_pauli(R,G,j&1)
                den*=2
    where=0;v=F(0)
    for (a,b),c in R.items():
        q,k=x_autocorr(M[0],M[1],b,a)  # all H change chart, with Pauli sign
        if reference:
            assert x_pair_product_reference(M[0],M[1],b,a)==q
        v+=parity(a&b)*c*q
        where+=k
    return v/den,len(R),where


def walsh(v):
    v=v[:]
    j=1
    while j<len(v):
        for b in range(0,len(v),2*j):
            for i in range(b,b+j):
                x,y=v[i],v[i+j]
                v[i],v[i+j]=x+y,x-y
        j*=2
    return v


def direct_firsttwo_x(n,A,B):
    N=1<<n
    V=[1]*N
    for G in (A,):
        S=list(map(mask,G))
        for x in range(N):V[x]=(-1)**sum(x&t==t for t in S)
    V=walsh(V)
    S=list(map(mask,B))
    for x in range(N):V[x]*=(-1)**sum(x&t==t for t in S)
    return V,N*N


def raw_physical(n,M,d):
    N=1<<n
    V=[1]*N
    for j in range(d):
        Z=list(map(mask,M[j%len(M)]))
        for x in range(N):
            V[x]*=(-1)**sum(x&t==t for t in Z)
        V=walsh(V)
    return F(sum((-1)**(x>>(n//2)&1)*v*v for x,v in enumerate(V)),N**(d+1))


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen,M=set(),[]
        for _ in range(3):
            w=list(range(n));rng.shuffle(w)
            B=[tuple(w[i:i+3]) for i in range(0,n,3)]
            S={tuple(sorted(p)) for g in B for p in combinations(g,2)}
            if S&seen:break
            seen|=S;M.append(B)
        if len(M)==3:return M
    raise ValueError("generator exhausted")


def verify():
    r=Random(2026120111)
    q=0
    for n in (3,6,9):
        for _ in range(12):
            M=[]
            for i in range(3):
                w=r.sample(range(n),n)
                M.append([tuple(w[a:a+3]) for a in range(0,n,3)])
            V,N=direct_firsttwo_x(n,*M[:2])
            for _ in range(6):
                a,b=r.randrange(1<<n),r.randrange(1<<n)
                expect=F(sum(parity(x&b)*z*V[x^a] for x,z in enumerate(V)),N)
                assert x_autocorr(M[0],M[1],a,b)[0]==expect
                q+=1
            d=r.choice((2,3,4,5))
            assert prefix_bias(n,M,d)[0]==raw_physical(n,M,d)
    print("small independent exact Pauli and readout controls",q,36)
    for n,d in [(15,16),(18,10)]:
        M=frozen_matchings(n)
        a=(1<<n)-1
        w=x_autocorr(M[0],M[1],a,0)
        y=prefix_bias(n,M,4,True)
        assert x_pair_product_reference(M[0],M[1],a,0)==w[0]
        print(n,d,"true first-two all-wire X-coordinate shift",w,
              "physical readout of first FOUR banks (not full endpoint)",y)
        expect={15:(F(347,2048),25,2298),18:(F(697,4096),25,4596)}[n]
        assert y==expect and y[2] < 1<<n
    print("No original frozen final readout or full state computed.")


if __name__=="__main__":
    verify()
