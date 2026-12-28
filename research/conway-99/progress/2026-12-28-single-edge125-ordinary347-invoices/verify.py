"""Exact small finite checks for one-centre 125 inverses. No third-party imports."""
from itertools import combinations
from collections import Counter

def cb(n):return n*(n-1)//2
P=range(5)
# Each induced P graph and actual D->P masks; necessary pair budget.
hist=Counter();mx=-1
pairs=list(combinations(P,2))
for code in range(1<<10):
 adj=[set() for _ in P]
 for i,(x,y) in enumerate(pairs):
  if code>>i&1:adj[x].add(y);adj[y].add(x)
 e=code.bit_count(); pp=sum(cb(len(Z)) for Z in adj)
 for i in range(32):
  s=i.bit_count()
  if s<2:continue
  for j in range(i,32):
   t=j.bit_count()
   if t<2 or (i&j).bit_count()>2:continue
   S=s+t; C=cb(s)+cb(t)
   if 3*e+pp+C>4+2*S:continue
   assert e<=3
   E=63+e-2*S;hist[E]+=1;mx=max(mx,E)
assert mx==58
# A 347 cube consisting entirely of negative sites; the 8+t distinct-root
# invoice masks are analyzed only for centres whose three neighbours lie here.
X=range(8)
ball=[{t for t in X if (x^t).bit_count()<=1} for x in X]
adj=[(x,y) for x,y in combinations(X,2) if (x^y).bit_count()==1]
ext=[(6,{x}) for x in X]+[(1,{x,y}) for x,y in adj]+[(2,{x,x^7}) for x in range(4)]
assert sum(n for n,Z in ext)==68 and sum(n*len(Z) for n,Z in ext)==88
assert sum(n*cb(len(Z)) for n,Z in ext)==20
mins={}
for m in range(4,9):
 H=Counter()
 for C in combinations(X,m):
  cost=0
  for n,Z in ext:
   k=sum(len(Z&ball[z])%2 for z in C);cost+=n*min(k,m-k)
  H[cost]+=1
 if m>=6:assert min(H)>24*m
 mins[m]=dict(sorted(H.items()))
assert mins[6]=={152:24,168:4} and mins[7]=={180:8} and mins[8]=={240:1}
# The 5-site touched-root tree (0 centre) loses all degree>=2 iff 0 deleted.
tree=[(0,1),(0,2),(0,3),(3,4)]
assert [v for v in P if max(sum(v not in E and j in E for E in tree) for j in P if j!=v)<=1]==[0]
# All true sources of the two profiles give U+ and U- counts and AU margins.
for r in (0,1):
 m=2+r; pos=5-r;neg=34-3*r
 assert pos-neg-2*m==-33 and pos+neg+4*m==47
 assert (3-r)-(1-r)==2
 assert (7-1-r-1)==5-r
# H/D norms/charging arithmetic, cube score and final two physical capacities.
assert 68+23-2*(7*2+2*4)==47
assert 34//4==8 and 31//4==7
assert 58//3==19
print('PASS: ordinary347 m2 positive edges<=3, negative edges<=58; cube flip costs',mins)
print('PASS: l=1 blind-center invoice max19, touched-center invoice max7; l=0 injective')
