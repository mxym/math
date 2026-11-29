"""Direct modular permanent, determinant and squarefree coefficient tests."""
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod
from random import Random

def determinant(A,p):
    A=[row.copy() for row in A]
    d=1
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]%p),None)
        if j is None: return 0
        if j!=i:
            A[i],A[j]=A[j],A[i]
            d=-d
        a=A[i][i]%p
        d=d*a%p
        z=pow(a,-1,p)
        for j in range(i+1,len(A)):
            c=A[j][i]*z%p
            if c: A[j]=[(r-c*s)%p for r,s in zip(A[j],A[i])]
    return d%p

def permanent(A,p):
    n=len(A)
    supp=[tuple((j,v%p) for j,v in enumerate(r) if v%p) for r in A]
    @lru_cache(None)
    def rec(i,m):
        if i==n: return 1
        return sum(v*rec(i+1,m|(1<<j)) for j,v in supp[i] if not m>>j&1)%p
    return rec(0,0)

def lift(A,p):
    n=len(A)
    C=[[pow(2,-1,p),1,0],[1,1,1],[0,1,p-1]]
    B=[[0]*(4*n) for _ in range(4*n)]
    for i in range(n):
        B[i][:n]=A[i]
        j=n+3*i
        B[i][j]=B[j][i]=1
        for k in range(3): B[j+k][j:j+3]=C[k]
    return B

def private_basis(A,p):
    n=len(A)
    B=A+[[(i==j)*1 for j in range(n)] for _ in range(p-2) for i in range(n)]
    assert len(B)==(p-1)*n
    assert all(determinant(B[i:i+n],p) for i in range(0,len(B),n))
    return B

def direct_coefficient(A,p):
    """Exact squarefree coefficient from polynomial factors, no matrix permanent."""
    m,n=len(A),len(A[0])
    Q=p-1
    active=[tuple(i for i,row in enumerate(A) if row[j]%p) for j in range(n)]
    live=[0]*(n+1)
    for j in range(n-1,-1,-1):
        live[j]=live[j+1] | sum(1<<i for i in active[j])
    states={0:1}
    all_mask=(1<<m)-1
    for j, support in enumerate(active):
        required=all_mask^live[j+1]
        nxt={}
        terms=[(sum(1<<i for i in I),factorial(Q)*prod(A[i][j] for i in I)%p)
               for I in combinations(support,Q)]
        for a,c in states.items():
            for b,d in terms:
                if a&b: continue
                u=a|b
                if u&required!=required: continue
                nxt[u]=(nxt.get(u,0)+c*d)%p
        states={a:c for a,c in nxt.items() if c}
    return states.get(all_mask,0)

rng=Random(2026)
lifts=singular=zero_perms=counts=0
for p in (3,5,7,11,17,31):
    panels=([[[a,b],[c,d]] for a,b,c,d in product(range(3),repeat=4)] if p==3 else [])
    panels += [[[rng.randrange(p) for _ in range(n)] for _ in range(n)]
               for n in (1,2,3) for i in range(11)]
    for A in panels:
        n=len(A)
        B=lift(A,p)
        a=permanent(A,p)
        assert determinant(B,p)==pow(2,n,p)
        assert permanent(B,p)==(-1)**n*a%p
        singular+=not determinant(A,p)
        zero_perms+=not a
        lifts+=1
        if p<=7:
            D=private_basis(B,p)
            val=direct_coefficient(D,p)
            assert val==pow(factorial(p-1),len(B),p)*(-1)**n*a%p,(A,p,val,a)
            counts+=1
print(f"invertible permanent lift: {lifts} full matrices; {singular} singular inputs; {zero_perms} zero modular permanents")
print(f"multilinear tight coefficient: {counts} direct expansions with explicitly independent row blocks")
