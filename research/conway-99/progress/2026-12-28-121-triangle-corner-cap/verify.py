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

import itertools
from functools import cache
from collections import Counter
def bits(ar):return sum(1<<i for i in ar)
def tr(p,q):
 N=17;r=16;base=A;olds=list(itertools.combinations(range(16),2));req=lambda i,k:2-((base[i]>>k)&1)-(base[i]&base[k]).bit_count()
 m0=[x for x in range(1<<16) if x>>p&1 and x>>q&1 and mass(x)==0 and all((x&base[i]).bit_count()<=1 for i in ids(x)) and all(req(i,k)>0 for i,k in olds if x>>i&x>>k&1)]
 for h in m0:
  graph=[base[i]|(((h>>i)&1)<<16)for i in range(16)]+[h]
  yield h,graph
def model0(p,q,Graph):
 r=16
 sub=list(itertools.combinations(range(17),2));sm=[(1<<a)|(1<<b)for a,b in sub]
 nn=[2-((Graph[a]>>b)&1)-(Graph[a]&Graph[b]).bit_count()for a,b in sub];assert min(nn)>=0
 ok0=[]
 for uv in range(1<<16):
  if mass(uv)!=0:continue
  if any((uv&A[i]).bit_count()>1 for i in ids(uv)):continue
  for a in [uv,uv|(1<<16)]:
   if any((Graph[i]&a).bit_count()>1 for i in ids(a)):continue
   if any(v==0 and (a&y)==y for v,y in zip(nn,sm)):continue
   tt=[t for t in range(3,10)if all((a>>u&1)==row[t][r0]for u,r0 in [(p,0),(r,1),(q,2)])] if a>>p&1 or a>>r&1 else ([9]if a>>q&1 else [7,8,9])
   if tt:ok0.append((a,tt,[int((a&y)==y)for y in sm]))
 return nn,ok0
def source(p,q,h,graph,J):
 r=16;vp=[1]*8+[-1]*8+[0]
 var=[]
 for i in range(17):
  if i==p:tmp=[0]
  elif i==r:tmp=[1]
  elif i==q:tmp=[2]
  elif graph[p]>>i&1:tmp=[3,4]
  elif graph[r]>>i&1:tmp=[5,6]
  elif graph[q]>>i&1:tmp=[9]
  else:tmp=[7,8,9]
  var.append(tmp)
 last=[None]*18;last[17]={0}
 for i in range(16,-1,-1):last[i]={v+zz[t]*vp[i]for v in last[i+1]for t in var[i]}
 def go(i,bb,he):
  if J-he not in last[i]:return
  if i==17:
   yield tuple(bb);return
  for t in var[i]:
   if bb.count(t)>=pop[t]:continue
   k=[j for j in ids(graph[i])if j<i];hh=Counter(bb[j]for j in k)
   if t!=9 and any(v>row[t][k]for k,v in hh.items()):continue
   if any(bb[j]!=9 and sum(bb[l]==t for l in ids(graph[j]) if l<i)+1>row[bb[j]][t]for j in k):continue
   yield from go(i+1,bb+[t],he+zz[t]*vp[i])
 yield from go(0,[],0)
def make(graph,b,nn,ok0):
 n=10;old=range(17)
 adj=[list(ids(g))for g in graph];ih=[[sum(b[u]==t for u in ns)for t in range(10)]for ns in adj]
 bn=Counter(b);rr=[];dd=[]
 for i,t in enumerate(b):
  if t!=9:
   for u in range(10):
    w=[int(v==u)for v in range(10)];dd.append((i,w));rr.append(row[t][u]-ih[i][u])
  else:
   for w,target in[(zz,0),([0,0,1,1,1,0,0,0,0,0],2),([0,0,1,0,0,1,1,0,0,0],2)]:
    dd.append((i,w));rr.append(target-sum(a*x for a,x in zip(w,ih[i])))
 rhs=nn+[pop[t]-bn[t]for t in range(n)]+rr;cols=[];labs=[]
 for m,tt,prs in ok0:
  hh=Counter(b[i]for i in ids(m))
  for t in tt:
   if pop[t]==bn[t]:continue
   if t!=9 and any(c>row[t][k] for k,c in hh.items()):continue
   if t==9 and(hh[0]or hh[1]or hh[2]+hh[3]+hh[4]>2 or hh[2]+hh[5]+hh[6]>2):continue
   if any(b[i]!=9 and ih[i][t]>=row[b[i]][t]for i in ids(m)):continue
   cols.append(prs+[int(t==k)for k in range(n)]+[(m>>i&1)*w[t]for i,w in dd]);labs.append((m,t))
 return rhs,cols,labs


