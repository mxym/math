#!/usr/bin/env python3
import sys,json,zlib,base64,runpy
from pathlib import Path
from functools import lru_cache
from itertools import product,combinations
root=Path(__file__).resolve().parent
a=runpy.run_path(str(root/'tight-first.py'))
AB,tb,merge,pop,isos=[a[k]for k in ('AB','tb','merge','pop','isos')]
def allm(A):
 conflict=[0]*25
 for i,j in combinations(range(25),2):
  if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1):
   conflict[i]|=1<<j;conflict[j]|=1<<i
 def visit(m,o,k):
  if k==0:
   if all((r&m).bit_count()+(m>>j&1)<=2 for j,r in enumerate(A)):yield m
   return
  while o:
   b=o&-o;o-=b
   yield from visit(m|b,o&~conflict[b.bit_length()-1],k-1)
 out=[]
 for p in range(128):
  if p.bit_count()>3:continue
  ban=0
  for s in pop(p):ban|=conflict[s]
  if ban&p:continue
  out.extend(visit(p,((1<<25)-128)&~ban,p.bit_count()+2))
 return sorted(out)

def bm(xs):return sum(1<<a for a in xs)
@lru_cache(None)
def boards(I):
 A=AB[I];D=allm(A);return D
def mergecols(i,j,iso,fulljoint=False):
 F,ix=merge(i,j,iso);n=len(F);A=AB[i[0]];B=AB[j[0]];ka=list(range(25));kb=list(map(ix.get,range(25)));sa=tuple(sorted(dict(iso)));sb=tuple(dict(iso)[u]for u in sa);U=bm(sa);W=[ka,kb];pvtA=[x for x in ka if x not in kb];pvtB=[x for x in kb if x not in ka]
 def convert(m,ds):return bm(ds[t]for t in pop(m))

 bans0=[bm(v for v in range(n)if v!=u and (F[u]&F[v]).bit_count()+(F[u]>>v&1)>=2)for u in range(n)]
 col1=[[],[]];rep1=[[],[]]
 for k,(index,dom,pr)in enumerate([(i,W[0],pvtB),(j,W[1],pvtA)]):
  D=boards(index[0])
  for pos,m in enumerate(D):
   q=convert(m,dom); xban=0
   for u in pop(q):xban|=bans0[u]
   if xban&q:continue
   # This new vertex is outside both named supports; test its known neighbours against both named boards.
   if all((q&g).bit_count()+(q>>u&1)<=2 for u,g in enumerate(F)):
    col1[k].append((m,q,(q&U),xban))
  for z in pr:
   opts=[]
   for m in D:
    q=convert(m,dom)
    if (q^F[z])&U:continue
    # Add all known missing incidences adjacent to z into the opposite sheet and check every affected pair.
    fp=list(F);fp[z]|=q
    for u in pop(q):fp[u]|=1<<z
    if any((g&fp[z]).bit_count()+(g>>z&1)>2 for u,g in enumerate(fp)if u!=z):continue
    if any((F[u]&F[v]).bit_count()+(F[u]>>v&1)>=2 for u,v in combinations(pop(fp[z]),2)if not ((F[z]>>u&1)and(F[z]>>v&1))):continue
    opts.append((m,q))
   if not opts:return None
   rep1[k].append((z,opts))
 # Build all local ordinary station/pair marginals plus the common-domain and reciprocal incident-edge couplings.
 rows=[];keys={}
 def add(key,b):
  if key not in keys:keys[key]=len(rows);rows.append(b)
  else:assert b==rows[keys[key]]
  return keys[key]
 def masksheet(k,m):
  w=list(pop(m));return [keys[k,u]for u in w]+[keys[k,u,v]for u,v in combinations(w,2)]
 for k,D in enumerate([A,B]):
  for u,t in enumerate(D):add((k,u),14-t.bit_count())
  for u,v in combinations(range(25),2):add((k,u,v),2-(D[u]>>v&1)-(D[u]&D[v]).bit_count())
 ext=[add(('ext',k),99-n)for k in range(2)]
 allkeys={m[2]for arr in col1 for m in arr}
 mate={t:add(('overlap',t),0)for t in sorted(allkeys)}
 cols=[]
 def addcol(ij):cols.append(ij)
 for k,(D,pr,others)in enumerate([(A,pvtB,pvtA),(B,pvtA,pvtB)]):
  for z,opts in rep1[k]:
   rid=add(('site',z),1)
   for m,q in opts:
    kv=[(a,1)for a in masksheet(k,m)]+[(rid,1)]
    for u in others:
     if q>>u&1:kv.append((add(('promise',min(z,u),max(z,u)),0),1 if k==0 else -1))
    addcol(kv)
  for m,q,u,ban in col1[k]:
   addcol([(a,1)for a in masksheet(k,m)]+[(ext[k],1),(mate[u],1 if k==0 else -1)])
 return cols,rows

P={}
for line in (root/'tight-prices.b85').read_text().splitlines():
 _,p,k,s=line.split();P[int(p),int(k)]=dict(json.loads(zlib.decompress(base64.b85decode(s))))
records=[]
for (i,t),(j,v) in product(tb.items(),repeat=2):
 if i[0]!=160 or j[0]not in (123,130,154,155):continue
 for iso in isos(t,v):
  F,_=merge(i,j,iso)
  if any((F[u]&F[v]).bit_count()+(F[u]>>v&1)>2 for u,v in combinations(range(len(F)),2)):continue
  cols,rhs=mergecols(i,j,iso)
  z=P.pop((i[1],j[0]))
  cost=sum(z.get(k,0)*v for k,v in enumerate(rhs))
  assert cost<0 and all(sum(z.get(k,0)*v for k,v in col)>=0 for col in cols)
  records.append((i,j,len(cols),cost))
assert len(records)==8 and not P 
print("PASS eight ray prices:",sum(v[2]for v in records),"columns, prices",min(v[-1]for v in records),max(v[-1]for v in records))
