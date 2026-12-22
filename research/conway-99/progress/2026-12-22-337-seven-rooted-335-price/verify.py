"""Replay the finite rounding and F7 rank arithmetic in the seven-set proof."""
from itertools import combinations
from fractions import Fraction as Q
weights=(15,13,21,7,21,7,21,7,0,0,0,0,0,0)
pen=sum(min((weights[i]+weights[j])%8,(-(weights[i]+weights[j]))%8)**2
        for i,j in combinations(range(14),2) if i//2!=j//2)
assert pen==480
assert (49*Q(31,2)+42-Q(pen,64))/2==397
def rank(a):
    a=[list(r) for r in a]
    t=0
    for j in range(len(a[0])):
        p=next((i for i in range(t,len(a)) if a[i][j]%7),None)
        if p is None:continue
        a[p],a[t]=a[t],a[p]
        w=pow(a[t][j]%7,-1,7)
        a[t]=[w*z%7 for z in a[t]]
        for i in range(t+1,len(a)):
            k=a[i][j]
            a[i]=[(x-k*y)%7 for x,y in zip(a[i],a[t])]
        t+=1
    return t
G=[[5 if i==j else (2 if (i<4)==(j<4) else 6) for j in range(7)] for i in range(7)]
rs=[rank(G)]
for i,j in [(0,1),(0,4),(4,5)]:
    A=[r[:] for r in G]
    A[i][j]-=1;A[j][i]-=1
    rs.append(rank(A))
assert rs==[7,7,7,6]
print('Rounding penalty:',Q(pen,64),'GF(7) ranks:',rs)
