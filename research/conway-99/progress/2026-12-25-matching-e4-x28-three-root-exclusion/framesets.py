from frames import *
from pathlib import Path
from itertools import combinations
import json
def trans(X):return [sum((r>>j&1)<<i for i,r in enumerate(X))for j in range(8)]
def rearrange(X,pp,nn,nflip=0):
 return tuple(sum((X[2*pp[i//2]+(i&1)]>>(2*nn[j//2]+((j&1)^(1 if nflip and j//2==3 else 0)))&1)<<j for j in range(8))for i in range(8))
def filter(X,case):
 Y=trans(X);eG=[4-r.bit_count()for r in list(X)+Y];pc=sum(v*(v-1)//2 for v in eG)
 if not all(-1<=g<=2 for g in eG)or pc>3:return False
 if case=='d'and pc>=3:return False # Double-cap singleton contributes one extra defect.
 A=[(r<<8)|(1<<(i^1))for i,r in enumerate(X)]+[r|(1<<(8+(i^1)))for i,r in enumerate(Y)]
 for i,j in combinations(range(16),2):
    if (A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2:return False
 for i in (0,2,4,6):
    if (X[i]&X[i+1]).bit_count()!=int(i==6 and case=='e') or Y[i]&Y[i+1]:return False
 return True
def collect(rep):
 C={o:set()for o in 'dez'};base=visit(rep)
 for X,Y in base:
    for m in combinations(range(4),2):
      pp=tuple(m)+tuple(i for i in range(4)if i not in m);a=rearrange(X,pp,range(4))
      if filter(a,'d'):C['d'].add(a)
    for i in range(4):
      p=tuple(k for k in range(4)if k!=i)+(i,);a=rearrange(X,p,range(4))
      if filter(a,'z'):C['z'].add(a)
      for j in range(4):
        n=tuple(k for k in range(4)if k!=j)+(j,);v=rearrange(X,p,n)
        if all((v[k]>>6).bit_count()==1 for k in (6,7)) and (v[6]>>6)!=(v[7]>>6):
          for o in (0,1):
            a=list(rearrange(X,p,n,o));a[6]=(a[6]&63)|64;a[7]=(a[7]&63)|64;a=tuple(a)
            if filter(a,'e'):C['e'].add(a)
 return len(base),{k:sorted(v)for k,v in C.items()}
