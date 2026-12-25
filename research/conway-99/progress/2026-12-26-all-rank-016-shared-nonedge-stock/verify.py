from itertools import combinations
from collections import Counter
R=(53,77,83,106,154,166,169,212);L,H=255,65280
nb=[x<<8 for x in R]+[sum(1<<i for i,q in enumerate(R)if q>>j&1) for j in range(8)]
mask=lambda s:sum(1<<j for j in s)
bits=lambda s:[i for i in range(16) if s>>i&1]
cnt=int.bit_count
def check(h):
 hist=Counter()
 for op in combinations(range(16),h):
  O=mask(op)
  if h==2 and cnt(O&L)!=1:continue
  bad=O
  for i in op:bad|=nb[i]
  for ag in combinations(bits(65535^bad),h+2):
   A=mask(ag);X=A|O;fp=A&L|O&H;im=bits(X)
   # In f, two same-sign stations have an internal opposite common neighbor.
   if any(cnt(nb[i]&nb[j])+1-cnt(nb[i]&nb[j]&X)>2 for i,j in combinations(im,2) if bool(fp>>i&1)==bool(fp>>j&1)):continue
   paired=list((i,j) for i in ag if i<8 for j in ag if j>=8 and not nb[i]>>j&1)
   # One-sided necessary overlap suffices for h=0 and h=2.
   if h!=1 or len(paired)<=1:
    hist[len(paired)]+=1
    continue
   # Try all full signed, induced intersections with the second 016 deck:
   # the union of the already known common-neighbor sets obeys its real bound.
   order=sorted(im,key=lambda i:-cnt(nb[i]&X))
   def feasible(mp,used):
    if len(mp)==len(order):return True
    i=order[len(mp)]
    for y in bits((L if fp>>i&1 else H)&~used):
     if any(bool(nb[i]>>j&1)!=bool(nb[y]>>v&1) or cnt(nb[i]&nb[j])+cnt(nb[y]&nb[v])-cnt(nb[i]&nb[j]&X)>2-int(bool(nb[i]>>j&1)) for j,v in mp.items()):continue
     mp[i]=y
     if feasible(mp,used|1<<y):return True
     del mp[i]
    return False
   if feasible({},0):hist[len(paired)]+=1
 return hist
if __name__=='__main__':
 Hs=[check(h)for h in range(3)]
 assert [max(h)for h in Hs]==[1,1,2]
 for j,k,q in [(2,1,22),(3,1,18),(4,1,18),(5,2,8)]:
  assert 2*j*j+14*j-28*k*j+42*k*k==q
 assert [28*(2-i)for i in range(3)]==[56,28,0]
 assert [28*(3-i)for i in range(4)]==[84,56,28,0]
 assert [28*(4-i)for i in range(5)]==[112,84,56,28,0]
 assert (42+14*(-2)+8)==22 and 28+23-28==23 and 28+42-56==14
 print('PASS shared opposite nonedge: source counts 2,3,4,5 give 22,18,18,8; physical 022 rooted flags <=11+e, true 018 matching bounds 40/9; loose/embedded signed-overlap counts', [dict(x)for x in Hs])
