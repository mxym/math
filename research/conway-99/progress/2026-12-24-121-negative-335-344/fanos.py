import itertools as it,collections,time,sys
from functools import lru_cache
C=collections.Counter()
def fullfano():
 # Exactly the 7x7 4-regular signed incidence matrices with pairwise row overlap 2.
 M=[sum(1<<i for i in a) for a in it.combinations(range(7),4)]
 tabs=[]
 def rec(a,t):
  if len(t)==7:
   assert all(sum(x>>i&1 for x in t)==4 for i in range(7))
   tabs.extend(it.permutations(t));return
  for i,x in enumerate(a):
   rec([y for y in a[i+1:] if (y&x).bit_count()==2],t+[x])
 rec(M,[]);assert len(tabs)==151200
 return tabs
TAB=fullfano();ALL=(1<<len(TAB))-1
def convert(xs):
 a=bytearray((len(TAB)+7)//8)
 for j,v in enumerate(xs):
  if v:a[j>>3]|=1<<(j%8)
 return int.from_bytes(a,'little')
B=[[convert(x[i]>>j&1 for x in TAB) for j in range(7)]for i in range(7)]
def invert(w):
 i=0
 while w:
  l=w&-w;yield l.bit_length()-1;w^=l
@lru_cache(None)
def grade(pos,row,mask,lo,hi):
 es=[(B[row][j] if pos else B[j][row]) for j in invert(mask)]
 r=(1<<len(TAB))-1
 if hi==1:
  bad=0
  for a,b in it.combinations(es,2):bad|=a&b
  r&=~bad
 if lo==1:
  t=0
  for a in es:t|=a
  r&=t
 return r
def merger(A,ds,al):
 # Angle a is between the other two rays, i.e. roots i=opposite edge.
 ps={i:(i+1)%3 for i in range(3)}; ns={i:(i+2)%3 for i in range(3)}
 ax=[[(i+1)%3,(i+2)%3]for i in range(3)]
 si=[a-3+d for a,d in zip(A,ds)]
 DD=[[[] for s in range(2)]for i in range(3)];typ=[];shared=[]
 for i in range(3):
  a,b=ax[i]
  for sign in range(2):
   for k in range(al[i]if sign==0 else si[i]-al[i]):
    t=len(typ);DD[a][sign].append(t);DD[b][1-sign].append(t);typ.append(0);shared.append((t,i,sign))
 for i in range(3):
  for s in range(2):
   if len(DD[i][s])>3:return
   while len(DD[i][s])<3:DD[i][s].append(len(typ));typ.append(1-2*s)
 WW=[]
 for d in ds:
  if d:WW.append(tuple(len(typ)+j for j in [0,1]));typ.extend([1,-1])
  else:WW.append(())
 assert typ.count(1)==typ.count(-1)==7
 idx={x:[j for j,t in enumerate(typ)if t==s].index(x)for x,s in enumerate(typ)if s}
 def edge(k,l):
  assert typ[k]*typ[l]<0
  return B[idx[k]][idx[l]]if typ[k]>0 else B[idx[l]][idx[k]]
 domains=ALL
 for ws in WW:
  if ws:domains &=edge(*ws)
 for v,ws in enumerate(WW):
  for j,t in enumerate(ws):
   for ray in ax[v]:
    downs=DD[ray][1-j];named=[n for n in downs if typ[n]]
    domains &=grade(j==0,idx[t],sum(1<<idx[n]for n in named),int(len(named)==3),1)
 if not domains:return
 opts=[]
 for ray,(p,n)in enumerate(DD):
  opt=[]
  for nm in it.permutations(n):
   e=set();group=domains
   for a,b in it.product(p,n):
    z=nm[p.index(a)]!=b
    if z:e.add((min(a,b),max(a,b)))
    if typ[a] and typ[b]:group &=edge(a,b) if z else ~edge(a,b)
   if group:opt.append((e,group))
  opts.append(opt)
 if not all(opts):return
 for v in it.product(*opts):
  f=domains
  for e,s in v:f &=s
  if not f:continue
  L=set().union(*(e for e,s in v))
  good=True
  for i,t in enumerate(typ):
   if t:continue
   for sign in (-1,1):
    F=[v for v in range(len(typ))if typ[v]==sign and (min(i,v),max(i,v)) in L]
    if len(F)>1:good=False;break
   if not good:break
  if not good:continue
  # jointly prescribed edge/nonedge for dark pairs shared by two cycles
  if any((min(a,b),max(a,b))in L and(min(a,b),max(a,b))not in e for (p,n),(e,_)in zip(DD,v) for a,b in it.combinations(p+n,2)):continue
  yield (DD,WW,typ,L,f,idx,ax)
import json
for A in [(3,3,5),(3,4,4)]:
 for ds in it.product((0,1),repeat=3):
  if sum(ds)<2:continue
  for al in it.product(*(range(a-3+d+1)for a,d in zip(A,ds))):
   if any((x not in (0,1,3)or a-3+d-x not in(0,1,3)) if d==0 else max(x,a-3+d-x)>2 for x,a,d in zip(al,A,ds)):continue
   for dd,ww,typ,L,f,idx,ax in merger(A,ds,al):
    k=f.to_bytes((len(TAB)+7)//8,'little')
    sub=[TAB[8*i+j]for i,x in enumerate(k)if x for j in range(8)if x&(1<<j)]
    print(json.dumps([A,ds,al,dd,ww,typ,list(L),idx,ax,sub],separators=(',',':')))
