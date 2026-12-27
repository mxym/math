"""Exact simultaneous two-source test. NumPy is used only for integer counting."""
from common import *
from frames import action, frames as make_frames
from collections import defaultdict
from functools import lru_cache
from time import time
import time as _clock
from pathlib import Path
import numpy as np, json, zlib, base64, sys
frames=list(make_frames());nsF={'action':action}
def cbits(v):
 return {k:bm(j for j,b in enumerate(v)if k==b)for k in set(v)if k}
def tab():
 S=[]
 for tid,(_,A,t)in enumerate(Cases):
  for arr in plusp(A,t,saves=True)[2]:S.append(skeleton(A,t,arr))
 gg=list(moves());by=defaultdict(list)
 for mi,f in enumerate(gg):
  for si,s in enumerate(S):
   for P,N,X,w,_,_ in scale(s,f,False):by[w].append((P,N,X,si,mi))
 return S,gg,by
def trmask(mask,map0):return bm(map0[i]for i in inds(mask))
def dotac(a,c):return sum(k*(a&m).bit_count()for k,m in c.items())
def tr(q,F2,eps):
 P,N,X,w,K,E=q;D,tA,tW=F2;da=[i for i in range(6)if D>>i&1];sa=[i for i in range(6)if i not in da]
 if eps:tA ^=bm(2*i+k for i in da for k in range(2));tW ^=bm(2*i+k for i in sa for k in range(2))
 f=[2*i+k for i in sa for k in range(2)]
 for i in da:
  x=2*i if tA>>(2*i)&1 else 2*i+1;f+= [x,x^1]
 f+=[12,13];mp=[0]+[1+i for i in f]+[labels[tuple(sorted((f[i],f[j])))]for i,j in labels];inv=[mp.index(i)for i in range(99)]
 conv=lambda a:trmask(a,inv)
 hh=bm(i for i in range(6)if not(tW>>f[i]&1))
 return (conv(P),conv(N),conv(X),hh,conv(K),tuple(tuple(sorted((inv[i],inv[j])))for i,j in E)),inv
def reroot(state,f):
 C,G,pool,col=state
 return [f[x]for x in C],G,{f[e]:ol for e,ol in pool.items()}
def join(a,b,lim):
 C,G,P=a;D,H,Q=b;I={c:i for i,c in enumerate(C)};K={d:j for j,d in enumerate(D)}
 shared=set(C)&set(D);A=[c for c in C if c not in K];B=[d for d in D if d not in I];vs=list(shared)+A+B;n=len(vs);oid={e:j for j,e in enumerate(vs)};ds=[0]*n
 def trans(x,core):return bm(oid[core[i]]for i in inds(x))
 for i,c in enumerate(C):ds[oid[c]]|=trans(G[i],C)
 for j,d in enumerate(D):ds[oid[d]]|=trans(H[j],D)
 for i in range(n):
  for j in range(i):
   if (ds[i]&ds[j]).bit_count()+(ds[i]>>j&1)>2:return (1,0,0)
 free=list(range(len(shared),n));na=len(A);nb=len(B);mA=bm(oid[e]for e in A);mB=bm(oid[e]for e in B);domain={}
 for lhs,src,op,pool,core in [(A,C,D,Q,mB),(B,D,C,P,mA)]:
  ss=bm(k for k,c in enumerate(op)if c in shared)
  for x in lhs:
   v=oid[x];target=bm(k for k,c in enumerate(op)if c in shared and ds[v]>>oid[c]&1)
   options=[]
   for mask in pool[x]:
    if mask&ss!=target:continue
    q=trans(mask,op)&core;u=q|ds[v]
    if any((u&h).bit_count()+(u>>j&1)>2 for j,h in enumerate(ds)if j!=v):continue
    if any(((ds[j]&ds[k]).bit_count()+(ds[j]>>k&1))>=2 for j in inds(q)for k in inds(q)if j>k):continue
    options.append(q)
   if not options:return (2,0,0)
   domain[v]=set(options)
 touched=0;done=0
 def rec(dom):
  nonlocal touched,done
  touched+=1
  if lim and touched>lim:raise TimeoutError
  while True:
   g=ds.copy();poss=[0]*n;act=[]
   for v,ol in dom.items():
    if not ol:return False
    av=0;force=(1<<n)-1
    for u in ol:av|=u;force&=u
    g[v]|=force;poss[v]=av
    for j in inds(force):g[j]|=1<<v
   for i in free:
    if (g[i]&(mB if i<len(shared)+na else mA))&~poss[i]:return False
   bad=[bm(j for j in range(i)if (h&g[j]).bit_count()+(h>>j&1)>=2)for i,h in enumerate(g)]
   if any((h&g[j]).bit_count()+(h>>j&1)>2 for i,h in enumerate(g)for j in range(i)):return False
   checked=set(range(len(shared)))|set(oid[e]for e in D if e not in I)
   fixed=[v for v in free[:na]if len(dom[v])==1]
   if len(fixed)>=4 and rgraph(g,sorted(checked|set(fixed)))>38:return False
   checked=set(range(len(shared)))|set(oid[e]for e in C if e not in K)
   fixed=[v for v in free[na:]if len(dom[v])==1]
   if len(fixed)>=4 and rgraph(g,sorted(checked|set(fixed)))>38:return False
   same=True
   for v,ol in dom.items():
    side=mB if v<len(shared)+na else mA
    yes=g[v]&side;allow=bm(j for j in inds(side)if poss[j]>>v&1);ol2=set()
    for u in ol:
     if yes&~u or u&~allow:continue
     w=u|g[v]
     if any((w&h).bit_count()+(w>>i&1)>2 for i,h in enumerate(g)if i!=v):continue
     if any(((g[i]&g[j]).bit_count()+(g[i]>>j&1))>=2 for i in inds(u&~g[v])for j in inds(w)if i!=j):continue
     ol2.add(u)
    if not ol2:return False
    if ol2!=ol:same=False;dom[v]=ol2
   if same:break
  choices=[(len(u),v)for v,u in dom.items()if len(u)>1]
  if not choices:done+=1;return True
  _,v=min(choices)
  for u in dom[v]:
   nxt=dom.copy();nxt[v]={u}
   if rec(nxt):return True
  return False
 try:return (4 if rec(domain)else 3,touched,done)
 except TimeoutError:return (5,touched,done)
