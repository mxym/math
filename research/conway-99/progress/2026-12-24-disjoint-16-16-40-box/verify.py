
import json,sys,subprocess,time
from pathlib import Path
from collections import Counter
from itertools import combinations
M=[53,77,83,106,154,166,169,212]; NN=[sum(((v>>i)&1)<<(8+j) for j,v in enumerate(M))for i in range(8)]+M
doc=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('generate.cjs'))],text=True))
cfg=doc['cfg'];boards=doc['boards'];P=255;N=65280;pc=int.bit_count
def board(row):
 u,v,c=row;_,_,_,L,K,T,H=cfg[u];_,_,_,l,k,t,h=cfg[v]
 X=[NN[j]|c[j]<<16|(1<<32 if H>>j&1 else 0)|(1<<33 if T>>j&1 else 0) for j in range(16)]
 X+= [(NN[j]<<16)|sum(1<<i for i,z in enumerate(c)if z>>j&1)|(1<<32 if t>>j&1 else 0)|(1<<33 if h>>j&1 else 0)for j in range(16)]
 X+=[H|(t<<16)|(1<<33),T|(h<<16)|(1<<32)]
 U=((65535^L)|(l<<16));V=(L|((65535^l)<<16));F=[(255,65280),(255<<16,65280<<16)]
 for qp,qn in [(P,N),(N,P)]:
  for rp,rn in [(P<<16,N<<16),(N<<16,P<<16)]:
   F.append(((qp|rp)&U|1<<32,(qn|rn)&V|1<<33))
 assert all(pc(f)==pc(g)==(8 if j<2 else 9)for j,(f,g)in enumerate(F))
 assert all(pc(x&f)-pc(x&g)==-4*((f>>i&1)-(g>>i&1)) for f,g in F for i,x in enumerate(X))
 return X,F
def pre(X,F):
 for i,j in combinations(range(34),2):
  if pc(X[i]&X[j])+(X[i]>>j&1)>2:return 'codegree'
 H=[]
 for j,(p,n)in enumerate(F):
  th=2+(j>=2)
  ids=[i for i,x in enumerate(X)if not((p|n)>>i&1)and pc(p&x)==th]
  if any(pc(x&p)>th for i,x in enumerate(X)if not((p|n)>>i&1)):return 'height'
  if len(ids)>(8 if j<2 else 1):return 'number'
  for i in ids:
   if j<2:
    if any(X[i]>>v&1 for v in ids):return 'HH'
   else:
    sm=X[i]&(p|n)
    if any(pc(X[k]&sm)!=1 for k in range(34)if sm>>k&1):return 'matching'
    if any(pc(X[k]&p)>=2 for k in range(34)if X[i]>>k&1 and not((p|n)>>k&1)):return 'contact'
  H.append(ids)
 return H

stab={int(k):v for k,v in doc['stab'].items()}
def tr(m,p):return sum(1<<p[k] for k in range(16)if m>>k&1)
def canon(rr):
 u,v,c=rr;z=[];ct=[sum(((x>>j)&1)<<i for i,x in enumerate(c))for j in range(16)]
 for a,b,ms in [(u,v,c),(v,u,ct)]:
  for p in stab[a]:
   for q in stab[b]:
    t=[0]*16
    for i,m in enumerate(ms):t[p[i]]=tr(m,q)
    z.append((a,b,*t))
 return min(z)
def types():
 seen=set();oo=[]
 for j,b in enumerate(boards):
  k=canon(b)
  if k not in seen:seen.add(k);oo.append(j)
 return oo
