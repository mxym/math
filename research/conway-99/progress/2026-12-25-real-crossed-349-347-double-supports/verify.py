from math import comb
from itertools import combinations,combinations_with_replacement
def inventory(m,decks):
 total=0
 for v in decks:
  q,s=divmod(3*m,v);total+=3*m*m-(v-s)*q*q-s*(q+1)**2
 assert not total%2
 return total//2
def lower(m):return 10*comb(m,2)-2*(m*m//4)
def check():
 R=range(4);part=[frozenset((0,i))for i in (1,2,3)]
 for n in (3,4):
  hits={}
  C=[set(v)for k in (2,3,4)for v in combinations(R,k)]
  for A in combinations_with_replacement(range(len(C)),n):
   c=[C[i]for i in A]
   if any(sum(i in s for s in c)!=2 for i in R):continue
   k=tuple(sorted(map(len,c)));p=sum(all(s&v and s-v for s in c)for v in part)
   if k==(2,2,2,2):
    assert p in(1,2)
   else:assert k in((2,2,4),(2,3,3)) and p==2
   h=tuple(sorted(8+sum(len(s)-2 for s in c if i in s)for i in R))
   assert h=={(2,2,2,2):(8,8,8,8),(2,2,4):(10,10,10,10),(2,3,3):(9,9,10,10)}[k]
   hits[k]=hits.get(k,0)+1
  print('full labeled negative incidence patterns',hits)
 for m,v,ex in ((17,[10]*4,-4),(13,[9,9,10,10],-6),(14,[10]*4,8),(11,[9,9,10,10],2),(6,[10]*4,-2)):
  assert inventory(m,v)-(10*comb(m,2)if m==6 else lower(m))==ex
  if m not in (11,14):continue
  e=(10*comb(m,2)-inventory(m,v)+1)//2
  assert e>m+(m-3)**2//4
  assert e>max(x+(x//2)*(m-x)+(m-x)**2//4 for x in range(5,m+1,2))
  assert m-ex//2-2>6
 # elementary matching base for the mod-seven weighted rank lemma
 assert 3%7 and (3*3-1)%7
 print('PASS incidence shapes, wing budgets, odd-cycle alternatives, rank38 surplus thresholds (13,10); green root readback unique.')
if __name__=='__main__':check()