def held(G,b,J):
 f=[1]*8+[-1]*8+[0]
 def site(i,k):return 3 if i==k else -int(G[i]>>k&1)
 p=b.index(0);r=b.index(1)
 y=[(zz[b[i]]+site(i,p)+site(i,r))//2-f[i] for i in range(17)]
 if J!=9:return 'open',y
 if min(y)<-1 or max(y)>1:return 'unit',y
 neg=[i for i,v in enumerate(y)if v==-1];pos=[i for i,v in enumerate(y)if v==1]
 if len(pos)>5 or len(neg)>16:return 'pop',y
 if any((G[i]>>j)&1 for i,j in combinations(neg,2)):return 'negedge',y
 if sum((G[i]>>j)&1 for i,j in combinations(pos,2))>1:return 'posedge',y
 if any(sum(y[j]==1 for j in ids(G[i]))> (1 if y[i]==1 else 2)for i in range(17)):return 'pquota',y
 if any(sum(y[j]==-1 for j in ids(G[i]))> (7 if y[i]==1 else 4 if y[i]==0 else 0)for i in range(17)):return 'nquota',y
 return 'open',y
def transf(G,b,y,raw):
 rhs,cols,labs=raw;p=b.index(0);r=b.index(1);ex=[];rr=list(rhs);nx=17
 ty=[(zz[t]-((m>>p)&1)-((m>>r)&1))//2 for m,t in labs]
 es=[(i,j)for i,j in combinations(range(nx),2)if y[i]==y[j]==1 and (G[i]>>j&1)]
 vis=[]
 for j,(m,t)in enumerate(labs):
  v=ty[j];dg={s:sum(y[i]==s for i in ids(m))for s in [-1,1]}
  if v not in(-1,0,1):continue
  if v==-1 and(dg[-1]or dg[1]>2) or v==0 and(dg[-1]>4 or dg[1]>2) or v==1 and(dg[-1]>7 or dg[1]>(not es)):continue
  if any((m>>i)&(m>>k)&1 and v!=-1 for i,k in es):continue
  vis.append(j)
 def app(vals,quota):ex.append(vals);rr.append(quota)
 for s,tot in [(-1,16),(1,5)]:app([int(v==s)for v in ty],tot-y.count(s))
 for i,v in enumerate(y):
  ng=[y[k] for k in ids(G[i])]
  if v==-1:app([int(v1==1 and m>>i&1)for v1,(m,t)in zip(ty,labs)],2-ng.count(1))
  if v==1 and es:app([int(v1==1 and m>>i&1)for v1,(m,t)in zip(ty,labs)],int(any(i in e for e in es))-ng.count(1))
 return rr,[cols[j]+[a[j]for a in ex]for j in vis]

def gv(i,pr,pt):
 if i==pr:return 0
 if i==pt:return 1
 return -1
def role(v,i,p,r,ng):
 if i==p:return 0 if v==1 else -1
 if i==r:return 1 if v==1 else -1
 a=(ng>>p)&1;b=(ng>>r)&1
 if a and b:return 2 if v==-1 else -1
 if a or b:return (3 if a else 5)+int(v==-1) if v in(0,-1)else -1
 return {0:9,1:7,-1:8}.get(v,-1)
def star(G,bb,yy,e,Xm):
 # append X of original role7, with entries 1 in u and in y
 X=len(G);G=[g|(((Xm>>i)&1)<<X)for i,g in enumerate(G)]+[Xm]
 b=bb+(7,);y=yy+[1];r0=b.index(0);r1=b.index(1)
 w=[role(v,i,e,X,g)for i,(v,g)in enumerate(zip(y,G))]
 if min(w)<0:return None
 n=18;r=16;aa=range(n);sub=list(combinations(aa,2));sm=[(1<<i)|(1<<k)for i,k in sub]
 nn=[2-((G[i]>>k)&1)-(G[i]&G[k]).bit_count() for i,k in sub]
 if min(nn)<0:return None
 dd=[];rr=[];states=list(zip(b,w));tally=[Counter(b),Counter(w)]
 for axis,levels in enumerate((b,w)):
  if any(tally[axis][t]>pop[t]for t in range(10)):return None
  for t in range(10):dd.append(('pop',axis,t));rr.append(pop[t]-tally[axis][t])
  for i,t in enumerate(levels):
   vv=[levels[k]for k in ids(G[i])]
   sels=[(tuple(1 if k==c else 0 for k in range(10)),v)for c,v in enumerate(row[t])] if t!=9 else [(zz,0),((0,0,1,1,1,0,0,0,0,0),2),((0,0,1,0,0,1,1,0,0,0),2)]
   for sw,v in sels:
    d=v-sum(sw[k]for k in vv)
    if d<0 and min(sw)>=0:return None
    dd.append(('deg',axis,i,sw));rr.append(d)
 res=[]
 for uv in range(1<<16):
  if mass(uv)!=0 or any((uv&A[i]).bit_count()>1 for i in ids(uv)):continue
  for m in [uv|tail<<16 for tail in range(4)]:
   if any(v==0 and (m&y)==y for v,y in zip(nn,sm)):continue
   if any((m&G[i]).bit_count()>1 for i in ids(m)):continue
   h=[[sum(z[k]==v for k in ids(m))for v in range(10)]for z in (b,w)]
   # Outside f both unit fields equal!
   for val in [-1,0,1]:
    tba=(role(val,-1,r0,r1,m),role(val,-1,e,X,m))
    if min(tba)<0:continue
    valid=True
    for a,t in enumerate(tba):
     if t!=9 and any(h[a][v]>row[t][v]for v in range(10)):valid=False
     if t==9 and(h[a][2]+h[a][3]+h[a][4]>2 or h[a][2]+h[a][5]+h[a][6]>2):valid=False
    if not valid:continue
    vs=[int(tba[d[1]]==d[2]) if d[0]=='pop'else ((m>>d[2])&1)*d[3][tba[d[1]]]for d in dd]
    if any(x>v and (d[0]=='pop'or min(d[-1])>=0)for x,v,d in zip(vs,rr,dd)):continue
    res.append([int(m&z==z)for z in sm]+vs)
 return nn+rr,res

from pathlib import Path
from collections import Counter
import json,gzip,sys
home=Path(__file__).parent
import math
BUILD=False
if BUILD:
 import numpy as np
 from scipy import sparse
 from scipy.optimize import linprog
def key(p,q,h,b):return str(q)+','+str(h)+','+''.join(str(t)for t in b)
def check(ky,rhs,cols,bank):
 if not cols:return False
 if BUILD:
  M=sparse.csr_matrix(np.array(cols));rhs0=np.array(rhs)
  aa=sparse.vstack((-M,sparse.csr_matrix(rhs0.reshape(1,-1))),format='csr')
  opt=linprog(np.zeros(M.shape[1]),A_ub=aa,b_ub=np.r_[-np.ones(M.shape[0]),-1.],bounds=(None,None),method='highs')
  if not opt.success:
   assert opt.status==2
   return True
  for scale in (100,10000,1000000,100000000):
   y=np.rint(scale*opt.x).astype(np.int64)
   if (M@y).min()>=0 and rhs0@y<0:break
  else:raise ValueError(ky)
  g=math.gcd(*list(map(int,y)));y=y//max(1,g);pay=[[k,int(v)]for k,v in enumerate(y)if v];bank[ky]=pay
 if ky not in bank:return True
 pay=bank[ky];seen.add(ky)
 assert len(dict(pay))==len(pay) and all(type(i)==type(v)==int and 0<=i<len(rhs)and v for i,v in pay)
 assert sum(rhs[i]*v for i,v in pay)<0 and all(sum(c[i]*v for i,v in pay)>=0 for c in cols)
 return False
def run():
 global seen
 seen=set();dst=home/'prices.json.gz';
 if BUILD:bank={}
 else:
  import hashlib,base64
  src=dst.read_bytes() if dst.exists()else base64.b64decode((home/'prices.b64').read_bytes())
  assert hashlib.sha256(src).hexdigest()=='307b0bbec17ff2705cef8acede53f50f69754fba08769762db485cb8cbffd5b1'
  bank=json.loads(gzip.decompress(src))
 stat=Counter()
 oriented=sorted({min((v[p],v[q]) for v in pe if v[p]<8) for p,q in edges})
 assert oriented==sorted(orbs)
 for p,q in oriented:
  for h,G in tr(p,q):
   nn,oo=model0(p,q,G)
   for b in source(p,q,h,G,9):
    ky=key(p,q,h,b);st,y=held(G,b,9);stat['boards']+=1
    if st!='open':stat['pre/'+st]+=1;continue
    raw=make(G,b,nn,oo);rr,cs=transf(G,b,y,raw)
    if not check(ky,rr,cs,bank):stat['first']+=1;stat['firstcols']+=len(cs);continue
    stat['next']+=1;xx=0
    # All old positive pairs are nonedges. No two exterior positives are adjacent:
    # these are positive darks in the same original field. Thus W's positive
    # edge has one newly named u-positive dark (X) and one old W-positive (e).
    op=[i for i in range(17)if y[i]==1]
    assert not any(G[a]>>c&1 for a,c in combinations(op,2))
    for Xm,t in raw[2]:
     if t!=7:continue
     for e in op:
      if not(Xm>>e&1):continue
      xx+=1;stat['extensions']+=1
      rt=star(G,b,y,e,Xm)
      if rt is None:stat['direct2']+=1;continue
      rr,cs=rt;k2=ky+'/'+str(e)+','+str(Xm)
      assert not check(k2,rr,cs,bank),k2
      stat['final']+=1;stat['finalcols']+=len(cs)
    assert xx>0
  print('done rooted edge',p,q,dict(stat),flush=True)
 if BUILD:dst.write_bytes(gzip.compress(json.dumps(bank,separators=(',',':'),sort_keys=True).encode(),mtime=0))
 assert stat=={'boards':406,'pre/pquota':68,'pre/unit':32,'first':301,'firstcols':58148,'next':5,'extensions':63,'direct2':25,'final':38,'finalcols':6398}
 assert len(seen)==339 and seen==set(bank)
 print('PASS',dict(stat),'certificates',len(bank))
if __name__=='__main__':run()

