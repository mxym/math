from itertools import combinations
from math import comb
assert 47+116-96==67 and (67-55)//2==6
window=[]
for d in range(7):
 sizes={len(set(range(d))&set(S))for S in combinations(range(6),4)}
 assert sizes==set(range(max(0,d-2),min(4,d)+1))
 if max(sizes)-min(sizes)<=1:window.append(d)
assert window==[0,1,5,6] and 2*comb(6,2)>comb(6,2)
def g(k):return k*(k+1)//2
tbl={}
for d in range(6):
 for h in range(-1,3):
  price=(5-d)*g(h-d)+d*g(h-d+1)
  assert price==sum(g(h-len(set(range(d))&set(S)))for S in combinations(range(5),4))
  tbl[d,h]=price
assert [(d,tbl[d,-1])for d in range(1,6)if tbl[d,-1]<=5]==[(1,4)]
assert [h for h in range(-1,3)if tbl[5,h]<=5]==[2]and tbl[5,2]==5
for d in range(1,5):assert all(h==d-1 for h in range(-1,3)if tbl[d,h]==0)
print('PASS 15 four-of-six choices and all 24 degree-height endpoint prices')