def rgraph(G,vs):
 a=[[ (3*(i==j)+4-(G[i]>>j&1))%7 for j in vs]for i in vs];r=0
 for j in range(len(vs)):
  k=next((k for k in range(r,len(vs))if a[k][j]),None)
  if k is None:continue
  f=a[k];a[k]=a[r];a[r]=f;iv=pow(f[j],-1,7)
  for k in range(r+1,len(vs)):
   g=a[k];d=g[j]*iv%7
   if d:a[k]=[(x-d*y)%7 for x,y in zip(g,f)]
  r+=1
  if r>38:break
 return r

import numpy as np,json,zlib,base64
ALLMASK=(1<<64)-1
def table2(by):
 tables={}
 for w,li in by.items():
  rr={}
  for idx,k in enumerate(['P','N','X']):
   x=[o[idx]for o in li];rr[k]=np.array([[v&ALLMASK for v in x],[v>>64 for v in x]],dtype=np.uint64)
  rr['U']=rr['P']|rr['X'];rr['sm']=li
  tables[w]=rr
 return tables
def pop(ar,m):
 return np.bitwise_count(ar[0]&np.uint64(m&ALLMASK)).astype(np.int16)+np.bitwise_count(ar[1]&np.uint64(m>>64)).astype(np.int16)
def pairfast(q,F2,eps,S,gp,tab):
 (P,N,X,wt,K,E),inv=tr(q,F2,eps);U=P|X;wold=q[3];Pold,Nold,Xold=q[:3]
 wp=bm([1+i for i in(7,9,11,12,13)]+[labels[i,j]for i,j in combinations((6,8,10),2)])
 def wm(w):
  return bm([0,7,9,11]+[labels[i,j]for i,j in combinations((7,9,11),2)]+[labels[i,j]for i in(7,9,11)for j in(12,13)]+[labels[i,12+int(not(w>>i&1))]for i in range(6)])
 v1p,v1m=trmask(wp,inv),trmask(wm(wold),inv);v2m=wm(wt)
 ww1=cbits([2*((v1p>>i&1)-(v1m>>i&1))-(-2 if i==0 else 2 if i in (13,14)else -int(12 in tuple(labels)[i-15]or 13 in tuple(labels)[i-15])if i>=15 else 0)for i in range(99)])
 YV2=(P&wp).bit_count()-(N&wp).bit_count()-(P&v2m).bit_count()+(N&v2m).bit_count();W1V2=dotac(wp,ww1)-dotac(v2m,ww1)
 R=tuple(trmask(x,inv)for x in fieldbits(*q[:4]));E=set(E)
 if W1V2==36:return [],(P,N,X,wt,K,E),inv,R # the same oriented 127 is covered by the published inverse bound
 t=tab[wt];pp,nn,uu=t['P'],t['N'],t['U']
 vv=3*(pop(pp,P)+pop(nn,N)-pop(pp,N)-pop(nn,P));b0=(vv==YV2+18+7*(pop(uu,P)-pop(uu,N)))
 b0&=(vv==pop(pp,v1p)-pop(pp,v1m)-pop(nn,v1p)+pop(nn,v1m)+18+7*(pop(pp,U)-pop(nn,U)))
 vals=sum(k*(3*(pop(pp,m)-pop(nn,m))-7*pop(uu,m))for k,m in ww1.items());b0&=vals==W1V2
 return [t['sm'][int(i)]for i in np.flatnonzero(b0)],(P,N,X,wt,K,E),inv,R
