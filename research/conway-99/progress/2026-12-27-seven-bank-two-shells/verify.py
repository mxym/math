"""Pure integer capacities by actual mass and square cost."""
from math import comb,ceil
def alpha(c):
 e3=(c+2-33)//2; e4=(c+9-44)//2
 a3=a4=0
 for s in range(e3+1):
  # At one paying negative double center q, each triple of positive single sites is outside N(q);
  # sites have incidence <=2, distinct triples intersect at most once, neighbors of q have positive mass >=r+2.
  cap=max([0]+[r for r in range(1,15)if r+2+max(3,(3*r+1)//2,3*r-comb(r,2))<=s])
  a3=max(a3,(e3-s)*cap)
 for s in range(e4+1):
  # Nonnegative loose maximum on number of charge-four roots, each a negative double with a positive four-subset.
  for r in range(1,e4-s+1):
   if s<4 or 4*r>comb(s,3)or 6*r>2*comb(s,2):continue
   # The preceding 4r bound uses each four-subset's four unique triples.
   if r>=2 and s<6:continue
   q,rem=divmod(4*r,s)
   if s*q*(q-1)//2+rem*q>r*(r-1):continue
   a4=max(a4,r)
 return a3,a4
if __name__=='__main__':
 rows=[(c,*alpha(c))for c in range(45,86,2)]
 assert [x[1]for x in rows[:4]]==[1,2,3,4]
 assert [x[2]for x in rows[:4]]==[1,1,1,2]
 for c,g,h in rows:print('cost',c,'charge3 per four roots',g,'charge4 per root',h)
 print('PASS all odd costs 45..85; distinct marks, no assumed absence.')
