from pathlib import Path
import json,itertools,runpy
from collections import Counter
from functools import lru_cache
def rows(k0,h,t,D,F,out,G,eD,ef):
 R,POP=G['R'],G['pop'];n=len(h);bs=G['bits'];mm=[sum((y==k)<<i for i,y in enumerate(t))for k in range(10)];X=2;assert t[X]==8;xmask=h[X]
 def ds(k):return -int(k in(3,4))+int(k in(5,6))
 Z=[0,0,0,1,-1,1,-1,2,-2,0]
 def dval(k,x):return (ds(k)-Z[k])//2+x
 def fval(k):return (ds(k)+Z[k])//2
 rem=[];sz=[1]*n
 for k in range(10):
  for x in range(2):
   total=R[t[X]][k]if x else POP[k]-R[t[X]][k];s=total-(mm[k]&(xmask if x else ~xmask)).bit_count()
   assert s>=0
   if s:rem.append((k,x));sz.append(s)
 l=len(sz);rid={v:n+j for j,v in enumerate(rem)};DA=D+[dval(k,x)for k,x in rem];FA=F+[fval(k)for k,x in rem]
 assert sum(s*d for s,d in zip(sz,DA))==11 and sum(s*abs(d)for s,d in zip(sz,DA))==25;assert sum(s*(f>0)for s,f in zip(sz,FA))==13==sum(s*(f<0)for s,f in zip(sz,FA))
 dpr=[sum((m>>j&1)for j,b in enumerate(F)if b==(1 if i==0 else -1))for i,m in enumerate(h[:2])];assert sorted(dpr)==[1,2]
 dq=sum((h[1]>>j&1)for j,b in enumerate(D)if b<0);assert dq in(0,1)
 def distr(k,m,a):
  old=[(m&v).bit_count()for v in mm];nx=(14 if a==X else 2-int(m>>X&1))-(m&xmask).bit_count()
  if nx<0:return
  if k==9:
   opts=[]
   for c in range(2):
    w=2-c
    for bp in range(old[7],4):
     for bn in range(old[8],4):
      sm=w-bp+bn
      for up in range(w+1):
       vp=sm-up
       if 0<=vp<=w:opts.append((0,0,c,up,w-up,vp,w-vp,bp,bn,10+c-bp-bn))
  else:opts=[R[k]]
  for targ in opts:
   ex=[v-w for v,w in zip(targ,old)]
   if min(ex)<0 or sum(ex)+m.bit_count()!=14:continue
   xx=[]
   for k2,z in enumerate(ex):
    ia=rid.get((k2,0));ib=rid.get((k2,1));l0=(sz[ia]-(a==ia))if ia is not None else 0;l1=(sz[ib]-(a==ib)) if ib is not None else 0
    lo=max(0,z-l0);hi=min(l1,z)
    if lo>hi:break
    xx.append(range(lo,hi+1))
   if len(xx)<10:continue
   possible=[0]*11;upper=[0]*11
   for j in range(9,-1,-1):possible[j]=possible[j+1]+xx[j].start;upper[j]=upper[j+1]+xx[j].stop-1
   if not possible[0]<=nx<=upper[0]:continue
   def sub(i,left,part):
    if i==10:
     if not left:yield list(part)
     return
    for u in xx[i]:
     if possible[i+1]<=left-u<=upper[i+1]:
      part.append(u);yield from sub(i+1,left-u,part);part.pop()
   for part in sub(0,nx,[]):
    v={j:1 for j in bs(m)}
    for k2,z in enumerate(ex):
     xx1=part[k2];xx0=z-xx1
     if xx1:v[rid[(k2,1)]]=xx1
     if xx0:v[rid[(k2,0)]]=xx0
    yield v
 def emit(a,k,m):
  for v in distr(k,m,a):
   dd=DA[a];ff=FA[a];dp=sum(z for j,z in v.items()if DA[j]>0);dn=sum(z for j,z in v.items()if DA[j]<0);fp=sum(z for j,z in v.items()if FA[j]>0);fn=sum(z for j,z in v.items()if FA[j]<0)
   if dp-dn!=2-4*dd or fp-fn!=-4*ff:continue
   if dd<0 and (dn>int(eD>0)or a==X and dn):continue
   if dd>0 and dp>2 or dd==0 and dn>3:continue
   if ff==0 and fp>5 or ff>0 and fp>ef or ff<0 and fn>ef:continue
   if a in(0,1)and (fp if a==0 else fn)!=dpr[a]:continue
   if a==0 and dp!=1:continue
   if a==1 and sum(z for j,z in v.items()if DA[j]>0 and (j<n and xmask>>j&1 or j>=n and rem[j-n][1]))!=dq:continue
   if ef==4 and ((ff==0 and fp not in(1,2))or (ff and a not in(0,1)and (fp if ff>0 else fn)>1)):continue
   yield a,v,(dp,dn,fp,fn)
 def gen():
  for i,(k,m)in enumerate(zip(t,h)):yield from emit(i,k,m)
  for m,k,d,f in out:
   a=rid.get((k,(m>>X)&1))
   if a is None:continue
   assert d==DA[a]and f==FA[a];yield from emit(a,k,m)
 return l,sz,DA,FA,gen
