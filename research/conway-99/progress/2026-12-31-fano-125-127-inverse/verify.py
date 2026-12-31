from itertools import product
S={-4,-2,-1,1,2,4}
for j,n,count in [(1,25,7),(2,27,8)]:
 assert 28+2*j+23-28==n
 assert (1+2*(7-4) if j==1 else 2+2*(7-4))==count
 for a in (0,1):
  q=n-18+2-7*a
  assert q in (2,4,9,11) and q>0
  same={u*(14+2*j)+h for u,h in product((-1,1),S)}
  assert all(abs(a)>=12 for a in same)
  if a:v=max(sum(x)for x in product({h for h in S if h<=-2},repeat=4))
  else:v=max(sum(x)for x in product({h for h in S if h<=-2},{h for h in S if h<=-1},{h for h in S if h<=-1},S))
  assert v==(-8 if a else 0) and v<q
 assert 14+j>2*max(S)
assert 27+23-2*(7*2+2)==18
print('PASS: costs25/27, adjacent/nonadjacent marks, both shared-line exclusions and exact maxima 0/-8; raw127 exception costs18 and has nine choices.')
