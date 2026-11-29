from itertools import combinations
from collections import Counter
from functools import lru_cache, reduce
from random import Random

def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
    return v

def divmod2(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        k=a.bit_length()-b.bit_length()
        a^=b<<k;q|=1<<k
    return q,a

def gcd(a,b):
    while b:a,b=b,divmod2(a,b)[1]
    return a

def xor(L):return reduce(int.__xor__, L, 0)

def pairing(A,u,v):
    w=xor(a for i,a in enumerate(A) if u>>i&1)
    return (v&w).bit_count()&1

def span(vs):
    S={0}
    for v in vs:S|={v^x for x in S}
    return S

def case(n,idx):
    d=2*n+1
    es=tuple(combinations(range(d),2))
    b=[0]*d
    for j,(x,y) in enumerate(es):
        if idx>>j&1:b[x]|=1<<y;b[y]|=1<<x
    B=[0]+[1<<(2*((j-1)//2)+2-((j-1)%2)) for j in range(1,d)]
    M=[[((B[i]>>j)&1)|(((b[i]>>j)&1)<<1) for j in range(d)] for i in range(d)]
    @lru_cache(None)
    def pf(S):
        if not S:return 1
        x,*R=S
        return xor(mul(M[x][y],pf(tuple(R[:u]+R[u+1:]))) for u,y in enumerate(R))
    v=[pf(tuple(j for j in range(d) if j!=i)) for i in range(d)]
    g=reduce(gcd,v,0)
    assert g and g&1
    p,r=zip(*(divmod2(a,g) for a in v))
    assert not any(r)
    assert p[0]&1 and all(not a&1 for a in p[1:])
    assert all(not xor(mul(a,x) for a,x in zip(row,p)) for row in M)
    coef=[sum(((a>>i)&1)<<j for j,a in enumerate(p)) for i in range(max(map(int.bit_length,p)))]
    K=span(coef)
    assert all(not pairing(A,u,v) for A in (B,b) for u in coef for v in coef)
    P=[{v for v in range(1<<d) if not any(pairing(A,v,u) for u in coef)} for A in (B,b)]
    assert P[0]==P[1] and K<=P[0]
    r=len(K).bit_length()-1
    assert len(P[0])==1<<(2*n+2-r)
    assert {v for v in P[0] if all(not pairing(B,v,w) for w in P[0])}==K
    return r, len(coef)-1

rng=Random(20261129)
for n,t in ((2,1024),(3,240),(4,120)):
    d=2*n+1
    b=Counter(case(n, i if n==2 else rng.randrange(1<<(d*(d-1)//2))) for i in range(t))
    print(n,t,sorted(b.items()))
