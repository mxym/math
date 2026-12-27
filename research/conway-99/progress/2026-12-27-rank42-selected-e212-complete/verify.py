#!/usr/bin/env python3
"""Finite native 36-site extension replay. Usage: verify.py UPSTREAM_gram36.py 22|26|28"""
import sys,itertools,math,importlib.util
from collections import Counter
from functools import lru_cache
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
spec=importlib.util.spec_from_file_location("five",sys.argv[1])
five=importlib.util.module_from_spec(spec);spec.loader.exec_module(five)
quart=[(30,197,-420,-735),(2,-251,336,735),(2,-251,140,735),(2,-251,140,980),(2,-251,140,1127),(2,-251,42,980),(2,-251,42,1323),(2,-251,-56,784),(2,-251,-154,980),(2,-251,-154,1176),(2,-251,-252,980),(2,-251,-252,1176),(2,-251,-448,735),(2,-251,-448,980)]
quin=[(-154,1274),(-252,1225),(-252,1372),(-350,980),(-350,1274),(-448,833),(-448,980),(-448,1029),(-546,784),(-644,441),(-644,539),(-644,588),(-840,49)]
polys=[(1,)+c for c in quart]+[(1,2,-251,a,b,1372)for a,b in quin]
def ev(q,t):
 a=0
 for c in q:a=a*t+c
 return a
def native(q):
 v=(-49)**(7-len(q))*ev(q,7)*ev(q,-7);assert v>0 and v%7203==0
 return v//7203
def fifth(x):
 lo,hi=0,1
 while hi**5<=x:hi*=2
 while hi-lo>1:
  mid=(lo+hi)//2
  if mid**5<=x:lo=mid
  else:hi=mid
 return lo
def sz(x):return max(abs(int(np.min(x))),abs(int(np.max(x)))) if np.size(x) else 0
def dot(A,B):
 assert A.shape[1]==B.shape[0] and A.shape[1]*sz(A)*sz(B)<2**62
 return A@B
def rowdot(A,B):
 assert A.shape==B.shape and A.shape[1]*sz(A)*sz(B)<2**62
 return np.sum(A*B,axis=1)
def adj(H):
 A=np.array([[(-1)**(i+j)*five.symdet(np.delete(np.delete(H,i,0),j,1))for j in range(5)]for i in range(5)],dtype=np.int64)
 return A
