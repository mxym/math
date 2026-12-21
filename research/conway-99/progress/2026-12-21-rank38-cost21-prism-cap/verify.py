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

for a in range(5,11):
    count=Counter(); b=10-a
    for A in combinations(E,a):
        if b and sum(all((x^y).bit_count()==3 for x in A) for y in O)<b:continue
        G=[[12 if x==y else 6-2*(x^y).bit_count() for y in A] for x in A]
        count[rank7(G)]+=1
    print(a,b,sorted(count.items()))
    assert all(r>6 for r in count)
print('U121 <=',2*((8*693+5*839)//2))
