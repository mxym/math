"""Exact small-power matrix algebra intersections and binary subgroup periods."""
from fractions import Fraction as Q
from math import lcm
from random import Random

def zero(n):return [[0]*n for _ in range(n)]
def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def mul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def flat(A):return [v for row in A for v in row]
def rref(c,m):
    A=[list(map(Q,row)) for row in c];i=0;p=[]
    for j in range(m):
        q=next((k for k in range(i,len(A)) if A[k][j]),None)
        if q is None:continue
        A[i],A[q]=A[q],A[i]
        a=A[i][j];A[i]=[v/a for v in A[i]]
        for k in range(len(A)):
            if k!=i and A[k][j]:
                a=A[k][j];A[k]=[v-a*w for v,w in zip(A[k],A[i])]
        p.append(j);i+=1
        if i==len(A):break
    return tuple(tuple(row) for row in A[:i]),p
def orth(A,m):
    rows,p=rref(A,m)
    ans=[]
    for a in range(m):
        if a in p:continue
        x=[Q(0)]*m;x[a]=Q(1)
        for i,j in enumerate(p):x[j]=-rows[i][a]
        ans.append(x)
    return ans
def algebra(A):
    n=len(A);P=eye(n);L=[]
    for _ in range(n):L.append(flat(P));P=mul(P,A)
    return rref(L,n*n)[0]
def directsum(*blocks):
    n=sum(map(len,blocks));A=zero(n);s=0
    for B in blocks:
        for i,row in enumerate(B):A[s+i][s:s+len(B)]=row
        s+=len(B)
    return A
def preserves(alg,W,n):
    ans=rref(W,n)[0]
    for M in alg:
        for v in W:
            x=[sum(M[i*n+j]*v[j] for j in range(n)) for i in range(n)]
            if len(rref(W+[x],n)[0])!=len(ans):return False
    return True

models=[
    ([[2,0],[0,3]],1),
    ([[2,0],[0,-2]],2),
    ([[2,1],[0,2]],1),
    (directsum([[2,2,0],[0,2,2],[0,0,2]],[[-2,-2],[0,-2]],[[5]]),2),
    (directsum([[2]],[[0,-2],[2,0]],[[0,-2],[2,-2]]),12),
    (directsum([[0,-2],[2,-2]],[[-2]],[[3,1],[0,3]]),6)
]
rng=Random(198347)
cnt=periods=finite=0
B=12;H=lcm(*range(1,B+1))
for A,actual in models:
    n=len(A);P=[eye(n)]
    for k in range(1,25):P.append(mul(P[-1],A))
    small={k:algebra(P[k]) for k in range(1,B+1)}
    codual={k:orth(z,n*n) for k,z in small.items()}
    cache={}
    def inter(h):
        listj=tuple(j for j in range(1,B+1) if h%j==0)
        if listj not in cache:
            cache[listj]=rref(orth([row for j in listj for row in codual[j]],n*n),n*n)[0]
        return cache[listj]
    for h in range(1,25):
        assert inter(h)==algebra(P[h])
        cnt+=1
    # Validate extraction for actual lines and subspaces, including invariant and
    # nonperiodic examples; H itself exceeds all direct comparison exponents.
    Ws=[[[int(i==j) for i in range(n)] for j in range(n)],[[int(i==0) for i in range(n)]],[[1]*n]]
    Ws.extend([[[rng.randrange(-2,3) for _ in range(n)] for _ in range(rng.randrange(1,n))] for _ in range(10)])
    for W in Ws:
        direct=next((k for k in range(1,actual+1) if preserves([flat(P[k])],W,n)),None)
        z=H if preserves(inter(H),W,n) else None
        if z:
            for p in (2,3,5,7,11):
                while z%p==0 and preserves(inter(z//p),W,n):z//=p
        assert z==direct
        periods+=1;finite+=z is not None
assert H>12
print("exact small-power algebra intersections:",cnt)
print("binary least-period fixtures:",periods,"; finite orbits:",finite,"; compressed candidate exponent:",H)
