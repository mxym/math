from itertools import combinations
from collections import defaultdict,Counter
import numpy as np,sys
def prune(v,ca,cb,H,maxstep=100,extra=None):
 v=np.asarray(v,dtype=np.int16);n,k=v.shape
 if not n:return 0,0
 rem=2-v-v@H;M=2+12*np.eye(k,dtype=int)-H-H@H
 db=[21,22,30,31,32,33,34];ce=[0,7,14];ib=((H[:,:21].sum(axis=1)==0)&(np.arange(k)>=23));ib[30:35]=False
 bv=v[:,:21].sum(1)==0;d=v[:,db].sum(1);bc=np.where(bv,d,1+v[:,ce].sum(1)+d)-v@ib
 need=14-v.sum(1);allbits=(1<<n)-1
 q=[list(map(int,np.flatnonzero(x))) for x in v]
 pos=[0]*k;zr=[0]*k;ac=[0]*58;ab=[0]*58;BB=0
 for j,p in enumerate(q):
  x=1<<j
  for a in p:pos[a]|=x
  for a in np.flatnonzero(rem[j]==0):zr[a]|=x
  ac[ca[j]]|=x;ab[cb[j]]|=x
  if bv[j]:BB|=x
 pair={(a,b):pos[a]&pos[b] for a,b in combinations(range(k),2)}
 small=[(x,mb) for (a,b),x in pair.items() if (mb:=int(M[a,b]))>0]
 for i in range(k):small.append((pos[i],int(M[i,i])))
 small.sort(key=lambda p:p[0].bit_count())
 C=[];E=[]
 for j,p in enumerate(q):
  bad=ac[ca[j]]|ab[cb[j]];bdp=0;bdt=0
  for i,a in enumerate(p):
   for h,b in enumerate(p[i+1:],i+1):
    m=pair[a,b];bdp|=m
    for c in p[h+1:]:bdt|=m&pos[c]
  acpt=allbits&~(bad|bdt);badj=bdp
  for b in p:badj|=zr[b]
  for a in np.flatnonzero(rem[j]==0):badj|=pos[a]
  C.append(acpt if extra is None else acpt&extra[0][j]);E.append(acpt&~badj if extra is None else acpt&~badj&extra[1][j])
 active=allbits
 for step in range(maxstep):
  ids=[j for j in range(n) if active>>j&1];alive=active
  for j in ids:
   a=C[j]&active;e=E[j]&active;byte=1<<j
   if e.bit_count()<need[j] or (e&BB).bit_count()<bc[j] or (e&~BB).bit_count()<need[j]-bc[j] or any((p&e).bit_count()<int(h) for p,h in zip(pos,rem[j]) if h):alive^=byte;continue
   if any((a&tt).bit_count()+(1 if byte&tt else 0)<h for tt,h in small):alive^=byte;continue
   for cells,cur in ((ac,ca[j]),(ab,cb[j])):
    mx=0;md=0;mc=0
    for t,mask in enumerate(cells):
     if t==cur:continue
     if not a&mask:break
     if e&mask:mx+=1
     if e&BB&mask:md+=1
     if e&~BB&mask:mc+=1
    else:
     if mx>=need[j] and md>=bc[j] and mc>=need[j]-bc[j]:continue
    alive^=byte;break
  if any(not alive&mask for mask in ac+ab):return 0,step+1
  if alive==active:return alive.bit_count(),step+1
  active=alive
 return active.bit_count(),maxstep
