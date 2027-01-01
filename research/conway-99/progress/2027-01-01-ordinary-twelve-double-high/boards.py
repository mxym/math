from itertools import combinations as C,permutations as pm,product as prod
from functools import lru_cache
from pathlib import Path
import sys,time,argparse
D=Path(__file__).resolve().parent
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
N=list(range(12));U,V=10,11; mate=lambda x,y: x<10 and y==(x^1)
E=[e for e in C(N,2) if not mate(*e)]
def et(a,b): return tuple(sorted((a,b)))
def matching(t):
 if not t: yield (); return
 for j in range(1,len(t)):
  i=t[0];k=t[j]
  if mate(i,k):continue
  for m in matching(t[1:j]+t[j+1:]):yield tuple(sorted(((i,k),)+m))
def orbits():
 cases=[]
 for x,y in [(0,1),(0,2)]:
  group=[]
  for p in pm(range(5)):
   for b in prod(range(2),repeat=5):
    w=tuple(2*p[i//2]+((i&1)^b[i//2])for i in range(10))
    if {w[x],w[y]}=={x,y}:group.append(w)
  for n in [4,5]:
   t=tuple(i for i in range(10)if n==5 or i not in (x,y))
   for m in matching(t):
    if et(x,y)in m:continue
    co=min(tuple(sorted(et(w[a],w[b])for a,b in m))for w in group)
    if m==co:cases.append((x,y,n,m))
 return cases
def enc(data):
 x,y,n,pairs=data
 pool=IDPool();L=[]
 Var=lambda *p:pool.id(tuple(p))
 def up(ws,k):
  ws=list(ws)
  if k<0:L.append([]);return
  if len(ws)<=k:return
  if k==0:L.extend([-v]for v in ws);return
  if k==1 and len(ws)<=14:L.extend([-v,-w]for v,w in C(ws,2));return
  L.extend(CardEnc.atmost(ws,k,vpool=pool,encoding=EncType.seqcounter).clauses)
 def eq(ws,k):
  ws=list(ws);up(ws,k);up([-v for v in ws],len(ws)-k)
 def low(ws,k):
  ws=list(ws);up([-v for v in ws],len(ws)-k)
 h={e:Var('h',e)for e in E};p={e:Var('p',e)for e in E};g={e:Var('g',e)for e in E}
 known={}
 for t,w in [(U,x),(V,y)]:
  for q in N:
   if t!=q:known[et(t,q)]='p' if q==w else 'h'
 DUV={}
 for u,v in pairs:
  B=tuple(sorted((u,v,U,V)))
  pe=et(x,U) if x in (u,v) else et(y,V) if y in (u,v) else (u,v)
  DUV[B]=pe
  for e in C(B,2):
   if e in known and known[e]!=('p' if e==pe else 'h'):raise ValueError(e)
   known[e]='p'if e==pe else 'h'
 for e in E:
  eq([h[e],p[e],g[e]],1)
  if e in known:L.append([{'p':p,'h':h}[known[e]][e]])
 eq(h.values(),37);eq(g.values(),1)
 roles={};sel={};aff={e:[]for e in E};ready={e:[]for e in E};tri={};through={(t,e):[]for t in (U,V)for e in E if t not in e}
 for B in C(N,4):
  es=list(C(B,2))
  if any(e not in h for e in es) or U in B and V in B and B not in DUV:continue
  ok=[e for e in es if known.get(e)!='h' and all(known.get(f)!='p'for f in es if f!=e) and not any(t in B and w in B and w not in e for t,w in ((U,x),(V,y)))]
  if not ok:continue
  z=sel[B]=Var('B',B)
  if B in DUV:L.append([z])
  for e in es:
   if e in ok:
    w=roles[B,e]=Var('R',B,e);L.extend(([-w,z],[-w,p[e]],[-z,-p[e],w]));ready[e].append(w)
   else:L.append([-z,h[e]])
   L.append([-z,-g[e]])
   aff[e].append(z)
   for t in (U,V):
    if t in B and t not in e:through[t,e].append(z)
  L.append([-z]+[roles[B,e]for e in ok]);up([roles[B,e]for e in ok],1)
  for a in C(B,3):tri.setdefault(a,[]).append(z)
 for e in E:
  up(ready[e],1);L.append([-p[e],*ready[e]]);L.append([-h[e],*aff[e]])
  for t,w in [(U,x),(V,y)]:
   if t in e or w in e:continue
   L.append([-h[e],*through[t,e]])
 for a,ws in tri.items():up(ws,1)
 eq(sel.values(),23)
 for t in N:
  ar=[v for B,v in sel.items()if t in B]
  if t>=10:eq(ar,12)
  else:low(ar,5)
  low([v for e,v in p.items()if t in e],1 if t>=10 else 2)
  if t in (x,y):
   eq([v for e,v in h.items()if t in e],4)
   for (B,e),z in roles.items():
    if t in B and t not in e:L.append([-z])
 return L,sel
