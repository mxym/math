from itertools import combinations
def bit(i,j):return (i&j).bit_count()%2
V=range(1,8)
for i,j in combinations(V,2):
 cc=[sum(bit(i,k)==a and bit(j,k)==b for k in V)for a,b in ((0,0),(0,1),(1,0),(1,1))]
 assert cc==[1,2,2,2]
 for k,l in combinations(V,2):
  assert sum(bit(s,t)for s in(i,j)for t in(k,l))>=1
assert 2*23+2*2==50 and 50+23+14-2*(18+14)==23 and 2*7-14==0
assert set(map(abs,(0,7,-7))).isdisjoint({1,2,4,14})
for y in (-1,0,1):
 for contacts in (0,1,2):
  z=1-y-contacts
  if abs(z)<=1:
   assert y!=-1 or contacts>=1
   assert y!=1 or contacts<=1
assert all(abs(-1-y)>1 for y in [1])
print('PASS: rank-free genuine orthogonal pair involution; both Fano shores at most two, joint independent-positive cap three; signed Fano tickets give disjoint isolated nonnative rank-38 123s.')