@lru_cache(None)
def box(ds):return np.array(list(itertools.product(*(range(i)for i in ds))),dtype=np.int64)
def cosets(H,d5,A):
 pr=five.minor_rank_p(H);r=len(pr);assert 0<=r<=2
 C=7*np.eye(5,dtype=np.int64)
 if r:
  U=H[:,pr]%7;z=U[pr,:]
  if r==1:V=np.array([[pow(int(z[0,0]),-1,7)]],dtype=np.int64)
  else:
   dt=(int(z[0,0])*int(z[1,1])-int(z[0,1])*int(z[1,0]))%7;assert dt
   V=np.array([[z[1,1],-z[0,1]],[-z[1,0],z[0,0]]],dtype=np.int64)*pow(dt,-1,7)
  C[:,pr]=dot(U,V)%7
 CM=sp.Matrix(C.tolist());HM=sp.Matrix(H.tolist());Z=CM.inv()*HM
 assert abs(int(CM.det()))==7**(5-r) and all(v.is_Integer for v in Z)
 Z=sp.Matrix([[int(v)for v in row]for row in Z.tolist()]);S=hermite_normal_form(Z)
 ds=tuple(int(S[i,i])for i in range(5))
 assert all(ds[i]>0 and all(S[i,j]==0 for j in range(i))for i in range(5))
 assert math.prod(ds)*7**(5-r)==d5
 W=dot(box(ds),C.T); Y=dot(W,A)%d5; nr=rowdot(W,Y)%d5
 Y=(Y+d5//2)%d5-d5//2
 assert len(W)==math.prod(ds)
 return nr,Y
def extend(H,d5,A,Ds):
 nr,Y=cosets(H,d5,A)
 for D in Ds:
  yy=Y[(nr+D)%d5==0]
  if not len(yy):continue
  wy0=dot(yy,H);assert np.all(wy0%d5==0);wy=wy0//d5
  ns=rowdot(wy,yy)+D;assert np.all(ns%d5==0)
  for v,k in zip(wy,ns//d5):
   a=int(k)
   if a%2 or a==24 or a<int(H[0,0]):continue
   G=np.zeros((6,6),dtype=np.int64);G[:5,:5]=H;G[5,5]=a;G[:5,5]=G[5,:5]=v
   if len(five.minor_rank_p(G))>2:continue
   if any((a*int(H[i,i])-int(v[i])**2)%7 not in(0,1,2,4)for i in range(5)):continue
   yield D,G
TV=np.array([v for v in itertools.product((-1,0,1),repeat=6)if v>(0,)*6],dtype=np.int64)
def reject(G,detail=False):
 R=dot(TV,G);ns=rowdot(R,TV);mu=int(G[0,0])
 if np.min(ns)<mu:
  i=int(np.argmin(ns));return ('below minimum',TV[i].tolist(),int(ns[i])) if detail else 'below minimum'
 if np.any(ns==24):
  i=int(np.flatnonzero(ns==24)[0]);return ('square 24',TV[i].tolist(),24) if detail else 'square 24'
 for x,y,ban in [(22,22,(6,7,10,11)),(22,26,(8,9,10,11)),(26,26,(10,11,12,13)),(28,28,(14,))]:
  a=TV[ns==x];b=R[ns==y]
  if not len(a) or not len(b):continue
  h=np.abs(dot(a,b.T))
  if x==y:np.fill_diagonal(h,0)
  bad=np.isin(h,ban)
  if x==y==22:bad|=h>9
  if np.any(bad):
   i,j=map(int,np.argwhere(bad)[0]);tag=f'{x}/{y} angle'
   return (tag,a[i].tolist(),TV[ns==y][j].tolist(),int(h[i,j])) if detail else tag
 return None
def control():
 H=np.diag([22,22,28,28,28]);A=adj(H);d=five.symdet(H)
 v=np.array([0,0,7,0,0]);N=42*d-int(v@A@v)
 assert (d,N)==(10624768,427646912)
 assert any(np.array_equal(g[:5,5],v) and int(g[5,5])==42 and reject(g) is None for _,g in extend(H,d,A,[N]))
def main(mu):
 control()
 assert len(polys)==27 and len(set(polys))==27
 Ns=sorted(set(native(q)for q in polys))
 assert max(Ns)==27659520 and 3*30**6>64*max(Ns)
 print('27 input polynomial determinants (source order):',[native(q)for q in polys],flush=True)
 floor=2253510 if mu==22 else 2442145
 Ds=[n for n in Ns if 3*mu**6<=64*n and floor**5<=8*mu*n**4]
 Dmax=fifth(8*mu*max(Ds)**4)
 seen=set();ct=Counter();size=Counter()
 for T,d3 in five.prefix3(Dmax):
  if T[0,0]!=mu:continue
  for V,d4 in five.e4(T,d3,Dmax):
   for H,d5 in five.extend5(V,d3,d4,Dmax):
    if d5<floor:continue
    assert np.max(abs(H-np.diag(np.diag(H))))<=100 and np.max(np.diag(H))<=155
    key=five.keys(H)
    if key in seen:continue
    seen.add(key)
    A=adj(H);assert np.array_equal(dot(H,A),d5*np.eye(5,dtype=np.int64))
    eligible=[n for n in Ds if d5**5<=8*mu*n**4]
    for n,G in extend(H,d5,A,eligible):
     size[n]+=1;why=reject(G)
     if why is None:
      print('UNRESOLVED',mu,n,G.tolist(),flush=True);raise AssertionError('unexcluded native table')
     ct[why]+=1
     if '--witnesses' in sys.argv:print('WITNESS',mu,n,G.tolist(),reject(G,True))
 print('mu,cap,number of five-Grams,number of six borders:',mu,Dmax,len(seen),sum(size.values()),flush=True)
 print('per Gram determinant:',sorted(size.items()),flush=True)
 print('strict graph-shell rejections:',sorted(ct.items()),flush=True)
 assert (Dmax,len(seen))=={22:(2526842,1766),26:(2612692,0),28:(2651705,1)}[mu]
 assert sum(size.values())==sum(ct.values())=={22:4830,26:0,28:2}[mu]
 assert dict(ct)=={22:{'below minimum':2735,'square 24':879,'22/22 angle':878,'22/26 angle':220,'26/26 angle':118},26:{},28:{'below minimum':2}}[mu]
if __name__=='__main__':
 mu=int(sys.argv[2]);assert mu in (22,26,28);main(mu)
