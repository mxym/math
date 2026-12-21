"""Standard-library finite graph and rational inequality checks."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import ceil
def det(A):
    B=[list(map(Q,r)) for r in A]; D=Q(1)
    for j in range(len(B)):
        p=next((i for i in range(j,len(B)) if B[i][j]),None)
        if p is None:return Q()
        if p!=j:B[p],B[j]=B[j],B[p];D=-D
        d=B[j][j];D*=d
        for i in range(j+1,len(B)):
            z=B[i][j]/d;B[i]=[u-z*v for u,v in zip(B[i],B[j])]
    return D
profiles={}
for n in range(1,6):
    E=list(combinations(range(n),2)); found={}
    for m in range(1<<len(E)):
        A=[[0]*n for _ in range(n)]
        for k,(i,j) in enumerate(E):
            if m>>k&1:A[i][j]=A[j][i]=1
        U={0}
        while True:
            V=U|{j for i in U for j in range(n) if A[i][j]}
            if U==V:break
            U=V
        if len(U)!=n:continue
        L=[[2*(i==j)-A[i][j] for j in range(n)]for i in range(n)]
        if det(L)!=0:continue
        if any(det([[L[i][j]for j in S]for i in S])<0
               for k in range(1,n) for S in combinations(range(n),k)):continue
        deg=tuple(sorted(map(sum,A)));found[deg]=found.get(deg,0)+1
    profiles[n]=found
assert profiles=={1:{},2:{},3:{(2,2,2):1},4:{(2,2,2,2):3},
    5:{(1,1,1,1,4):5,(2,2,2,2,2):12}}
for n,d,r in [(29,8,18),(28,9,16),(16,10,9)]:
    assert ceil(Q(784*n,783+n+63*d))==r
q=lambda a,b:Q(-10+27*a+9*b,8)
B={(0,0),(0,1),(0,2),(1,0),(1,1)}
assert max((1-q(a,b))**2 for a,b in B)==Q(81,16)
assert (1-q(1,0))**2==Q(81,64)
base=378*Q(81,16)-56*Q(243,64)
inc=Q(81,2)*76+2268
assert (base,inc)==(1701,5346)
assert 28*Q(45,2)**2+2*(base+inc)==28269<Q(630**2,14)
assert [(c,n,n-4*c) for c in range(9,14) for n in range(4*c,53) if n-c<=30]==[(9,36,0),(9,37,1),(9,38,2),(9,39,3),(10,40,0)]
print('PASS 1..5 connected critical isotypes, all projector bounds, and rank-29 Schur check.')
