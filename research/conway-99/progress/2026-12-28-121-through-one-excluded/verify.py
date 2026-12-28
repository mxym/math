#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
# Every 016 has this signed C8-deck core, up to relabeling. Rows are one shore.
R=(53,77,83,106,154,166,169,212); n=16; ALL=(1<<16)-1
A=tuple(v<<8 for v in R)+tuple(sum(((v>>j)&1)<<i for i,v in enumerate(R)) for j in range(8))
def ids(m):
    while m:b=m&-m;yield b.bit_length()-1;m^=b
assert all(a.bit_count()==4 for a in A)
assert all(A[i]>>j&1==A[j]>>i&1 for i in range(16) for j in range(16))
nb=[0]*(ALL+1); ind=bytearray(ALL+1);ind[0]=1
for m in range(1,ALL+1):
    b=m&-m;i=b.bit_length()-1;r=m^b;nb[m]=nb[r]|A[i];ind[m]=int(ind[r] and not (A[i]&r))
def mass(m):return (m&255).bit_count()-(m>>8).bit_count()
from itertools import permutations
from functools import cache
import json,base64,zlib,sys



def order(source,mask):
    v=next(iter(ids(mask)));h=[v]
    while len(h)<8:
        nxt=[j for j in ids(mask) if j not in h and (A[j]&A[h[-1]]).bit_count()==1]
        if not nxt:break
        h.append(min(nxt))
    assert len(h)==8
    return h
def autos():
    src=order(None,255);srcm=255
    for dstm in (255,65280):
        dst=order(None,dstm)
        for i in range(8):
            for u in (1,-1):
                p={v:dst[(i+u*k)%8] for k,v in enumerate(src)}
                b={sum(1<<p[v]for v in ids(A[k])):k for k in ids(ALL^srcm)}
                if set(b)!=set(A[k] for k in ids(ALL^dstm)):continue
                p.update({b[A[k]]:k for k in ids(ALL^dstm)})
                assert all({p[j]for j in ids(A[k])}==set(ids(A[p[k]])) for k in range(16))
                yield tuple(p[k]for k in range(16))
pe=list(autos());print('autos',len(pe),flush=True)
@cache
def masks(z):
    return tuple(sum(1<<p[i]for i in ids(z))for p in pe)
def can(x,y,w):
    return min((min(x1,y1),max(x1,y1),w1)for x1,y1,w1 in zip(masks(x),masks(y),masks(w)))

from itertools import product
from collections import Counter
edges=[(p,q)for p in range(8)for q in ids(A[p])]
orbs={}
for p,q in edges:
 key=min(tuple(sorted((pm[p],pm[q])))for pm in pe)
 orbs[key]=orbs.get(key,0)+1
print('edges',orbs,flush=True)
pop=(1,1,1,6,6,6,6,3,3,66);zz=(0,0,0,1,-1,1,-1,2,-2,0)
row=[[0]*10 for _ in pop]
for i,d in enumerate(({1:1,2:1,3:6,4:6},{0:1,2:1,5:6,6:6},{0:1,1:1,9:12},{0:1,4:1,6:1,8:1,9:10},{0:1,3:1,5:1,7:1,9:10},{1:1,4:1,6:1,8:1,9:10},{1:1,3:1,5:1,7:1,9:10},{4:2,6:2,8:2,9:8},{3:2,5:2,7:2,9:8},{})):
 for j,n in d.items():row[i][j]=n
def can(p,q,cc):
 t=[]
 for f in pe:
  if {f[p],f[q]}!={p,q}:continue
  swap=f[p]==q
  mp=(1,0,2,6,5,4,3,8,7,9)if swap else tuple(range(10))
  t.append(tuple(mp[cc[f[i]]]for i in range(16)))
 return min(t)
def boards(p,q,jjs=(4,)):
 fs=[1]*8+[-1]*8
 up=list(i for i in ids(A[p])if i!=q);uq=list(i for i in ids(A[q])if i!=p);dk=[i for i in range(16)if i not in (p,q,*up,*uq)]
 dc=[]
 for ccc in product((7,8,9),repeat=8):
  if ccc.count(7)>3 or ccc.count(8)>3:continue
  h=sum(zz[t]*fs[i]for t,i in zip(ccc,dk))//2
  if min(jjs)>=2 and any(t==7 and fs[i]<0 or t==8 and fs[i]>0 for i,t in zip(dk,ccc)):continue
  dc.append((ccc,h))
 out=Counter()
 for bits in product(range(2),repeat=6):
  a=[9]*16;a[p]=0;a[q]=1
  for i,n in zip(up,bits[:3]):a[i]=3+n
  for i,n in zip(uq,bits[3:]):a[i]=5+n
  if any(zz[a[i]]==zz[a[j]]for i in up for j in uq if A[i]>>j&1):continue
  wing=sum(zz[a[i]]*fs[i]for i in up+uq)//2
  for ccc,h in dc:
   if h+wing not in jjs:continue
   for i,c in zip(dk,ccc):a[i]=c
   massc=Counter(a);known=[Counter(a[k]for k in ids(A[i]))for i in range(16)]
   if any(any(n>row[t][c]for c,n in known[i].items())for i,t in enumerate(a)if t!=9):continue
   out[can(p,q,a)]+=1
 return out

