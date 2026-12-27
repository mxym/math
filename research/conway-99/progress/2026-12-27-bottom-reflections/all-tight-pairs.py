#!/usr/bin/env python3
"""All tight-to-tight roots on 37 sites; input prior complete 661-row ledger as argv[1]."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,combinations
import sys,json,runpy
def pop(s):
 while s:
  t=s&-s;s-=t;yield t.bit_length()-1

def isos(U,V):
 g,c,s=U;f,b,t=V
 cls=sorted(set(c))
 sig=lambda row,colors:(tuple(sum(1 for j,v in enumerate(colors)if v==k and(row>>j&1))for k in cls))
 b=[v[::-1]for v in b];cc=[(k,sig(row,c))for k,row in zip(c,g)];bc=[(k,sig(row,b))for k,row in zip(b,f)]
 if Counter(cc)!=Counter(bc):return
 pos=[tuple(k for k,d in enumerate(bc)if d==e)for e in cc]
 o=sorted(range(len(c)),key=lambda i:len(pos[i]));tup=[]
 def rec(k,m):
  if k==len(o):
   yield tuple((s[a],t[u]) for a,u in zip(o,tup));return
  i=o[k]
  for j in pos[i]:
   if m>>j&1 or any((g[i]>>a&1)!=(f[j]>>u&1)for a,u in zip(o,tup)):continue
   tup.append(j);yield from rec(k+1,m|1<<j);tup.pop()
 yield from rec(0,0)


arr=json.loads([s for s in sys.stdin if s.startswith('[[')][-1]);assert len(arr)==371 and all(len(v)==25 for v in arr)
AB=dict(enumerate(arr))
def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]];ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix
import hashlib
raw=next(s.strip()for s in reversed(Path(sys.argv[1]).read_text().splitlines())if s.startswith('[['));assert hashlib.sha256(raw.encode()).hexdigest()=='48672a7e569b82c8d0e4ed5975a198241a32927edea69d90cfd6481adc7a25e0'
ledger=json.loads(raw);dead={r[0]for r in ledger if not r[-1]}
todo={tuple(r[:3])for r in ledger if r[0]not in dead and any(h==0 and c==2 for h,c,n in r[-1])}
tb={}
for ix,A in AB.items():
 for x,y in combinations(range(7),2):
  if not(A[x]>>y&1):continue
  e=1<<x|1<<y; col=[1 if i<7 else -1 for i in range(25)]
  r=[3*(e>>i&1)-(A[i]&e).bit_count()-col[i] for i in range(25)]
  assert set(r)<={-1,0,1}
  ps=[u for u,v in enumerate(r)if v==1]; assert len(ps)==7
  if (ix,x,y) not in todo:continue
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


from time import monotonic
valid=sorted(tb);assert len(valid)==141
tot=Counter(); kept=[]
for ri in range(len(valid)):
 i=valid[ri];s=tb[i]
 for j in valid[ri:]:
  if Counter(s[1])!=Counter(tuple(t[::-1])for t in tb[j][1]):continue
  for iso in isos(s,tb[j]):
   tot['overlap']+=1
   F,ix=merge(i,j,iso)
   if any((F[x]&F[y]).bit_count()+(F[x]>>y&1)>2 for x,y in combinations(range(len(F)),2)):continue
   tot['partial']+=1
   if next(variants(i,j,iso,1),None) is not None:tot['matching']+=1;kept.append([i,j]);break

raw=json.dumps(kept,separators=(',',':'))
assert hashlib.sha256(raw.encode()).hexdigest()=='213bccede89d4a7b2be5980a221711f6e873dea861d6ec19a998476fba4c634a'
assert len(kept)==675 and len({tuple(t)for e in kept for t in e})==133
print('PASS: 141 endpoint roots, 675 unordered compatible rooted pairs; 133 incident roots')
if len(sys.argv)>2 and sys.argv[2]=='--json':print(raw)
