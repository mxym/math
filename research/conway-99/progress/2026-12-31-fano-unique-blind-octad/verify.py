from itertools import combinations
from math import comb
for d in (2,3,4):
    g=2**d; m=16//g
    labels=[0]*(m-1)+[j for j in range(1,g) for _ in range(m)]
    assert len(labels)==15 and all(sum((u&v).bit_count()%2 for v in labels)==8 for u in range(1,g))
    w=[sum(v==labels[i]^labels[j] for k,v in enumerate(labels) if k not in (i,j)) for i,j in combinations(range(15),2)]
    assert min(w)<2
Q=[[4,0,0,2,8],[0,0,0,0,14],[0,0,0,6,8],[2,0,3,1,8],[2,2,1,2,7]];n=[14,8,7,14,56]
assert all(sum(a)==14 for a in Q)
for i,j in combinations(range(5),2):assert n[i]*Q[i][j]==n[j]*Q[j][i]
for i in range(5):
 for j in range(5):assert sum(Q[i][k]*Q[k][j]for k in range(5))==12*(i==j)-Q[i][j]+2*n[j]
assert 2*7**2+(2*490+2883)//3==1385
print('PASS d=2,3,4 ruled out by two-common-block condition; 5-cell equitable quotient; 98+1287=1385.')