import itertools
sub=list(itertools.combinations(range(16),2))
nn=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count()for i,j in sub]
subm=[(1<<i)|(1<<j)for i,j in sub]
res=[m for m in range(65536)if mass(m)==0 and all((m&A[i]).bit_count()<=1 for i in ids(m)) and all(nn[t]>0 for t,sm in enumerate(subm)if m&sm==sm)]
assert len(res)==113
def model(b):
 n=len(row);bn={c:b.count(c)for c in range(n)};ih=[[0]*n for _ in b]
 for i,t in enumerate(b):
  for j in ids(A[i]):ih[i][b[j]]+=1
 dd=[];rr=[];cc=[];lm=[]
 for i,t in enumerate(b):
  if t!=9:
   for u in range(n):dd.append((i,[int(v==u)for v in range(n)]));rr.append(row[t][u]-ih[i][u])
  else:
   for v,tar in [(zz,0),((0,0,1,1,1,0,0,0,0,0),2),((0,0,1,0,0,1,1,0,0,0),2)]:
    dd.append((i,v));rr.append(tar-sum(a*c for a,c in zip(v,ih[i])))
 for m in res:
  h=[0]*n
  for i in ids(m):h[b[i]]+=1
  prs=[int(m&sm==sm)for sm in subm]
  for t in range(2,10):
   if bn[t]==pop[t]:continue
   if t!=9 and any(z>cap for z,cap in zip(h,row[t])):continue
   if t==9 and (h[0]or h[1]or h[2]+h[3]+h[4]>2 or h[2]+h[5]+h[6]>2):continue
   if any(h[j]!=row[t][j]for j in [0,1] if t!=9):continue
   if any(b[i]!=9 and ih[i][t]>=row[b[i]][t]for i in ids(m)):continue
   c=prs+[int(t==k)for k in range(10)]+[int(m>>i&1)*w[t]for i,w in dd];cc.append(c);lm.append((m,t))
 rhs=nn+[pop[k]-v for k,v in bn.items()]+rr
 if min(nn+[pop[k]-v for k,v in bn.items()])<0 or any(a<0 and min(w)>=0 for a,(_,w)in zip(rr,dd)):return None
 # Signed row for eigenvalues is not subject to zero-entry pruning.
 return rhs,cc,lm
def state(p,q,b):
 f=(1,)*8+(-1,)*8
 ds=lambda i,k:3 if i==k else -int(A[i]>>k&1)
 y=[(zz[b[i]]+ds(i,p)-ds(i,q))//2-f[i] for i in range(16)]
 dbl=[i for i,n in enumerate(y)if abs(n)==2]
 if not dbl:return 'unit026'
 for x in dbl:
  h=[ds(i,x)-(y[x]//2)*y[i] for i in range(16)]
  if any(c not in (-1,0,1)for c in h):return 'nonunit121'
  if any(h[i]==h[j]==-1 for i in range(16)for j in ids(A[i])):return 'negative_edge'
  if sum(h[i]==h[j]==1 for i in range(16)for j in ids(A[i]))>2:return 'positive_edges'
  if h.count(1)>5:return 'positive_count'
  if any(sum(h[j]==1 for j in ids(A[i]))>2 for i,v in enumerate(h)if v!=1):return 'positive_neighbors'
  if any(sum(h[j]==1 for j in ids(A[i]))>1 for i,v in enumerate(h)if v==1):return 'positive_degree'
 return 'open'

def transfer(p,q,b):
 rhs,cols,labs=model(b);f=(1,)*8+(-1,)*8
 ds=lambda i,k:3 if i==k else -int(A[i]>>k&1)
 y=[(zz[b[i]]+ds(i,p)-ds(i,q))//2-f[i]for i in range(16)]
 x,=[i for i,w in enumerate(y)if abs(w)==2];si=y[x]//2
 h=[ds(i,x)-si*y[i]for i in range(16)];data=[];rp=rhs+[5-h.count(1),16-h.count(-1)];neg=[i for i in range(16)if h[i]==-1]
 rp +=[2-sum(h[t]==1 for t in ids(A[i]))for i in neg]
 for (m,t),c in zip(labs,cols):
  v=-int(m>>x&1)-si*((zz[t]-int(m>>p&1)+int(m>>q&1))//2)
  if v not in(-1,0,1):continue
  pos=sum(h[i]==1 for i in ids(m));nn0=sum(h[i]==-1 for i in ids(m))
  if v==-1 and (nn0 or pos>2)or v==0 and(pos>2 or nn0>4)or v==1 and(pos>1 or nn0>7):continue
  data.append(c+[int(v==1),int(v==-1)]+[int(v==1 and m>>i&1)for i in neg])
 return rp,data

from pathlib import Path
import json
cert=json.loads((Path(__file__).parent/'prices.json').read_text());alltyp=Counter();hits=0;colsall=0
for p,q in orbs:
 out=Counter()
 for b,n in boards(p,q,(1,)).items():
  ty=state(p,q,b);out[ty]+=n
  if ty=='open':
   assert (p,q)in [(0,12),(0,13)]
   rr,cc=transfer(p,q,b);yy=dict(cert[str(q)])
   assert all(0<=i<len(rr)and type(v)is int for i,v in yy.items())and len(yy)==len(cert[str(q)])
   assert min(sum(col[i]*v for i,v in yy.items())for col in cc)>=0 and sum(rr[i]*v for i,v in yy.items())==-400
   colsall+=len(cc);hits+=1
 print('edge',p,q,'labels',dict(out));alltyp.update(out)
assert alltyp=={'unit026':33,'negative_edge':20,'open':4}and hits==2 and colsall==304
print('PASS 57 labelings; 33 forbidden-unit, 20 forbidden negative edges, 4 further labelings/2 orbits/304 columns/2 strict prices.')

