from itertools import permutations,combinations
from pathlib import Path
from collections import Counter
import json
p=Path.cwd()
R=[53,77,83,106,154,166,169,212];A=[t<<8 for t in R]+[sum(((r>>i)&1)<<j for j,r in enumerate(R))for i in range(8)]
bc=int.bit_count
sub=lambda X:[i for i in range(16) if X>>i&1]
L,Ri=([e for e in combinations(I,2) if bc(A[e[0]]&A[e[1]])==1]for I in (range(8),range(8,16)))
alloc=[2-(A[i]>>j&1) for i in range(8)for j in range(8,16)]
pm=[(1<<i)|(1<<j)for i in range(8)for j in range(8,16)]
dm=[[sum(1<<z for z in l+r)for r in Ri]for l in L]
ok=[[all(bc(m&A[i])<=1 for i in l+r)for r,m in zip(Ri,x)]for l,x in zip(L,dm)]
parts=[]
for pp in permutations(range(8)):
 if not all(ok[i][j]for i,j in enumerate(pp)):continue
 cc=alloc[:]
 for i,j in enumerate(pp):
  for x in L[i]:
   for y in Ri[j]:cc[8*x+y-8]-=1
 if min(cc)<0:continue
 parts.append([m for m,n in zip(pm,cc)for _ in range(n)]+[dm[i][j]for i,j in enumerate(pp)])
assert len(parts)==1820
def trans(s,P):return sum(1<<P[i] for i in range(8)if s>>i&1)
aut=[]
for cs in permutations(range(8)):
 rows=[trans(r,cs)for r in R]
 if sorted(rows)!=sorted(R):continue
 aut.append([R.index(t)for t in rows]+[8+c for c in cs])
phys=[(1<<i|1<<j,(255^(R[i]|R[j]))<<8)for i,j in combinations(range(8),2)if bc(R[i]&R[j])==2]
perm=lambda x,au:sum(1<<au[i] for i in sub(x))
targets=sorted({min((perm(i,au),perm(j,au))for au in aut)for i,j in phys})
print(len(aut),len(phys),len(targets),flush=True)
sets=[];gen={};complete=[]
for P,Q in targets:
 S=[int((P>>i)&1)-int((Q>>i)&1)for i in range(16)]
 f=lambda w:bc(w&Q)-bc(w&P)
 g=[3*S[i]+f(A[i])-(2 if i<8 else -2) for i in range(16)]
 assert set(g)<={-1,0,1}
 au=[v for v in aut if perm(P,v)==P and perm(Q,v)==Q]
 sig=set()
 for bag in parts:
  ext=(tuple(sorted(w for w in bag if f(w)==1)),tuple(sorted(w for w in bag if f(w)==-1)))
  assert all(abs(f(w))<=1 for w in bag) and all(len(e)==12 for e in ext)
  es,v=min((tuple(tuple(sorted(perm(x,v)for x in e))for e in ext),v)for v in au);sig.add(es)
  complete.append(((P,Q,tuple(g),es),tuple(sorted(perm(x,v)for x in bag))))
 for s in sorted(sig):sets.append((P,Q,g,s))
 print('pair',P,Q,len(au),len(sig),flush=True)
out=p/'charts.txt';out.write_text('\n'.join(' '.join(map(str,[P,Q,*g,*s[0],*s[1]]))for P,Q,g,s in sets)+'\n')
print(len(sets),flush=True)
if not (p/"survivors").is_file(): exit(0)
ix={(P,Q,tuple(g),s):i for i,(P,Q,g,s)in enumerate(sets)};live=set(map(int,(p/'survivors').read_text().split()))
rec={(ix[k],v)for k,v in complete if ix[k] in live}
(p/'full.json').write_text(json.dumps(sorted(rec)));print('full complete',len(rec))

# Charge whole fixed f once. An orientation P on positive shore labels each of the 20 associated 036.
fullrows=sorted(rec);ids={z:i for i,z in enumerate(fullrows)}
from functools import lru_cache
aut=list(map(tuple,aut))
perm=lru_cache(maxsize=None)(perm)
from math import comb
sp={i:(a,b)for i,a,b in [list(map(int,z.split()))for z in (p/'splits.txt').read_text().splitlines()]}
bad={i for i,k,w in json.loads((p/'localprice.json').read_text())}
allcases=[];resp=[]
for bag in parts:
 hits=[]
 got=[]
 for P,Q in phys:
  target=min((perm(P,v),perm(Q,v))for v in aut)
  P1,Q1=target;S=[int((P1>>i)&1)-int((Q1>>i)&1)for i in range(16)]
  f=lambda w:bc(w&Q1)-bc(w&P1)
  g=tuple(3*S[i]+f(A[i])-(2 if i<8 else -2) for i in range(16))
  vv=[]
  for v in aut:
   if perm(P,v)!=P1 or perm(Q,v)!=Q1:continue
   qb=sorted(perm(w,v)for w in bag);sig=tuple(tuple(w for w in qb if f(w)==a)for a in (1,-1))
   vv.append((sig,tuple(qb),v))
  sig=min(s for s,qb,v in vv);keyi=ix[P1,Q1,g,sig]
  if keyi in live:
   eq={ids[keyi,qb] for s,qb,v in vv if s==sig and (keyi,qb) in ids}
   assert eq;hits.append(sorted(eq))
   if eq&bad:continue
   au1=next(v for s,qb,v in vv if s==sig and (keyi,qb)in ids)
   cv=[0]*16;col={}
   for sign,ms in zip((1,-1),sp[keyi]):
    cc=[i for i,y in enumerate(g)if y==sign];edges=list(sig[int(sign<0)])
    for i,v_ in enumerate(cc):cv[v_]=sign*((ms>>i)&1)
    for i,v_ in enumerate(edges,len(cc)):
     val=sign*((ms>>i)&1);assert v_ not in col or col[v_]==val;col[v_]=val
   xc=tuple(cv[au1[i]]for i in range(16))+tuple(col.get(perm(w,au1),0)for w in bag)
   f2=lambda w:bc(w&Q)-bc(w&P)
   G=tuple(3*((P>>i&1)-(Q>>i&1))+f2(A[i])-(2 if i<8 else -2)for i in range(16))+tuple(f2(w)for w in bag)
   yc=tuple(a-b for a,b in zip(G,xc));assert sum(v*v for v in xc)==sum(v*v for v in yc)==18
   got.append(((P,Q),xc,yc))
 resp.append(hits);allcases.append(got)
(p/'per-f.json').write_text(json.dumps(resp,separators=(',',':')))
print(Counter(map(len,resp)),flush=True)

(p/'finalsingle.json').write_text(json.dumps(allcases,separators=(',',':')))
(p/'rawbags.json').write_text(json.dumps(parts,separators=(',',':')))
