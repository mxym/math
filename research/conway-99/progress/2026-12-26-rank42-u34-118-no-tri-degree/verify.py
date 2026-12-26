

from itertools import product,combinations,combinations_with_replacement
import numpy as np
def allstars(e,T,M,hh,ho,mcuts=True):
 D=[i for i,n in enumerate(hh)if n];O=[i for i,n in enumerate(ho)if n];ds=D+O;ns=[hh[i]for i in D]+[ho[i]for i in O];k=len(D);L=len(ds);I=range(L);V=[]
 from functools import cache
 @cache
 def sub(d_list,cap,total):
  if not cap:return [((),0)]if not total else []
  return [((j,)+r,v+j*d_list[0])for j in range(max(0,total-sum(cap[1:])),min(total,cap[0])+1)for r,v in sub(d_list[1:],cap[1:],total-j)]
 def avail(kk,idx):return tuple(ns[j]-(j==idx)for j in kk)
 for i,d in enumerate(ds):
  A=sub(tuple(D),avail(range(k),i),d);B=sub(tuple(O),avail(range(k,L),i),14-d);gb={}
  for c,w in B:gb.setdefault(w,[]).append(c)
  for q,F in A:
   w=(82 if i<k else 70)-d-F
   for z in gb.get(w,()):
    if i>=k:
     ext={x:n for x,n in zip(O,z)};r=119-e
     if d==5+r and any(n for x,n in ext.items()if x not in (2,3,4)):continue
     if 5+r in O and d!=5+r:
      seen=ext.get(5+r,0)
      if seen and d not in (2,3,4)or not seen and d not in (3,4,5):continue
     if e==117 and d==6 and ext.get(6,0):continue
    V.append((i,q+z))
 if len(set(v[0]for v in V))!=L:return 'empty',
 K=np.array([i for i,q in V],np.int8);Q=np.array([q for i,q in V],np.int16).T;CM=np.array([K==i for i in I],np.int16)
 tr=[t for t in combinations_with_replacement(I,3)if not(T==0 and max(t)<k)and all(ns[i]>=t.count(i)for i in t)]
 EQ=[];RB=[];IQ=[];IB=[]
 def add(x,y):EQ.append(x);RB.append(y)
 def ap(x,t):return np.r_[x,np.array(t,np.int16)]
 def star(x):return ap(x,[0]*len(tr))
 def tri(y):return ap(np.zeros(len(K),np.int16),y)
 for i in I:add(star(CM[i]),ns[i])
 add(tri([1]*len(tr)),231)
 for i,j in combinations(I,2):add(star(CM[i]*Q[j]-CM[j]*Q[i]),0)
 for i in I:
  for j in range(i+1):
   if i==j:add(star(Q[i]*(Q[i]-1)+CM[i]*Q[i]),2*ns[i]*(ns[i]-1))
   else:add(star(Q[i]*Q[j]+CM[i]*Q[j]),2*ns[i]*ns[j])
   get=lambda a:a.count(i)*(a.count(i)-1) if i==j else a.count(i)*a.count(j)
   add(ap(CM[i]*Q[j],[-get(a) for a in tr]),0)
 if T:add(tri([int(max(z)<k)for z in tr]),T)
 for i in I:
  other=(list(range(k))if i<k else list(I))
  hats={tuple(v)for m in [1,2]for v in combinations(I,m)}|{tuple(range(k)),tuple(range(k,L))}
  if mcuts:hats|={tuple(v)for v in combinations(I,3)}
  for S in sorted(hats):
   # q_S odd contributes at least one directed pair crossing cut in matching on each actual neighborhood
   nr=Q[list(S)].sum(0)
   sh=[sum(1 for j,a in enumerate(t0)if a==i and all(t0[h]in S for h in range(3)if h!=j)) for t0 in tr]
   IQ.append(ap(CM[i]*(nr//2),[-count for count in sh]));IB.append(0)
 E=np.array(EQ,np.int16);U=np.array(IQ,np.int16);b=np.array(RB,np.int64);u=np.array(IB,np.int64)
 return E,b,U,u



from itertools import product,combinations,combinations_with_replacement
import numpy as np
def go(a,mcuts=False):
 raw=[(0,6,0,9-a),(0,6,1,a),(0,7,0,20+a),(0,7,1,6-a),(1,2,1,2),(1,3,0,2+a),(1,3,1,6-a),(1,4,0,45-a),(1,4,1,a),(1,5,0,8),(1,6,0,1)]
 raw=[row for row in raw if row[-1]];ds=[i[1]for i in raw];ns=[i[-1]for i in raw];xF=[i[2]for i in raw];k=sum(r[0]==0 for r in raw);L=len(ds);I=range(L);V=[];xix=L-1;T=0;assert sum(ns)==99 and sum(ns[:k])==35 and sum(n*z for n,z in zip(ns,xF))==14
 from functools import cache
 @cache
 def sub(ds,ad,cap,total,fl):
  if not cap:return [((),0,0)]if total==0 else []
  return [((u,)+v,z+u*ds[0],l+u*ad[0])for u in range(max(0,total-sum(cap[1:])),min(total,cap[0],fl if ad[0] else total)+1)for v,z,l in sub(ds[1:],ad[1:],cap[1:],total-u,fl-u*ad[0])]
 for i,d in enumerate(ds):
  cmax=14 if i==xix else 2-xF[i]
  if i==xix:
   V.append((i,tuple(n if f else 0 for n,f in zip(ns,xF))));continue
  left=tuple(ns[j]-int(i==j)for j in range(k));right=tuple(ns[j]-int(i==j)for j in range(k,xix))
  A=sub(tuple(ds[:k]),tuple(xF[:k]),left,d,cmax);B=sub(tuple(ds[k:xix]),tuple(xF[k:xix]),right,14-d-xF[i],cmax);gb={}
  for c,f,g in B:gb.setdefault((f,g),[]).append(c)
  for q,F,l in A:
   w=(82 if i<k else 70)-d-F-6*xF[i]
   for z in gb.get((w,cmax-l),()):V.append((i,q+z+(xF[i],)))
 if len(set(v[0]for v in V))!=L:return 'empty',

 def okTri(i,j,h):
  tri=(i,j,h)
  if all(x<k for x in tri):return False
  if sum(x<k for x in tri)==1 and next(ds[x]for x in tri if x<k)==7:return False
  if xix in tri and (tri.count(xix)>1 or any(not xF[x]for x in tri if x!=xix)):return False
  return True
 from functools import cache
 from itertools import combinations_with_replacement as cwr
 tri0={p for p in cwr(I,3)if all(ns[i]>=p.count(i)for i in p)and okTri(*p)}
 @cache
 def perms(i,q):
  if sum(q)==0:return frozenset()
  a=next(j for j in I if q[j]);vec=list(q);vec[a]-=1;good=set();found=False
  for b in range(a,L):
   if not vec[b]:continue
   t=tuple(sorted((i,a,b)))
   if t not in tri0:continue
   vec[b]-=1;c=perms(i,tuple(vec));vec[b]+=1
   if c is not None:found=True;good.add(t);good.update(c)
  return frozenset(good) if found else None
 while True:
  bkeep=[set() for i in I]; VV=[]
  for i,q in V:
   p=perms(i,tuple(q))
   if p is not None:VV.append((i,q));bkeep[i].update(p)
  nn={t for t in tri0 if all(t in bkeep[i]for i in t)}
  if nn==tri0:V=VV;break
  V=VV;tri0=nn;perms.cache_clear()
 if len(set(v[0]for v in V))!=L:return 'empty',
 K=np.array([i for i,q in V],np.int8);Q=np.array([q for i,q in V],np.int16).T;CM=np.array([K==i for i in I],np.int16)
 tr=sorted(tri0)
 EQ=[];RB=[];IQ=[];IB=[]
 def add(x,y):EQ.append(x);RB.append(y)
 def ap(x,t):return np.r_[x,np.array(t,np.int16)]
 def star(x):return ap(x,[0]*len(tr))
 def tri(y):return ap(np.zeros(len(K),np.int16),y)
 for i in I:add(star(CM[i]),ns[i])
 add(tri([1]*len(tr)),231)
 for i,j in combinations(I,2):add(star(CM[i]*Q[j]-CM[j]*Q[i]),0)
 for i in I:
  for j in range(i+1):
   if i==j:add(star(Q[i]*(Q[i]-1)+CM[i]*Q[i]),2*ns[i]*(ns[i]-1))
   else:add(star(Q[i]*Q[j]+CM[i]*Q[j]),2*ns[i]*ns[j])
   get=lambda a:a.count(i)*(a.count(i)-1) if i==j else a.count(i)*a.count(j)
   add(ap(CM[i]*Q[j],[-get(a) for a in tr]),0)
 if T:add(tri([int(max(z)<k)for z in tr]),T)
 for i in I:
  other=(list(range(k))if i<k else list(I))
  hats={tuple(v)for m in [1,2]for v in combinations(I,m)}|{tuple(range(k)),tuple(range(k,L))}
  if mcuts:hats|={tuple(v)for v in combinations(I,3)}
  for S in sorted(hats):
   # q_S odd contributes at least one directed pair crossing cut in matching on each actual neighborhood
   nr=Q[list(S)].sum(0)
   sh=[sum(1 for j,a in enumerate(t0)if a==i and all(t0[h]in S for h in range(3)if h!=j)) for t0 in tr]
   IQ.append(ap(CM[i]*(nr//2),[-count for count in sh]));IB.append(0)
 E=np.array(EQ,np.int16);U=np.array(IQ,np.int16);b=np.array(RB,np.int64);u=np.array(IB,np.int64)
 return E,b,U,u


def ck(out,p):
 if p==0:return len(out)==1 and out[0]=='empty'
 E,b,U,u=out;M=np.vstack([E,U]);h=np.r_[b,u];w=[0]*len(h)
 for i,z in p:
  if not(0<=i<len(w)) or w[i]:return False
  w[i]=z
 cap=max(int(abs(M).max()),int(abs(h).max()))*max(map(abs,w))*len(w);w=np.asarray(w,dtype=np.int64 if cap<2**62 else object)
 return int(min(w[len(E):],default=0))>=0 and int(max(w@M))<=0 and int(w@h)>0

import base64,zlib,json
from pathlib import Path
def main(pr):
 p1,p2=({k:z for k,z in json.loads(zlib.decompress(base64.b64decode(pr[t]))).items()}for t in ['degree','marked']);live=[];counts=[]
 for j in range(5):
  H=(0,0,0,0,0,j,9-2*j,26+j);M=sum(i*i*a for i,a in enumerate(H));num=0
  for a in range(8):
   for b in range(29):
    for h in [0,1]:
     d=2*a+b-2*h-2;c=64-a-b-d-h
     if min(c,d)<0 or 4*a+b+d+4*h!=28-2*j:continue
     num+=1;O=(0,0,a,b,c,d,h,0,0);key=repr((M,H,O));
     if key not in p1:live.append((M,H,O));continue
     assert ck(allstars(118,0,M,H,O,False),p1.pop(key))
  counts.append(num)
 assert counts==[11,10,10,9,8] and not p1 and live==[(1598,(0,0,0,0,0,0,9,26),(0,0,2,8,45,8,1,0,0))];print('whole S/O mother',counts,'48 -> just',live)
 for a in [0,1,2,5,6]:assert ck(go(a,True),p2.pop(str(a)))
 assert not p2;print('PASS fixed q6 center exact extension: a only 3 or 4')
if __name__=='__main__':main(json.loads((Path(__file__).parent/'prices.json').read_text()))
