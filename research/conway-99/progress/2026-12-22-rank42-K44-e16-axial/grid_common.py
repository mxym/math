from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import comb,lcm
from functools import lru_cache
from pathlib import Path
import json, sys

T=tuple((1<<i)|(1<<j) for i,j in combinations(range(8),2)); Id={s:i for i,s in enumerate(T)}
VA=tuple(i for i,t in enumerate(T) if t<16)
VB=tuple(i for i,t in enumerate(T) if not(t&15))
WW=tuple(Id[(1<<a)|(16<<b)] for a in range(4) for b in range(4))
Wc={u:i for i,u in enumerate(WW)}
S=tuple(0 if i in VA else 1 if i in VB else 2 for i in range(28))
vol=tuple(1 if i in Wc else 5 for i in range(28))
F=tuple(a|b for a in T if a<16 for b in T if not(b&15))
FI=tuple(tuple(i for i,t in enumerate(T) if t&f==t) for f in F)
FZ={q:tuple(inds for f,inds in zip(F,FI) if q==0 or (f&q).bit_count()==1) for q in (0,*T)}
@lru_cache(None)
def kcomp(d,edges):
 if not edges:return ((),) if not any(d) else ()
 u,v=edges[0];out=[]
 for m in range(min(d[u],d[v])+1):
  dd=list(d);dd[u]-=m;dd[v]-=m
  out+=((m,)+x for x in kcomp(tuple(dd),edges[1:]))
 return tuple(out)
@lru_cache(None)
def link(words):
 if not words:return True
 a=words[0];seen=set()
 for i,b in enumerate(words[1:],1):
  if b in seen or a&b:continue
  seen.add(b)
  if link(words[1:i]+words[i+1:]):return True
 return False
@lru_cache(None)
def comp(a,b,da,db):
 if min(da+db,default=0)<0:return ()
 aa=tuple(combinations(range(len(a)),2)); bb=tuple(combinations(range(len(b)),2));
 ii=tuple(Id[(1<<a[i])|(1<<a[j])] for i,j in aa); jj=tuple(Id[(1<<b[i])|(1<<b[j])] for i,j in bb);
 return tuple(tuple((q,c) for q,c in zip(ii+jj,x+y) if c) for x in kcomp(da,aa) for y in kcomp(db,bb))

def patterns(a,b,da,db,wl):
 a=tuple(a);b=tuple(b);aa=[da]*len(a);bb=[db]*len(b)
 for w in wl:
  aa[a.index(w//4)]-=1;bb[b.index(4+w%4)]-=1
 yield from comp(a,b,tuple(aa),tuple(bb))

