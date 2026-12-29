from core import *
from math import comb
import json,sys
from collections import defaultdict
def near(nr):
 pairs=[]
 for p,v in zip(P,V):
  w=nr[p];skip={nr[i]&w for i in range(28) if not ((1<<p)|w)>>i&1}
  pairs.append([(i,j) for i,j in C(v,2) if not nr[i]>>j&1 and (1<<i|1<<j) not in skip])
 return pairs
def tchoice(vp,tips,deg):
 es=[x for x in vp if all(not tips>>i&1 for i in x)]
 if len(es)<10:return []
 ver=sorted({i for ij in es for i in ij})
 dt={i:sum(i in x for x in es)-deg[i] for i in ver}
 if len(ver)!=6 or min(dt.values())<0:return []
 out=[]
 for missing in C([x for x in es if min(dt[i] for i in x)>0],len(es)-10):
  if any(sum(i in x for x in missing)!=dt[i] for i in ver):continue
  out.append(tuple((1<<i)|(1<<j) for i,j in es if (i,j) not in missing))
 return out