def instance(X,F):
 n=len(X);V=range(n);ps=list(combinations(V,2));HS=pre(X,F)
 if type(HS)==str:return dict(instant=HS)
 hh=[sum(1<<i for i in t)for t in HS];d=[99-n,*[14-pc(x)for x in X],*[2-(X[i]>>j&1)-pc(X[i]&X[j])for i,j in ps],8-len(HS[0]),8-len(HS[1])];L=len(d);d+=[1-len(t)for t in HS[2:]];ix={p:1+n+j for j,p in enumerate(ps)}
 bad=[0]*n
 for i,j in ps:
  if not d[ix[i,j]]:bad[i]|=1<<j;bad[j]|=1<<i
 S=set([0]+[1<<i for i in range(8)]+[(1<<i)|(1<<j)for i,j in combinations(range(8),2)])
 def ok(y,pts):
  return all(not(y&bad[i])for i in pts)and all(pc(y&x)+(y>>i&1)<=2 for i,x in enumerate(X))
 def raw(off):
  a=[]
  for p in S:
   for m in S:
    if pc(p)!=pc(m):continue
    y=(p|(m<<8))<<off;pts=[k for k in range(off,off+16)if y>>k&1]
    if ok(y,pts):a.append((y,pts))
  return a
 A=raw(0);B=raw(16);ms=[];cs=[]
 for a,uu in A:
  for b,vv in B:
   y=a|b;t=uu+vv
   if not ok(y,t):continue
   for o in [0,1,2,3]:
    y2=y|(o<<32);t2=t+[32+j for j in range(2)if o>>j&1]
    if o and not ok(y2,t2):continue
    h=[pc(y2&p)for p,g in F]
    if any(pc(y2&g)!=k or k>(2 if j<2 else 3)for j,((p,g),k)in enumerate(zip(F,h))):continue
    if any(k>=2 and y2&u for k,u in zip(h,hh)):continue
    clean=True
    for j,(p,g) in enumerate(F[2:],2):
     if h[j]!=3:continue
     if hh[j]or any(pc(X[s]&y2&(p|g))!=1 if ((p|g)>>s&1)else pc(X[s]&p)>=2 for s in t2):clean=False;break
    if not clean:continue
    rr=[0]+[1+i for i in t2]+[ix[i,j]for i,j in combinations(t2,2)]
    for j,k in enumerate(h):
     if j<2 and k==2:rr.append(L-2+j)
     if j>=2 and k==3:rr.append(L+j-2)
    cs.append(rr);ms.append(y2)
 return dict(d=d,l=L,cols=cs,masks=ms)
def prop(cols,rhs,L):
 n=len(cols); by=[[]for _ in rhs]
 for j,rows in enumerate(cols):
  for i in rows:by[i].append(j)
 lo=[0]*n;hi=[min(rhs[i]for i in rows)for rows in cols]
 for _ in range(60):
  ch=False
  for i,js in enumerate(by):
   mn=sum(lo[j]for j in js);mx=sum(hi[j]for j in js)
   if mn>rhs[i]or(i<L and mx<rhs[i]):return None
   for j in js:
    a=max(lo[j],rhs[i]-mx+hi[j])if i<L else lo[j];b=min(hi[j],rhs[i]-mn+lo[j])
    if a>b:return None
    if a>lo[j]or b<hi[j]:lo[j]=a;hi[j]=b;ch=True
  if not ch:break
 return [cols[j]for j in range(n) if hi[j]>lo[j]],[rhs[i]-sum(lo[j]for j in js)for i,js in enumerate(by)],[hi[j]-lo[j]for j in range(n)if hi[j]>lo[j]]

ids=types()
assert len(ids)==250
h=Counter()
for i in (range(len(boards))if '--all' in sys.argv else ids):
 z=instance(*board(boards[i]))
 assert 'instant'not in z
 occupied=set().union(*map(set,z['cols']))
 if any(j not in occupied and d>0 for j,d in enumerate(z['d'][:z['l']])):
  h['no witness']+=1;continue
 assert prop(z['cols'],z['d'],z['l']) is None,(i,'unexcluded')
 h['integral propagation']+=1
if '--all'not in sys.argv:assert h=={'no witness':238,'integral propagation':12}
print('PASS all support-disjoint true (16,16,40) boxes excluded',dict(h))

