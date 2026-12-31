"""Unlabelled 5x5 double-exception kernels."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixed import *
import itertools
from functools import lru_cache
def bits(q):return [j for j in range(10)if q>>j&1]
G=list(itertools.permutations(range(5)))
perms=[[sum(1<<p[i]for i in range(5)if v>>i&1)for v in range(32)]for p in G]
def can(t):return min(tuple(sorted(p[k]for k in t))for p in perms)
def ro(rows):
 if any((a&b).bit_count()>2 for a,b in combinations(rows,2)):return False
 sm=[s for s in rows if b(s)==2];lg=[s for s in rows if b(s)==4]
 return not(any(x&y for x,y in combinations(sm,2)) or len(lg)>1 or lg and any(x&~lg[0]for x in sm))
def allK():
 bag={};cols=[m for m in range(32)if 2<=b(m)<=4]
 for rs in combinations(cols,5):
  if not ro(rs):continue
  K=adj(rs);ds=tuple(k&31 for k in K[5:]);e=sum(map(b,ds))
  if not(14<=e<=16 and all(2<=b(m)<=4 for m in ds)and ro(ds)):continue
  a=can(rs);b0=can(ds);k=min(a,b0)
  if k in bag:continue
  bag[k]=adj(k)
 return list(bag.values())
def specs(K):
 r4=sum(b(k)==4 for k in K[5:]);l4=sum(b(k)==4 for k in K[:5])
 need=[0,0]
 for i,k in enumerate(K):
  if b(k)==2:need[i<5]|=k
 def masks(k):
  mreq=need[k]
  return [m for m in range(1024)if 2<=b(m)<=3 and not(mreq&~m)and all(b(m&d)<=2-((m>>i)&1)for i,d in enumerate(K))]
 if l4 and r4:yield ();return
 X=masks(0)if not r4 else [None];Y=masks(1)if not l4 else [None]
 for x,y in product(X,Y):
  if x is not None and y is not None and b(x&y)>2:continue
  yield tuple(([ (x,-2,2-b(x)) ]if x is not None else [])+([ (y,2-b(y),-2) ]if y is not None else []))
 if not l4 and not r4:
  for m in range(1024):
   if b(m)==4 and not((need[0]|need[1])&~m)and all(b(m&d)<=2-((m>>i)&1)for i,d in enumerate(K)):yield ((m,-2,-2),)
def sig(K,sp,p):
 e=sum(map(b,K))//2
 N=14*e-162;vs=Counter()
 for i,k in enumerate(K):vs[(3-b(k))*(1 if i<5 else-1)]+=1
 for(m,h,j),n in p.items():vs[-2*b(m&31)-b(m>>5)-3*h]+=n
 if N==34 and (max(vs)>2 or min(vs)<-2 or vs[2]>1 or vs[-2]>1):return False
 return True