def run(reg,lo,hi,lims0,extra,skip,mode):
 overall=Counter();replayed=0;open_cases=[]
 ss,gg,by=tab();tab0=table2(by);id0=list(range(14));q0=[];lookup={}
 for si,s in enumerate(ss):
  for q in scale(s,id0,True):lookup[si,q[3]]=len(q0);q0.append(q)
 assert len(q0)==702
 @lru_cache(maxsize=720)
 def std(i):return seed(q0[i])
 fidx={f:i for i,f in enumerate(frames)};fn=nsF['action'];ginv=[[f.index(x)for x in range(14)]for f in gg]
 mats=[list(range(15))for _ in range(0)]
 gm=[[0]+[1+x for x in f]+[labels[tuple(sorted((f[i],f[k])))]for i,k in labels]for f in gg]
 for i in range(lo,hi):
  if i in skip or (extra is not None and i not in extra):continue
  t0=time();q=q0[i];base,wl=reg[i];ss0=std(i);ans=[];stats=Counter();checked=0
  for j in sorted((wl if mode!="opposite" else set())|({base} if mode!="cross" else set())):
   for ep in (0,1):
    big,qq,inv,r0=pairfast(q,frames[j],ep,ss,gg,tab0);p,n,x,wt,K,E=qq;stats[0]+=len(big)
    xform=fn([inv[k+1]-1 for k in range(14)],frames[base]);group={};a=reroot(ss0,inv)
    for pp,nn,xx,si,mi in big:
     if mi not in group:
      f=gg[mi];wc=bm(k for k in range(6)if (wt>>f[k]&1)^(f[12]&1));jj=fidx[fn(ginv[mi],xform)];group[mi]=(wc,jj)
     wc,jj=group[mi];oi=lookup[si,wc]
     if oi in skip or (jj not in reg[oi][1] and not (j==base and jj==reg[oi][0])):continue
     stats[1]+=1
     rr=fieldbits(pp,nn,xx,wt);cross=restrict(p,rr)
     if cross!=restrict(pp,r0)or dotr(r0,rr)!=12*(p&pp).bit_count()-cross+98:continue
     stats[2]+=1;q2=q0[oi];mm=gm[mi];kk=trmask(q2[4],mm);ee={tuple(sorted((mm[k],mm[l])))for k,l in q2[5]};com=K&kk
     if any(com>>k&com>>l&1 and(k,l)not in ee for k,l in E)or any(com>>k&com>>l&1 and(k,l)not in E for k,l in ee):continue
     stats[3]+=1
     if not checkoverlay(p,pp,r0,rr,K,E,kk,ee):continue
     stats[4]+=1
     stat,nodes,done=join(a,reroot(std(oi),mm),lims0);stats[4+stat]+=1;stats[10]+=nodes
     if stat>=4:ans.append((j,ep,oi,mi,stat,nodes))
   checked+=1
  print('END',i,base,checked,[stats[k]for k in range(11)],len(ans),ans[:25],round(time()-t0,2),flush=True)
  replayed+=1;overall.update(stats);open_cases.extend((i,)+u for u in ans)
 print('TOTAL',lo,hi,mode,replayed,[overall[k]for k in range(11)],len(open_cases),flush=True)
 assert not open_cases,open_cases[:5]
if __name__=='__main__':
 import argparse
 from root_prices import excluded
 p=argparse.ArgumentParser();p.add_argument('lo',type=int);p.add_argument('hi',type=int);p.add_argument('--mode',choices=('cross','opposite','both'),default='both');args=p.parse_args()
 here=Path(__file__).resolve().parent
 raw=json.loads(zlib.decompress(base64.b85decode((here/'rays.b85').read_text().strip())))
 reg={i:(b,set(li))for i,b,li in raw}
 # Verify all base prices with root_prices.py and regenerate rays.b85 with rays.py before treating slices as certified.
 run(reg,args.lo,args.hi,0,None,set(excluded(here)),args.mode)
