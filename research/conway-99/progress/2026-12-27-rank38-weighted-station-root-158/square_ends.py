
from itertools import combinations_with_replacement,accumulate
from fractions import Fraction as F
from functools import lru_cache
from math import comb
@lru_cache(None)
def states(n):
 V={}
 for s0 in combinations_with_replacement(range(6),n):
  m=n-s0.count(0);S=sum(s0)
  if not m or any(s>=m for s in s0 if s):continue
  cs=tuple(sum(s>=t for s in s0)for t in(2,3,4,5));P=sum(min(s,m-1-s)for s in s0 if s);W=sum(s*(5-s)for s in s0);costs=[0]+list(accumulate(sorted(v for s in s0 for v in range(s,35))[:30]))
  for x in range(31):
   if (S+x)%3:continue
   r=(S+x)//3
   if not r or x>r or 3*r-2*x>comb(m,2)-max(0,m-6):continue
   if P<3*(r-x) or W<max(0,13-r)*(r-x)+max(0,9-r)*x:continue
   # each of its 2s-1 potential other through-labels are distinct (s lines, x global outer uses)
   if any(2*t+1-m>x for t,z in enumerate((0,m,*cs))if z):continue
   C=costs[x]+max(0,8*r-144,int(r==18));u=(r,x,m,*cs)
   V[u]=min(C,V.get(u,9999))
 return tuple(sorted((r,x,m,*cs,c)for (r,x,m,*cs),c in V.items()))


from fractions import Fraction
from math import floor

def profile(h,j):
 for eta in(0,1):
  if eta==0 and 2*j==h or eta==1 and not j:continue
  for r,x,m,*rest in states(h-1-eta):
   cs=rest[:-1];c=rest[-1]
   if any(num>((2*j-2*eta)*int(2*s<=h-2-eta-1)+(h-2*j-int(not eta))*int(2*s<=h-2-eta))for s,num in enumerate(cs,2)):continue
   ds=[m,*cs,0];ns=[ds[s-1]-ds[s]for s in range(1,6)]
   def lo(s):return max(0,2*s+1-m,s-(r-x),2*x-((3*r-x)-s))
   # y=number of lines for which u is outer on this particular square. All y sum to 2x.
   # can leverage the globally attained marginal lower/upper bounds on y within fixed multiplicity type.
   L=[lo(s)*n for s,n in enumerate(ns,1)]
   H=[min(s,x)*n for s,n in enumerate(ns,1)]
   if sum(L)>2*x or sum(H)<2*x:continue
   E=[1,eta,r-2*x]
   V=[4*r,2*(r+m)+4*max(0,14-h-int(not eta)-x),2*(r+m)+(14-h)*r-4*r*int(not eta)]
   costs=[]
   for s,n in enumerate(ns,1):
    # exact matching needed by number of outer standings for each label. At least nA actual labels need ≥a outer appearances; nB can receive ≥a opposite outer appearances.
    l=lo(s);u=min(s,x);totmin=max(L[s-1],2*x-sum(H)+H[s-1]);totmax=min(H[s-1],2*x-sum(L)+L[s-1])
    costs.append(2*totmin-s*n)
    for a in range(s//2+1,s+1):
     def lower_count(a):
      if n==0 or u<a:return 0
      if l>=a:return n
      return max(0,(totmin-n*(a-1)+(u-a))//(u-a+1))
     # opposite end must have at most s-a outer uses; number of available positions with y<=b bounded by n-min#(y>=b+1).
     costs.append(lower_count(a)+lower_count(s-a+1)-n)
   yield eta,r,c,[4*v for v in E]+V+[4*v for v in costs]

rows={(10,3):[-29687500,11062500,343750,0,-4750000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
(10,4):[-34625000,15365384,185096,0,-2370192,-1110576,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
(10,5):[-8000000,0,-69293,0,0,-3168478,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
(11,4):[2919969,4278201,657012,0,-9184451,0,0,0,-32139,0,0,0,-192835,0,0,0,0,0,0,0],
(11,5):[-61140845,65117957,331426,0,0,-4781690,-146566,0,-16285,0,0,0,0,0,0,0,0,0,0,0],
(12,5):[8873007,977589,489915,0,-9871513,0,-491035,0,-164176,0,0,-251992,-245766,0,0,0,-6225,0,0,0],
(12,6):[5631565,0,307513,0,0,-5898324,-466827,0,-113619,0,-86449,0,0,0,0,0,0,0,0,0],
(13,6):[5177631,4962719,517543,0,-9989035,-10964,-1013157,0,0,-266081,0,-195175,-260964,0,0,0,0,0,0,0],
(14,7):[9784628,0,347663,-121345,-10000000,0,-860934,0,-99391,0,0,-171689,-180329,0,-231407,0,0,0,0,0]}

# The first three multipliers price equalities; all subsequent rows are upper constraints.
# For rigor, pay for the biggest adverse column residual for each eligible tip category.
mx=[];nall=0
for (h,j),y in rows.items():
 assert len(y)==20 and all(i<=0 for i in y[3:]) and 10**7+y[4]+y[5]>=0
 B=[h,2*j,0,168,84-comb(14-h,2)+(7-h+j),comb(h,2)-j+24*(14-h)]+[0]*14
 assert len(B)==len(y)
 L=[0,0]
 for eta,r,c,v4 in profile(h,j):
  assert len(v4)==len(y)
  tmp=32*10**6*c-237*10**6*r-8*sum(a*b for a,b in zip(y,v4))
  L[eta]=min(L[eta],tmp);nall+=1
 low=F(sum(a*b for a,b in zip(y,B)),10**6)+F((h-2*j)*L[0]+2*j*L[1],32*10**6)
 mx.append(floor(-8*low))
assert max(mx)<=5787, mx
assert set(rows)=={(h,j)for h in range(10,15)for j in range(h-7,h//2+1)}
assert 237*(comb(9,3)//4)<5787
print('PASS root ceilings',mx,'columns',nall,'max',max(mx))
# The published 221-coefficient identity in d0025f38 has the positive row
# (259-D) with the following multiplier. Dropping other nonnegative rows
# yields U <= C0 - q0*(259-D). Optional immutable input hash check below.
den=5249615071054262472021579722018949512283544694238991794794060703499799
C0=Fraction(2539138626979386265937785020714142854752866498992118913878998875384064739,den)
q0=Fraction(16770769379814351127313720933763940572319484235017814675289744492909600,den)
dmax=(99*5787+176*(C0-259*q0))/(3792-176*q0)
assert 3792>176*q0 and 158<dmax<159
import sys
if len(sys.argv)>1:
 import base64,gzip,hashlib,json
 from pathlib import Path
 packed=Path(sys.argv[1]).read_bytes()
 assert hashlib.sha256(packed).hexdigest()=="a7587cfbf22e987199d208f840062e695a3d38101713679a875b7e29aae11e2e"
 rec=json.loads(gzip.decompress(base64.b64decode(packed)))
 assert Fraction(rec['v'])==C0 and Fraction(dict(rec['i'])['uniform/D259'])==q0
print("PASS: original upper price plus its 259-D slack, D<159.")
