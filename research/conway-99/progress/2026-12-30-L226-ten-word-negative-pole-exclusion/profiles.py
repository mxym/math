import sys
from itertools import *
from collections import Counter
cs=range(4)
P=[(1<<i)|(1<<j)for i,j in combinations(cs,2)]
def opts(c):
 # (positive count, list E masks in wing, Icount, singleton histogram, full negative-overlap array)
 i,j=(c-1)%4,(c+1)%4
 out=[]
 for cols in [()]+list(combinations_with_replacement((0,1<<c|1<<i,1<<c|1<<j,1<<i|1<<j),2)):
  t=cols.count(0);q=2+t-len(cols)//2
  one=tuple((4 if x==c else 5 if x in (i,j)else 0)-q*(x!=(c+2)%4)-sum(z>>x&1 for z in cols) for x in cs)
  if min(one)<0:continue
  C=Counter({1<<x:one[x] for x in cs});C[15^(1<<((c+2)%4))]+=q;C.update(cols);C[0]-=t # zero-bit sites E+ counted separately
  assert sum(C.values())==10-t
  out.append((t,cols,q,one,tuple(q+sum(k&z==k for z in cols)for k in P)))
 return out
O=[opts(c)for c in cs]

trip=14
def find():
 stats=Counter()
 ff={}
 for k in range(5):
  ff[k]=[]
  for f in product(*(range((2 if m in(5,10) else 4)-((m&trip)==m))for m in P)):
   if sum(f)!=4+k:continue
   y=tuple(5-(trip>>h&1)-sum(n for m,n in zip(P,f)if m>>h&1)for h in range(4))
   if min(y)<0:continue
   ff[k].append((f,y))
 for C in product(*O):
  t=sum(c[0]for c in C);k=sum(bool(c[1])for c in C)
  if t not in (4,5,6) or C[2][0]!=2:continue
  for f,y in ff[k]:
   if any(not 3<=C[c][4][p]+C[c+2][4][p]+f[p]+int((P[p]&trip)==P[p])<=6 for c,p in [(0,P.index(10)),(1,P.index(5))]):continue
   ok=1
   for c in range(4):
    d=(c+1)%4;p=P.index((1<<c)|(1<<d));v=f[p]+int((P[p]&trip)==P[p]);u,w=C[c][4][p],C[d][4][p]
    if abs(u-w)>1 or u+w+v>10 or v==3 and min(u,w)<3:ok=0
   if not ok:continue
   stats['wings',t]+=1
   # 4 positive contacts and 4 pure zero contacts, exactly two tips per wing, no carried color among bits 1..3.
   if any(C[c][0]+C[c][3][0]<2 for c in range(4)):continue
   # all seven/two mask true far sites need different 2tip labels per wing
   far=[trip]+[m for m,n in zip(P,f)for _ in range(n)]
   for c in range(4):
    V=list(C[c][1])+[15^(1<<((c+2)%4))]*C[c][2]+[1<<i for i,z in enumerate(C[c][3])for j in range(z)]
    assert len(V)==10
    match={};can=[[v for v in combinations(range(10),2) if not (V[v[0]]|V[v[1]])&m]for m in far]
    def rec(i,seen):
     for v in can[i]:
      if v in seen:continue
      seen.add(v)
      if v not in match or rec(match[v],seen):match[v]=i;return True
     return False
    if not all(rec(i,set())for i in sorted(range(len(far)),key=lambda i:len(can[i]))):ok=0;break
   if not ok:continue
   stats['open',t]+=1;yield C,f,y
 print('hist',stats,file=sys.stderr)

for C,f,y in find():
 O=[[-1,14]]+[[c,x]for c in range(4)for x in C[c][1]]+[[-1,1<<i]for i,n in enumerate(y)for j in range(n)]
 assert len(O)==10
 print(*[a for v in O for a in v],*[h for cc in C for h in (cc[2],*cc[3])],*f)
