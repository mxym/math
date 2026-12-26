from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction
from math import comb
def parts(s,k=6):
 if k==0:
  if s==0:yield ()
  return
 for j in range(s+1):
  for n in parts(s-j,k-1):yield (j,)+n
def scale(n,k):
 r=[0]*6
 for i,v in enumerate(n):r[(k*(i+1))%7-1]=v
 return tuple(r)
def canonical(s):
 return [n for n in parts(s)if sum((j+1)*v for j,v in enumerate(n))%7==0 and all(n<=scale(n,k)for k in range(1,7))]
def inside(n):
 s=sum(n);O=[i for i in range(6)if n[i]]
 R={a:[]for a in O}
 for a in O:
  nn=[v-int(j==a)for j,v in enumerate(n)]
  for q in product(*[range(l+1)for l in nn]):
   d=sum(q)
   if not 1<=d<=min(14,2*s-15):continue
   if (sum((j+1)*q[j]for j in O)-3*(a+1))%7:continue
   R[a].append(q)
 while True:
  if any(not R[a]for a in O):return None
  ds={a:min(map(sum,R[a]))for a in O}
  if 2*sum(n[a]*n[5-a]for a in O)<s*(30-2*s)+sum(n[a]*ds[a]*(ds[a]-2)for a in O):return None
  old=sum(map(len,R.values()))
  for a in O:
   def ok(q):
    y=sum(q[j]*(ds[j]-1)for j in O);d=sum(q)
    if y>2*s-16 or 2*n[5-a]<30-2*s-d+y:return False
    return all(not q[j]or any(z[a] for z in R[j])for j in O)
   R[a]=[q for q in R[a]if ok(q)]
  if sum(map(len,R.values()))==old:return R

def full(n,R):
 s=sum(n);O=list(R);cols=[(a,q)for a in O for q in R[a]]
 for q in product(*[range(v+1)for v in n]):
  if sum(q)<=14 and sum((j+1)*q[j]for j in O)%7==0:cols.append((-1,q))
 def col(a,q):
  z=[int(a==t)for t in [-1,*O]]+[q[j]for j in O]
  z.extend((a==i)*q[j]-(a==j)*q[i] for i,j in combinations(O,2))
  for i in O:
   for j in O:
    if j>i:continue
    if i==j:z.append(q[i]*(q[i]-1)+(a==i)*q[i])
    else:z.append(q[i]*q[j]+(a==i)*q[j])
  return z
 b=[99-s]+[n[t]for t in O]+[14*n[j] for j in O]+[0 for i,j in combinations(O,2)]
 for i in O:
  for j in O:
   if j<=i:b.append(2*n[i]*(n[j]-(i==j)))
 return b,(col(a,q)for a,q in cols)
import json
from pathlib import Path
D=Path(__file__).resolve().parent
db=json.loads((D/'prices12-14.json').read_text());extra=json.loads((D/'prices15.json').read_text());assert db.keys().isdisjoint(extra);db.update(extra)
kept={12:{(0,0,6,6,0,0)},13:set(),14:{(0,0,7,7,0,0),(0,6,1,1,6,0)},15:{(0,0,6,8,0,1)}}
nrows=[];tests=0;mins=[];stock=[]
for s in range(1,16):
 ns=canonical(s);outs=[];fark=0;local=0
 for n in ns:
  R=inside(n)
  if R is None:continue
  local+=1;key=','.join(map(str,n))
  if n in kept.get(s,set()):assert key not in db;outs.append(n);continue
  v=db.pop(key);b,columns=full(n,R);assert len(b)==len(v)
  rhs=sum(x*y for x,y in zip(b,v));assert rhs>0;mins.append(rhs);fark+=1
  for C in columns:
   assert len(C)==len(v) and sum(x*y for x,y in zip(C,v))<=0;tests+=1
 assert set(outs)==kept.get(s,set());stock.append((len(ns),local,fark,len(outs)))
print('canonical / local / certificate / not excluded by row-price:',stock)
assert stock==[(0,0,0,0),(1,0,0,0),(2,0,0,0),(4,0,0,0),(6,0,0,0),(14,0,0,0),(19,0,0,0),(33,0,0,0),(49,0,0,0),(75,0,0,0),(104,0,0,0),(154,5,4,1),(204,36,36,0),(283,193,191,2),(371,364,363,1)]
assert not db and len(mins)==594
for s,S in kept.items():
 for n in S:
  w=min((tuple(sorted((i if i<=3 else i-7)for i,v in enumerate((0,)+scale(n,c))for _ in range(v)))for c in range(1,7)),key=lambda w:(sum(j*j for j in w),w))
  assert sum(w)==0
  assert (len(w),sum(x*x for x in w))in [(12,12),(14,14),(14,20),(15,18)]
assert min(6*u+2*max(0,64-3*u) for u in range(19,100))==128
assert (135212+128-59180)//14==5440
print('PASS 594 exact strict prices;',tests,'physical row columns checked; minimum integer rhs',min(mins),'; every nonisotropic mod-seven reduction of an integral -4 field needs at least 16 sites.')
