"""Fixed 99-point graph, finite seven residues; local support obstructions for fields Af=3f in F7."""
from itertools import product
from collections import Counter
from functools import lru_cache
def hist(s,n):
 if n==1:yield (s,);return
 for j in range(s+1):
  for r in hist(s-j,n-1):yield (j,)+r
W=list(range(1,7));M=[[t*a%7 for a in W]for t in W]
def analyze(ns,md=14):
 m=sum(ns);types=[]
 for vi,nv in enumerate(ns):
  if not nv:types.append(set());continue
  v=vi+1;av=[n-int(a==vi)for a,n in enumerate(ns)];S=set()
  for tup in product(*[range(1+min(a,md))for a in av]):
   d=sum(tup)
   if d<1 or d>md or sum((j+1)*t for j,t in enumerate(tup))%7!=3*v%7:continue
   S.add(tup)
  types.append(S)
 # Global number of outside degree-2 points is bounded by all opposite pairs and small inner paths.
 while True:
  if any(n and not a for n,a in zip(ns,types)):return False,()
  prev=sum(map(len,types));new=[]
  earn=4*sum(ns[i]*ns[5-i]for i in range(3))-30*m+2*m*m
  floors=[]
  for i,x in enumerate(types):
   if not x:floors.append(0);continue
   floors.append(min((sum(s)*(sum(s)-2)+s[5-i]+2*sum(s[j]*s[5-j]for j in range(3)))for s in x))
  if sum(n*f for n,f in zip(ns,floors))>earn:return False,()
  mind=[min(map(sum,S)) if S else 100 for S in types]
  for vi,ss in enumerate(types):
   v=vi+1;use=set()
   if not ss:new.append(use);continue
   # A,B with the exact old S common-path contributions relaxed to independent minima.
   oppmin=[min(sum(t)-2+t[5-vi]for t in z) if z else 100 for z in types]
   # Weighted local color equations, over all six multiplicative signs.
   sw=[sum(n*w for n,w in zip(ns,ww))for ww in M]
   am=[[min(sum(q*a for q,a in zip(t,ww)) for t in z)if z else 100 for z in types] for ww in M]
   for t in ss:
    d=sum(t);cost=d*(d-2)+t[5-vi]+2*sum(t[j]*t[5-j]for j in range(3))
    if sum(n*f for n,f in zip(ns,floors))+cost-floors[vi]>earn:continue
    if sum(x*(y-1)for x,y in zip(t,mind))>2*m-16:continue
    if sum(x*y for x,y in zip(t,oppmin))+t[5-vi]>2*m-30+2*ns[5-vi]:continue
    if any(sum(x*y for x,y in zip(t,amn))+sum(x*y for x,y in zip(t,ww))+7*(14-d)>12*ww[vi]+2*sm for ww,sm,amn in zip(M,sw,am)):continue
    use.add(t)
   new.append(use)
  types=new
  if sum(map(len,new))==prev:return True,types

from itertools import combinations_with_replacement
from pathlib import Path
import json

def mat(ns,types,far=False):
 m=sum(ns);occ=[i for i,n in enumerate(ns)if n];pair=list(combinations_with_replacement(occ,2));diff=[(i,j)for i,j in pair if i<j];ngrp=2 if far else 1;g0=36 if far else 99-m;g1=60-m;ls=len(occ)+ngrp
 cols=[];groups=[]
 def col(c,t,g):
  isS=c>=0
  r=([int(c==i)for i in occ]+[int(not isS and g==j)for j in range(ngrp)]+list(t[i]for i in occ)
     +[(t[j]if c==i else -t[i]if c==j else 0)for i,j in diff])
  for i,j in pair:
   if i==j:q=t[i]*(t[i]-1)+(t[i]if c==i else 0)
   else:q=2*t[i]*t[j]+(t[j]if c==i else 0)+(t[i]if c==j else 0)
   r.append(q)
  if far:r+=list((t[i] if not isS and g==0 else 0)for i in occ)
  cols.append(r);groups.append((c,t,g))
 for c in occ:
  for t in sorted(types[c]):col(c,t,-1)
 ex=[t for t in product(*[range(n+1)for n in ns])if sum((i+1)*k for i,k in enumerate(t))%7==0]
 for g in range(ngrp):
  md=(10,8)[g] if far else 14
  for t in ex:
   if sum(t)<=md:col(-1,t,g)
 rhs=[ns[i]for i in occ]+([g0,g1]if far else [g0])+[14*ns[i]for i in occ]+[0]*len(diff)+[(2*ns[i]*(ns[i]-1)if i==j else 4*ns[i]*ns[j])for i,j in pair]+([6*ns[i]for i in occ]if far else [])
 return cols,rhs

def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))
def main():
    allcerts=json.loads(Path(__file__).with_name('certificates.json').read_text())
    table=[]
    for m in range(16,18):
        docs={tuple(n):(w,v) for n,w,v in allcerts[str(m)]}
        assert len(docs)==len(allcerts[str(m)])
        classes=0; used=set(); left=[]
        for ns in hist(m,6):
            if sum(a*x for a,x in zip(W,ns))%7 or sum(a*a*x for a,x in zip(W,ns))%7:continue
            if ns!=min(tuple(ns[(u*a%7)-1] for a in W) for u in W):continue
            classes+=1;ok,types=analyze(ns)
            if not ok:continue
            if ns not in docs:
                left.append(ns);continue
            used.add(ns);w,val=docs[ns];cols,rhs=mat(ns,types)
            assert dot(w,rhs)==val<0 and all(dot(w,c)>=0 for c in cols)
        assert used==set(docs)
        assert left==({16:[(0,6,2,2,6,0),(1,3,4,4,3,1)],17:[(0,1,4,6,4,2),(1,1,5,7,1,2),(2,2,3,4,4,2)]}[m])
        table.append((m,classes,len(used),left))
    for row in table: print(*row)
if __name__=='__main__': main()
