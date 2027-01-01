import sys,json,os
from pathlib import Path
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from itertools import combinations,product
import panels as pp
R=json.load(open('smaller1.json'))
def model(k,effective=False):
 ii,(j,),wt=R[k];g=pp.G[ii];rec=pp.parts[j];arms=list(zip(rec[1::2],rec[2::2]));allw=pp.panels(rec);X,Y=18,19;n=46
 a=IDPool();L=[];V=range(n);B0=range(9);B1=range(9,18);C=(44,45);xt=[tuple(range(20+4*i,24+4*i))for i in range(3)];yt=[tuple(range(32+4*i,36+4*i))for i in range(3)]
 def edge(u,v):
  assert u!=v
  return a.id(('e',min(u,v),max(u,v)))
 def atmost(z,k):
  z=list(z)
  if k<0:L.append([])
  elif k>=len(z):return
  elif k==0:L.extend([[-x]for x in z])
  elif k==1 and len(z)<=9:L.extend([[-x,-y]for x,y in combinations(z,2)])
  else:L.extend(CardEnc.atmost(z,k,vpool=a,encoding=EncType.seqcounter).clauses)
 def eq(z,k):z=list(z);atmost(z,k);atmost([-x for x in z],len(z)-k)
 def iff(x,y):L.extend([[-x,y],[-y,x]])
 def conj(x,y):
  v=a.id();L.extend([[-v,x],[-v,y],[v,-x,-y]]);return v
 def OR(z):
  z=list(z);q=a.id();L.append([-q]+z);L.extend([[-x,q]for x in z]);return q
 fixed={}
 def sb(i,j,v):
  h=edge(i,j)
  if h in fixed:assert fixed[h]==v
  else:fixed[h]=v;L.append([h if v else -h])
 def within(s):
  for i,j in combinations(s,2):sb(i,j,0)
 within(B0);within(B1);sb(X,Y,0);sb(44,45,0)
 for u,v in product(B0,B1):sb(u,v,(g[u]>>(v-9))&1)
 for p in range(18):sb(X,p,0);sb(Y,p,0)
 for u in range(20,46):sb(X,u,int(u<=31 or u>=44));sb(Y,u,int(u>=32))
 Fs=[]
 for i,(P,M)in enumerate(arms):
  p=pp.ids(P);m=[9+x for x in pp.ids(M)];xti,yti=xt[i],yt[i];f=[X]+p+list(yti);q=[Y]+m+list(xti);Fs.append((f,q));within(f);within(q)
  ww=[(a.id(),z)for z in allw[i]];eq([w for w,z in ww],1)
  obj={}
  for w,(pl,mi,inter)in ww:
   for ids,others,V1 in [(xti,p,pl),(yti,m,mi),(xti,yti,inter)]:
    for i1,pt in enumerate(ids):
     for j1,ot in enumerate(others):
      h=edge(pt,ot);obj.setdefault(h,[[],[]])[V1[i1]>>j1&1].append(w)
  for h,(zero,one)in obj.items():
   if not zero or not one:
    b=int(bool(one));assert h not in fixed;fixed[h]=b;L.append([h if b else -h])
   else:
    L.append([-h]+one);L.append([h]+zero)
 def exactheight(v,shore,cap):
  ls=[edge(v,w)for w in shore];m=sum(fixed.get(h,0)for h in ls);z=[h for h in ls if h not in fixed];atmost(z,cap-m);nxt=[]
  for j in range(1,cap+1):
   h=a.id();nxt.append(h)
   bound=j-m
   if bound<=0:L.append([h])
   elif bound>len(z):L.append([-h])
   elif bound==1:iff(h,OR(z))
   elif bound==2:
    prev=None;l=[]
    for t in z:
     if prev:l.append(conj(prev,t));prev=OR((prev,t))
     else:prev=t
    iff(h,OR(l))
   else:raise AssertionError
  return nxt
 for f,q in Fs:
  hs=[];zz=[]
  for v in V:
   if v in f or v in q:continue
   A=exactheight(v,f,2);B=exactheight(v,q,2)
   for w,z in zip(A,B):iff(w,z)
   hs.append(A[1]);zz.append(-A[0])
  atmost(hs,8);atmost(zz,11)
 for v in range(20,46):
  A=exactheight(v,B0,2);B=exactheight(v,B1,2)
  if effective and v==44:L.append([A[1]])
  for w,z in zip(A,B):iff(w,z)
 for u,v in combinations(V,2):
  if u in (X,Y)or v in (X,Y):
   full=True
  else:full=False
  z=[];m=0
  for t in V:
   if t in (u,v):continue
   h=edge(u,t);i=edge(v,t);x=fixed.get(h);y=fixed.get(i)
   if x==0 or y==0:continue
   if x==1 and y==1:m+=1
   elif x==1:z.append(i)
   elif y==1:z.append(h)
   else:z.append(conj(h,i))
  e=edge(u,v)
  if e in fixed:m+=fixed[e]
  else:z.append(e)
  if full:eq(z,2-m)
  else:atmost(z,2-m)
 return a,L
