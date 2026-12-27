#!/usr/bin/env python3
"""Exact rational two-step exclusions as signed-integer inequalities. Standard library only."""
import sys,runpy,json,zlib,base64
from pathlib import Path
from itertools import product,combinations
from collections import Counter
root=Path(__file__).resolve().parent
base=runpy.run_path(str(root/'verify.py'));AB,isos,merge,pop,steps=[base[k]for k in ('AB','isos','merge','pop')]+[base['tables'][1]]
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

from functools import lru_cache
@lru_cache(None)
def diags(i,k):
 if i[0]!=k[0]:return []
 e=bm_(i[1:]);u=bm_(k[1:]);A=AB[i[0]];Sa=list(range(25))
 t=[1 if l<7 else -1 for l in Sa]
 uu=[(t[l]+3*(e>>l&1),t[l]+3*(e>>l&1))for l in Sa]
 vv=[(t[l]+3*(u>>l&1),t[l]+3*(u>>l&1))for l in Sa]
 return [dict(m)for m in isos((A,uu,Sa),(A,vv,Sa))]
def bm_(xs):return sum(1<<u for u in xs)
def canon(i,j,v):
 vals=[]
 for a,u in product(steps,repeat=2):
  for L in diags(i,a):
   for R in diags(j,u):
    s=tuple(sorted((L[x],R[y])for x,y in v));vals.append((a,u,s));vals.append((u,a,tuple(sorted((y,x)for x,y in s))))
 return min(vals)
def reps():
 out={};n=0
 for (i,U),(j,V)in product(steps.items(),repeat=2):
  for v in isos(U,V):
   F,ix=merge(i,j,v)
   if max((F[a]&F[b]).bit_count()+(F[a]>>b&1)for a,b in combinations(range(41),2))>2:continue
   key=canon(i,j,v);out.setdefault(key,[]).append((n,i,j,v));n+=1
 return out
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
for a in range(5):
 for line in (root/('two-prices-%d.b85'%a)).read_text().splitlines():
  _,n,s=line.split();assert int(n)not in P;P[int(n)]=dict(json.loads(zlib.decompress(base64.b85decode(s))))
R=reps();assert len(R)==42 and sum(map(len,R.values()))==288
out={};terms=0;den=[]
for key,orbit in R.items():
 n,i,j,v=orbit[0];assert n==min(r[0]for r in orbit)
 if n==0:
  assert len(orbit)==4 and i[0]==j[0]==101;continue
 cols,rhs=mergecols(i,j,v)
 z=P.pop(n);assert all(0<=k<len(rhs) and isinstance(w,int)for k,w in z.items())
 price=sum(z.get(k,0)*q for k,q in enumerate(rhs))
 assert price<0 and min(sum(z.get(k,0)*s for k,s in col)for col in cols)>=0
 terms+=len(cols);den.append(price);out[n]=[len(orbit),len(cols),price]
assert not P and len(out)==41
print('PASS 42 orbits, 41 strict prices;',terms,'columns; RHS range',min(den),max(den),'one four-marked 101/101 orbit remains')
