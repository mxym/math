from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter,defaultdict
import sys,time
def bm(bits):return sum(1<<i for i in bits)
def ids(m):return [i for i in range(14)if m>>i&1]
s12=(1<<12)-1
T=[(i,j)for i,j in combinations(range(14),2)if i^j!=1];J={e:i for i,e in enumerate(T)}
def norm(D,s,w):
 c=bm(2*j for j in range(6)if D>>j&1)
 both=c|(c<<1);sw=s^both;tw=w^(s12^both)
 return (D,s,w) if s<sw else(D,sw,tw)
def frames():
 for d in combinations(range(6),3):
  D=bm(d);aa=[2*i+x for i in d for x in range(2)];ex=[i for i in range(12)if i not in aa]
  for b in product((0,1),repeat=3):
   s=bm(2*i+x for i,x in zip(d,b))
   for ww in combinations(ex,3):
    w=bm(ww);k=(D,s,w)
    if norm(*k)==k:yield k
def W(F):
 D,s,w=F;dorm=bm(i for i in range(12)if D>>(i//2)&1);vtip=[((-2 if s>>i&1 else 2)if dorm>>i&1 else 0)for i in range(12)]+[0,0]
 vr=[]
 for i,j in T:
  if j>=12:
   f= (-vtip[i]//2)if dorm>>i&1 else (1 if ((w>>i&1)!=(j-12))else -1)
  elif dorm>>i&1 and dorm>>j&1:f=-(vtip[i]+vtip[j])//2
  else:f=0
  vr.append(f)
 return (vtip,vr)
def action(g,F):
 D,s,w=F;D1=bm(g[2*j]//2 for j in range(6)if D>>j&1);s1=bm(g[i]for i in ids(s));w1=bm(g[i]for i in ids(w));dm=bm(i for i in range(12)if D1>>(i//2)&1)
 if g[12]==13:w1^=s12^dm
 return norm(D1,s1,w1)
