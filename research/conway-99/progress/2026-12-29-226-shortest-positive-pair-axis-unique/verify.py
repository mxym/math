from itertools import product, combinations
from math import comb
from collections import Counter
# Every possible symmetric pair of root profiles consistent with the controls; deliberately over-retain profiles.
n=0
for n3,n4 in product(range(5),range(3)):
 profiles=[]
 for p1,p3,r2,z3 in product(range(3),range(3),range(3),range(3)):
  p4=n4;p2=2-p4-p3-p1
  if p2<0 or p3+z3!=n3 or p1+p4+r2+z3>2:continue
  wt=8+2*p3+p4-2*p1-2*r2-n3
  assert wt==8+p3+p4-2*p1-2*r2-z3
  profiles.append((p3,wt))
 for (a,w),(b,v) in product(profiles,repeat=2):
  over=n4+max(0,a+b-n3)
  assert w+v-2*over<=16
  n+=1
for bright in (0,1):
 ro=8+bright;rd=18-ro
 # ||b+1_(B+D)||² includes the shared root contribution if blind.
 assert 26+22+2*(-6+1-bright-rd)==18
 if bright:assert (15-rd,ro)==(6,9)
cases=[]
for a in range(7):
 privO=11-a;sharedO=9-privO;sharedD=6-a
 if sharedO<0 or 4*a>3*privO:continue
 j=4-sharedO
 if j>=4:why='degree4 in Z'
 elif j==3 and sharedD>2:why='more than two degree3 zeros'
 else:
  assert sharedO>=2 and 2*4-(3+sharedD)>2
  why='three common positive neighbors'
 cases.append((a,why))
assert [a for a,_ in cases]==[2,3,4]
# Actual 4-regular Fano block (complement of the cyclic (7,3,1) design).
A=range(7)
def adj(a,b):return (b-a)%7 not in (0,1,3)
squares=Counter()
for P in combinations(A,2):
 HB={b for b in A if all(adj(a,b) for a in P)}
 assert len(HB)==2
 for Q in combinations(A,2):
  HA={a for a in A if all(adj(a,b) for b in Q)}
  assert len(HA)==2
  if HB&set(Q) or HA&set(P):continue
  E=set(product(P,HB));EE=set(product(HA,Q))
  assert len(E|EE)==8
  Nr=set(A)-set(Q);assert HB<=Nr and len(Nr-HB)==3
  assert (24-11)-len(Nr)==len(E|EE) and 4>len(Nr-HB)
  squares[sum(adj(a,b) for a,b in product(P,Q))]+=1
assert sum(squares.values())==168
print('PASS:',n,'ordered baseline profiles; Fano transfer norm 18 both root roles;',cases,'; 168 marked Fano square pairs',dict(sorted(squares.items())),': eight leaves, at most three common tips, four required.')
