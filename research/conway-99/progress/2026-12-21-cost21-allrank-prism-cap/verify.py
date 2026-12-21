from itertools import combinations
from collections import Counter
E=[w for w in range(32) if w.bit_count()%2==0]
O=[w for w in range(32) if w.bit_count()%2==1]
def rank7(M):
    A=[[v%7 for v in row] for row in M];k=0
    for c in range(len(A)):
        p=next((i for i in range(k,len(A)) if A[i][c]),None)
        if p is None:continue
        A[p],A[k]=A[k],A[p];iv=pow(A[k][c],-1,7)
        for i in range(k+1,len(A)):
            f=iv*A[i][c]%7
            for j in range(c,len(A)):A[i][j]=(A[i][j]-f*A[k][j])%7
        k+=1
    return k
R=Counter()
for A in combinations(E,10):
    G=[[12 if x==y else 6-2*(x^y).bit_count() for y in A] for x in A]
    r=rank7(G)
    if r>8:continue
    cs=[abs(sum((1-2*(x>>i&1))*(1-2*(x>>j&1)) for x in A)) for i,j in combinations(range(6),2)]
    assert max(cs)>=6
    R[r,max(cs)]+=1
print(R)
