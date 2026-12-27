#!/usr/bin/env python3
"""Compare each bottom reflection to all tight 125 boards, including full pivot-neighbour matching. No solver."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,combinations
import sys,json,runpy
base=runpy.run_path(str(Path(__file__).resolve().parent/'verify.py'));old=base['AB'];pop=base['pop'];isos=base['isos']
arr=json.loads([s for s in sys.stdin if s.startswith('[[')][-1]);assert len(arr)==371 and all(len(v)==25 for v in arr)
AB=dict(enumerate(arr));assert all(AB[i]==A for i,A in old.items())
def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]];ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix
tb={}
for ix,A in AB.items():
 for x,y in combinations(range(7),2):
  if not(A[x]>>y&1):continue
  e=1<<x|1<<y; col=[1 if i<7 else -1 for i in range(25)]
  r=[3*(e>>i&1)-(A[i]&e).bit_count()-col[i] for i in range(25)]
  assert set(r)<={-1,0,1}
  ps=[u for u,v in enumerate(r)if v==1]; assert len(ps)==7
  if sum(A[u]>>v&1 for u,v in combinations(ps,2))!=2:continue
  S=[u for u,v in enumerate(r)if v];assert len(S)==13
  G=[sum((A[u]>>v&1)<<q for q,v in enumerate(S))for u in S]
  tb[ix,x,y]=(G,[(col[u],r[u])for u in S],S)
def sew(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={j:i for i,j in iso};priv=[k for k in range(25)if k not in ix];ix.update({k:25+i for i,k in enumerate(priv)})
 t=[k for k in range(25)if k not in dict(iso)]
 F=list(A)+[0]*12
 for i in range(25):
  for j in pop(B[i]):F[ix[i]]|=1<<ix[j]
 S=tuple(I[1:]);assert all((F[u]).bit_count()==14 for u in S)
 def debit(x,v):
  return 2-((F[v]>>x)&1)-(F[x]&F[v]).bit_count()
 l=list(t);r=list(range(25,37))
 l0=[[x for x in l if (F[u]>>x)&1]for u in S];r0=[[x for x in r if(F[u]>>x)&1]for u in S]
 need={(lkey,rkey): ([debit(x,S[rkey])for x in l0[lkey]],[debit(y,S[lkey])for y in r0[rkey]])for lkey,rkey in product(range(2),repeat=2)}
 return F,ix,l0,r0,need

def variants(I,J,iso,limit=-1):
 F,ix,ls,rs,need=sew(I,J,iso); stats=Counter()
 def room(x,y):
  if (F[x]&F[y]).bit_count()>1:return False
  if any((F[v]&F[y]).bit_count()+(F[v]>>y&1)>=2 for v in pop(F[x])):return False
  if any((F[v]&F[x]).bit_count()+(F[v]>>x&1)>=2 for v in pop(F[y])):return False
  return True
 def push(x,y):
  F[x]^=1<<y;F[y]^=1<<x
 bins=[]
 for a,b in sorted(need):
  ln,rn=need[a,b]
  if min(ln+rn)<0:return
  assert max(ln+rn)<=1
  if sum(ln)!=sum(rn):return
  l=[i for i,k in zip(ls[a],ln)if k];r=set(i for i,k in zip(rs[b],rn)if k);bins.extend((i,r,a,b)for i in l)
 used=set()
 # A partially filled pair can never lose a common neighbour.
 def rec(todo):
  if not todo:
   stats['complete']+=1;yield tuple(F);return
  dom=[]
  for i,r,a,b in todo:
   d=[j for j in r if(j,a,b)not in used and room(i,j)]
   if not d:return
   dom.append(d)
  t=min(range(len(todo)),key=lambda k:len(dom[k]));i,_,a,b=todo[t];to=todo[:t]+todo[t+1:]
  for j in dom[t]:
   push(i,j);used.add((j,a,b));yield from rec(to);used.remove((j,a,b));push(i,j)
   if limit>=0 and stats['complete']>=limit:return
 if all((F[i]&F[j]).bit_count()+(F[i]>>j&1)<=2 for i,j in combinations(range(37),2)):yield from rec(bins)

tot=Counter();possible=Counter()
for i,s in tb.items():
 if i[0]not in old:continue
 for j,t in tb.items():
  for iso in isos(s,t):
   tot['overlap']+=1;F,ix=merge(i,j,iso)
   if any((F[x]&F[y]).bit_count()+(F[x]>>y&1)>2 for x,y in combinations(range(len(F)),2)):continue
   tot['partial']+=1
   if next(variants(i,j,iso,1),None) is not None:tot['match']+=1;possible[i[0],j[0]]+=1
assert len(tb)==175 and tot=={'overlap':480,'partial':88,'match':12}
assert possible=={(160,b):2 for b in [123,130,135,147,154,155]}
print('PASS:',len(AB),'tight boards,',len(tb),'root types,',tot,'surviving tight targets',sorted(possible))
