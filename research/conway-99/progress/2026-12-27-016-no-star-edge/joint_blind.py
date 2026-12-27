from itertools import combinations_with_replacement
from collections import Counter
from fractions import Fraction
from math import comb

best={}
for s0 in combinations_with_replacement(range(6),12):
 m=12-s0.count(0); S=sum(s0)
 if any(s>=m for s in s0 if s):continue
 # Min integer conflict for x single labels at each incidence of this physical edge.
 costs=sorted([v for q in s0 for v in range(q,35)])
 costs=[0]+list(__import__('itertools').accumulate(costs[:30]))
 for x in range(31):
  if (S+x)%3:continue
  r=(S+x)//3
  if x>r or 3*r-2*x>comb(m,2):continue
  if sum(min(s,m-1-s) for s in s0 if s)<3*(r-x):continue
  if sum(s*(5-s) for s in s0)<max(0,13-r)*(r-x)+max(0,9-r)*x:continue
  c=int(costs[x])+max(0,8*r-144-2*(x//2),int(r==18 and x<2))
  if (r,x) not in best or best[r,x][0]>c:best[r,x]=(c,s0)
assert all(2*r+3*x<=37+5*c and 9*r+14*x<=170+20*c for (r,x),(c,s) in best.items())
print("PASS:",len(best),"edge bins, joined disjoint tip and blind K2 debits")
# The published 221-coefficient identity in d0025f38 has the positive row
# (259-D) with the following multiplier. Dropping other nonnegative rows
# yields U <= C0 - q0*(259-D). Optional immutable input hash check below.
den=5249615071054262472021579722018949512283544694238991794794060703499799
C0=Fraction(2539138626979386265937785020714142854752866498992118913878998875384064739,den)
q0=Fraction(16770769379814351127313720933763940572319484235017814675289744492909600,den)
dmax=(117810+20*(C0-259*q0))/(512-20*q0)
assert 512>20*q0 and 247<dmax<248
import sys
if len(sys.argv)>1:
 import base64,gzip,hashlib,json
 from pathlib import Path
 packed=Path(sys.argv[1]).read_bytes()
 assert hashlib.sha256(packed).hexdigest()=="a7587cfbf22e987199d208f840062e695a3d38101713679a875b7e29aae11e2e"
 rec=json.loads(gzip.decompress(base64.b64decode(packed)))
 assert Fraction(rec['v'])==C0 and Fraction(dict(rec['i'])['uniform/D259'])==q0
print("PASS: original upper price plus its 259-D slack, D<248.")
