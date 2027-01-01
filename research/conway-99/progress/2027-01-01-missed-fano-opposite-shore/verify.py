"""Recheck the Fano class sums and the integer possibilities on Q."""
from itertools import product,combinations_with_replacement
n=0
for p,q,w in product(range(8),range(8),range(16)):
 l=18-p-q-w
 if l<0:continue
 v=(p,q,w,l)
 # Count contacts of the support with the four classes (from its stations).
 D=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
 t=[sum(v[i]*D[i][j] for i in range(4))-4*v[j] for j in range(4)]
 assert sum(t)==180
 assert t[:3]==[18-5*p+3*q-w,18+3*p-5*q-w,54-3*p-3*q-7*w]
 n+=1
hits=[]
for a,b in product(range(8),repeat=2):
 if a+b>7 or 9+3*a!=9+3*b:continue
 tq=18-5*(a+b)
 if tq<0:continue
 assert tq==2*(9-5*a)
 hits.append((a,b))
assert hits==[(0,0),(1,1)]
assert 18-5*3<4
profiles=[x for x in combinations_with_replacement(range(3),5) if sum(x)==4]
assert profiles==[(0,0,0,2,2),(0,0,1,1,2),(0,1,1,1,1)]
assert all(x.count(0)==1+x.count(2) for x in profiles)
print("PASS",n,"support totals, k=0 or 1, and the three exterior Q profiles")

