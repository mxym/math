"""Bounded-degree inner inverses, exact rank-bit ANFs, and signed physical fibre weights."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_fixed_affine_guard_search import affine, ix, mul, odd, out, rank

def masks(n,d):
    return [sum(1<<i for i in R) for k in range(d+1)
        for R in combinations(range(n),k)]

def xor(L):
    p=0
    for q in L:p^=q
    return p

def matmul(A,B):
    return [[sym(mul(a,B[k][j]) for k,a in enumerate(row))
        for j in range(len(B[0]))] for row in A]

def sym(P):
    t=set()
    for q in P:t^=q
    return t

def inner(A,p,D):
    m,n=len(A),len(A[0]);S=masks(p,D);N=len(S)
    L=defaultdict(int)
    for i in range(m):
        for j in range(n):
            for k in range(n):
                for l in range(m):
                    pol=mul(A[i][k],A[l][j])
                    for a,e in enumerate(S):
                        aidx=(k*m+l)*N+a
                        for u in pol:L[i,j,u|e]^=1<<aidx
    truth={(i,j,t) for i in range(m) for j in range(n) for t in A[i][j]}
    ans=affine(tuple((L[w],int(w in truth)) for w in (set(L)|truth)),n*m*N)
    if ans is None:return None
    u,B=ans
    return [[{e for a,e in enumerate(S) if u>>((k*m+l)*N+a)&1}
        for l in range(m)] for k in range(n)]

def matval(A,z):
    return [sum(out(A[i][j],z)<<i for i in range(len(A))) for j in range(len(A[0]))]

def apply(A,x):
    return xor(A[j] for j in ix(x))

def pdet(A):
    if not A:return {0}
    return sym(mul(P,pdet([r[:j]+r[j+1:] for r in A[1:]]))
        for j,P in enumerate(A[0]) if P)

def low_rank_bits(E,bits):
    n=len(E)
    return [sym(pdet([[E[i][j] for j in C] for i in C])
               for C in combinations(range(n),1<<k)) for k in range(bits)]

def random_verify():
    rng=Random(399);hist=Counter()
    for h in range(72):
        m=1+h%4;n=1+(h//4)%4;p=2
        P=masks(p,2)
        A=[[{u for u in P if rng.randrange(3)==0} for j in range(n)] for i in range(m)]
        degree=next(d for d in range(p+1) if inner(A,p,d) is not None)
        G=inner(A,p,degree);E=matmul(A,G)
        assert matmul(E,A)==A and matmul(E,E)==E
        B=low_rank_bits(E,3)
        table=[]
        for z in range(1<<p):
            X=matval(A,z);Y=matval(G,z);Z=matval(E,z);r=rank(X)
            assert sum(out(t,z)<<j for j,t in enumerate(B))==r
            target=rng.randrange(1<<m)
            weights=[1-2*rng.randrange(2) for _ in range(1<<n)]
            found=apply(Z,target)==target
            C=Counter()
            for w in range(1<<n):
                v=w^apply(Y,target^apply(X,w))
                if found:
                    assert apply(X,v)==target
                    C[v]+=1
            expected={x for x in range(1<<n) if apply(X,x)==target}
            assert set(C)==expected and (not found or set(C.values())=={1<<r})
            sign=sum(weights[x] for x in expected)
            assert sign==sum(C[q]*weights[q] for q in C)/(1<<r)
            table.append(r)
        hist[degree,min(table),max(table)]+=1
    assert all(any(a==i for a,_,_ in hist) for i in range(3))
    assert any(lo<hi for _,lo,hi in hist)
    return [sum(v for (d,lo,hi),v in hist.items() if d==i) for i in range(3)],sum(v for (d,lo,hi),v in hist.items() if lo<hi)

def vpair(z):
    a,b=z&1,z>>1
    return (1^b^(a*b)) | ((a^b)<<1)

def fixture():
    values={vpair(z) for z in range(4)}
    assert values=={1,2,3}
    def C(p,t):
        return [vpair(p),0,((t|2)<<2),((1|t<<1)<<2)]
    matrices=[C(p,t) for p in range(4) for t in (0,1)]
    assert {rank(A) for A in matrices}=={2,3}
    for u,v in combinations(range(1,16),2):
        assert any(rank([odd(u&w)|(odd(v&w)<<1) for w in A])<2 for A in matrices)
    # Pointwise row basis for the rotating block.
    for z in range(4):
        V=vpair(z)
        q=(V&1)|(((V&1)^1)<<1)
        assert odd(V&q)
        # This is also the binary matrix completing the first row V.
        cut=((V&1)^1)|((V&1)<<1)
        assert rank([V,cut])==2
        for U in range(4):
            for X in range(4):
                a=odd(U&cut)|((X>>1)<<1)
                b=((a>>1)^(X&1))|(((a&1)^odd(U&V))<<1)
                assert ((a&1)*(a>>1))^odd(a&b)^((b&1)*(b>>1))==odd(V&U)*(X&1)
    exact=[]
    for marker in (0,1):
        raw=0
        for z in range(4):
            for t in (0,1):
                for a in range(16):
                    for b in range(16):
                        a0,a1=a&3,a>>2
                        b0,b1=b&3,b>>2
                        h=(a0&1)*(a0>>1)^(b0&1)*(b0>>1)^odd(a&b)
                        h^=t*((a1&1)*(a1>>1)^(b1&1)*(b1>>1)^marker)
                        raw+=1-2*h
        physical=4*F(raw,4*2*256)
        assert physical==(F(3,4) if not marker else F(-1,4))
        exact.append((physical,physical*physical,1-(1-physical*physical)**2))
    assert exact[0][2]>F(2,3) and exact[1][2]<F(1,3)
    return exact

if __name__=="__main__":
    print("inner-inverse degree counts and varying-rank points:",random_verify(),flush=True)
    print("physical amplitude, return probability, OR-two probability:",fixture(),flush=True)
    print("moving-rank physical fibres: exact PASS")
