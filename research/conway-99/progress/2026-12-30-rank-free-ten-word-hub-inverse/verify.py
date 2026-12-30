from itertools import combinations,product
from math import comb
# U[0:2]=leaves, U[2:12]=the five ordinary mate-pairs. Enumerate locations of the U-neighbor of each V-leaf.
pairs={}
for u,v in product(range(12),repeat=2):
 if min(u,v)<2:typ='impossible'
 elif u==v:typ='coincident';force={u,u^1}
 else:typ='distinct';force={u,v}
 if typ!='impossible':
  assert len(force)==2 and force<=set(range(2,12))
  V=[set(a) for a in combinations(range(2,12),4) if force<=set(a)]
  assert len(V)==28 and max(len(x^y) for x,y in combinations(V,2))==4
 pairs[typ]=1+pairs.get(typ,0)
assert pairs=={'impossible':44,'coincident':10,'distinct':90}
# Width of the arm difference on each side. Eight sites implies four neighbors of either physical hub; impossible for an octad.
D=[(i,j)for i,j in product((0,2,4),repeat=2)if i+j>=8]
assert D==[(4,4)]
assert all(7*n>n*(n-1)for n in range(1,8))
assert all(comb(d,2)>=d//2 and ((comb(d,2)==d//2)==(d in(0,2)))for d in range(0,15,2))
# +/- two diagonals, marked unordered side squares, possible opposite leaf edges.
C=range(4);root=[{0,2},{1,3}];sp=[{i,(i+1)%4}for i in C]
opposite=[(i,j)for i,j in combinations(C,2)if not sp[i]&sp[j]]
assert opposite==[(0,2),(1,3)] and 99*(98-14)//2==4158
for edge in opposite:
 for d in root:
  x,y=edge
  assert len(sp[x]&d)==len(sp[y]&d)==1 and (sp[x]&d)!=(sp[y]&d)
print('PASS: 144 ordered local leaf contacts',pairs,'; 28 completions; octad split',D,'; 2 prism orientations')
