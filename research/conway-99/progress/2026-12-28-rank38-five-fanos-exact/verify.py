from itertools import combinations,product
from collections import Counter
S=lambda i,j: -1 if (i-j)%5 in (1,4) else 1
G=lambda i,j:16 if i==j else 2 if S(i,j)==-1 else 4
def diff(i,j):
 return G(i,j)+G((i+1)%5,(j+1)%5)-G(i,(j+1)%5)-G((i+1)%5,j)
for i,j in combinations(range(5),2):
 assert diff(i,j)%7==(2*S(i,j))%7
 assert [v for v in [-4,-2,0,2,4] if v%7==diff(i,j)%7]==[2*S(i,j)]
counts=Counter()
for v in product((-2,-1,1,2), repeat=5):
 counts[0]+=1
 if sum(v)%7:continue
 counts[1]+=1
 if any(abs(v[i])!=abs(v[j]) and S(i,j)*v[i]*v[j]<0 for i,j in combinations(range(5),2)):continue
 counts[2]+=1
assert counts[0]==1024 and counts[2]==0
print('PASS 10 Fano Gram entries, complete sign words:',counts[0], 'sum-mod-seven:',counts[1], 'after forbidden one-heavy triangles:',counts[2])
