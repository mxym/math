"""Physical 022 reciprocal pair capacity for all two-positive-edge 230s."""
from itertools import combinations,product
from collections import Counter
assert 36+30-2*(2*(7+4))==22
assert 36+22-2*(2*7)==30
cross=[]
for m in range(16):
    A=[[False]*4 for _ in range(4)]
    for a,b in [(0,1),(2,3)]+[(i,2+j) for i,j in product(range(2),repeat=2) if m>>(2*i+j)&1]:A[a][b]=A[b][a]=True
    if any(sum(A[i][j] for j in range(2,4))==0 for i in (0,1)) or any(sum(A[i][j] for j in (0,1))==0 for i in (2,3)):continue
    if any(sum(x and y for x,y in zip(A[i],A[j]))>2-A[i][j] for i,j in combinations(range(4),2)):continue
    cross.append(m)
assert cross==[6,9]
# Each endpoint has 5 opposite neighbors, 1 on the other marked edge.
ss=[sum(1<<j for j in x) for x in combinations(range(7),4)]
fe=[(r,s) for r in ss for s in ss if (r&s).bit_count()<=1]
assert len(fe)==140 and all((r|s)==127 and (r&s).bit_count()==1 for r,s in fe)
b=Counter(sum((u&v).bit_count() for u,v in product(X,Y)) for X,Y in product(fe,repeat=2))
assert min(b)==9 and max(b)==10 and sum(b.values())==19600
print('PASS transfer norms, 2 cross matchings, 140 ordered endpoint footprints, all 19600 paired demands exceed 8',b)

