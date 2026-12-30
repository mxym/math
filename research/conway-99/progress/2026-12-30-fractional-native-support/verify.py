from itertools import combinations,product
from math import comb
def comps(n):
 if not n:yield ();return
 for i in range(1,n+1):
  for a in comps(n-i):
   if not a or a[0]>=i:yield(i,)+a
# Complement-pair class sizes can be imbalanced; sum largest possible a*b.
for m in (8,9,10):
 possible=[]
 for halves in range(m-8+1):
  for groups in comps(m-halves):
   costs=[j*j//4 for j in groups];c=comb(halves,2)+sum(costs)
   if 2*c+m//2<m*(15-m):continue
   possible.append((halves,groups))
 if m<10:assert not possible
 else:assert possible==[(0,(10,))]
assert [s for s in range(6)if s*(10-s)>=23]==[4,5]
for k in (3,4,5,6,7,8,9,10,11):
 pairs=[(a,b)for a in range(5)for b in range(6)if(4+a-b)%k==0];C={(a,b):(a+b)*(a+b-1)-a for a,b in pairs}
 if k==3:assert min(C.values())==0 and {q for q,v in C.items()if v==0}=={(0,1),(2,0)}
 elif k==4:assert min(C.values())==0 and {q for q,v in C.items()if v==0}=={(0,0)}
 elif k==5:assert min(C.values())==-1 and min(v for (a,b),v in C.items()if a-b==-4)>=12
 elif k==6:assert min(C.values())==0 and {q for q,v in C.items()if v==0}=={(2,0)}
 else:assert all(a+b>=3 for a,b in pairs)
assert [h for h in (0,3,4,5)if(20-2*h)%3==0]==[4]
C=[(0,1),(1,2),(2,3),(3,0)];opposite=[(i,j)for i,j in combinations(range(4),2)if not set(C[i])&set(C[j])];assert opposite==[(0,2),(1,3)]
# Every negative outside triple would need one of these two antipodal pairs and no pair can repeat.
assert not any(len(set(p))==4 for p in product(opposite,repeat=4))
print('PASS support-8/9/10 pairing bound; orders 3,4,5,6 and >=7; four-cycle isolation and final two slots')
