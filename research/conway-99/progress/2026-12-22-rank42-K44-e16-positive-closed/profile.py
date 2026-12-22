from itertools import combinations,product
from collections import Counter
from math import comb,lcm
from functools import lru_cache
from pathlib import Path
import importlib,sys,json
M=importlib.import_module('grid_common')
T,Id,VA,VB,WW,Wc,F,FI,FZ,vol,S=(getattr(M,k)for k in ('T','Id','VA','VB','WW','Wc','F','FI','FZ','vol','S'))
transforms=tuple(tuple((v^a)if v<4 else 4+((v-4)^b)for v in range(8))for a,b in product(range(4),repeat=2))
translation=tuple(tuple(Id[sum(1<<g[v]for v in range(8)if t>>v&1)]for t in T)for g in transforms)
pairorb={(i,j):min(tuple(sorted((g[i],g[j])))for g in translation)for i in range(28)for j in range(i,28)}
pairorb.update({(j,i):k for (i,j),k in tuple(pairorb.items())})
axis=lambda t: next(x for x in range(1,4)if (t&15 in (3,12) if x==1 else t&15 in (5,10) if x==2 else t&15 in (6,9)))
Aorb=tuple(axis(f)-1 for f in F);Borb=tuple(axis(f>>4)-1 for f in F)
AO=tuple(3*a+b for a,b in zip(Aorb,Borb)); FIc=tuple(FI[F.index(255-f)]for f in F)
@lru_cache(None)
def possible_wsets(q,ks):
 cells=[i for i in range(16)if not(q&T[WW[i]])]
 stab=tuple(tuple(Wc[g[i]]for i in WW)for g in translation if q==0 or g[Id[q]]==Id[q])
 P=[]
 for k in ks:
  seen=set()
  for wl in combinations(cells,k):
   if wl in seen:continue
   seen.update(tuple(sorted(g[i] for i in wl))for g in stab);P.append(wl)
 return P

def margins(w,eps):
 return tuple(tuple(2*q-2-w//4 for q in r)for r in combinations_with_rep(3)if sum(r)==12-eps and all(2*q>=2+w//4 for q in r))
def combinations_with_rep(k):
 from itertools import combinations_with_replacement
 return combinations_with_replacement(range(9),k)

def arrays(R,S):
 for p in product(*(range(min(R[0],c)+1)for c in S)):
  if sum(p)!=R[0]:continue
  R1=tuple(c-d for c,d in zip(S,p))
  for q in product(*(range(min(R[1],c)+1)for c in R1)):
   if sum(q)!=R[1]:continue
   yield p+q+tuple(c-d for c,d in zip(R1,q))

def create(w,eps,rA,rB,difs=None):
 R={};eq=lambda k,v:R.__setitem__(k,v)
 hist=((10,16,4),(11,14,5))if eps==0 else ((10,18,2),(10,18,2))
 N=(('NA2',2,0,1,2),('NAB',1,1,14,6),('NABB',1,2,2,4))if eps==0 else (('NA2',2,0,2,2),('NB2',0,2,2,2),('NAB',1,1,9,8),('NAAB',2,1,2,6),('NABB',1,2,2,6))
 Ncount={n:(a,b)for n,a,b,_,_ in N}
 Vrep=tuple(min(g[i] for g in translation)for i in range(28))
 for i in sorted(set(Vrep)):eq(('site',i),vol[i]*Vrep.count(i))
 for t in ('PA','PB'):
  for p in range(eps+1):eq(('old',t,p),3-eps if p==0 else eps)
 for t,a,b,z,c in N:eq(('old',t,0),z)
 for s in range(2):
  for i in range(3):eq(('hist',s,i),hist[s][i])
 for i,j in combinations(range(28),2):
  x,y=pairorb[i,j];R['mom',x,y]=R.get(('mom',x,y),0)+4*vol[i]*vol[j]
  if not(T[i]&T[j]) and Vrep[i]!=Vrep[j]:eq(('edge',x,y),0)
 for i in range(28):
  x,y=pairorb[i,i];R['mom',x,y]=R.get(('mom',x,y),0)+4*comb(vol[i],2)
 for a in range(3):
  eq(('rho',0,a),rA[a]+2+w//4);eq(('rho',1,a),rB[a]+2+w//4)
 eq(('Wdeg',),2*w);eq(('Wneg',),32)
 eq(('Wsurplus',),3*w-16)
 for k0 in (0,2,4,6):eq(('Whist',k0),0)
 if eps:
  for q in range(2):eq(('Nhat',q),1)
 for s in range(2):eq(('Wpos',s),96)
 for z in range(9):eq(('cost',z),116);eq(('e',z),20 if difs is None else 20-2*difs[z]);
 ii={k:i for i,k in enumerate(R)};columns=set()
 def generate(typ,q,p,da,db,kmax):
  i0=Id[q]if q else None;s=S[i0]if q else 3
  A=tuple(i for i in range(4)if not(q>>i&1)and da);B=tuple(i for i in range(4,8)if not(q>>i&1)and db)
  for wl in possible_wsets(q,tuple(range(0,kmax+1,2))):
   if any(t//4 not in A or 4+t%4 not in B for t in wl):continue
   for d in M.patterns(A,B,da,db,wl):
    b=d+tuple((WW[t],1)for t in wl);D=dict(b)
    if any(sum(D.get(j,0)for j in f)>5 for f in FZ[q]):continue
    if s in (0,1) and any(z>2 for j,z in d if S[j]!=s):continue
    if q:
     words=tuple(sorted(tuple(T[j]for j,n in b for _ in range(n))+(0,)*(p+2)+(240 if s==0 else 15,)*p))
     if not M.link(words):continue
    L=Counter()
    k=len(wl)
    if s!=3 or typ.startswith('N'):
     t=(k-2)*(k-4)//2 if s in (0,1) else k*(k-2)//2
     if t>3*w-16:continue
     L['Wsurplus',]+=t
    for (j,n),(k,m) in combinations(b,2):L[('mom',)+pairorb[j,k]]+=2*n*m
    for j,n in b:L[('mom',)+pairorb[j,j]]+=n*(n-1)
    if q:
     x=Vrep[i0];L['site',x]=1
     for j,n in b:
      po=pairorb[i0,j];L[('mom',)+po]+=n
      if x!=Vrep[j]:L[('edge',)+po]+=n*(1 if x<Vrep[j] else -1)
     if s==2:
      L['Wdeg',]+=len(wl);L['Whist',len(wl)]+=1
     else:
      L['hist',s,p]+=1;L['Wpos',1-s]+=p*len(wl);L['rho',s,axis(q>>(4*s))-1]+=p
    else:
     L['old',typ,p]+=1
     if typ.startswith('N'):
      L['Wneg',]+=len(wl)
      if eps:
       if typ=='NA2'and len(wl)==2:L['Nhat',0]+=1
       if typ=='NB2'and len(wl)==2:L['Nhat',1]+=1
       if typ=='NAB'and len(wl)==8:
        for q0 in range(2):L['Nhat',q0]+=1
      for j in (0,1):L['Wpos',j]+=Ncount[typ][j]*len(wl)
    for f,J,K,o in zip(F,FI,FIc,AO):
     v=(f&q).bit_count()if q else 1; H=sum(D.get(j,0)for j in J)
     if v==1:L['cost',o]+=(H-1)*(H-2)
     elif v==2:
      if H>2:break
      L['cost',o]+=H*(H-1)
      # Count VA--VB and W--W edges twice, then use cost row doubled below.
      L['e',o]+=H;L['cost',o]+=5*H
     else:
      H=sum(D.get(j,0)for j in K)
      if H>2:break
      L['cost',o]+=H*(H-1)
    else:
     columns.add(tuple(sorted((ii[k],v)for k,v in L.items()if v)))
 for i in sorted(set(Vrep)):
  s=S[i]
  for p in range(1 if s==2 else 3):generate('W'if s==2 else ('VA','VB')[s],T[i],p,4-p*(s==1),4-p*(s==0),min(w//2,6) if s==2 else 8)
 for n,a,b,_,k in N:generate(n,0,0,4-a,4-b,k)
 for t in ('PA','PB'):
  for p in range(eps+1):generate(t,0,p,0 if t=='PA' else 4-p,4-p if t=='PA' else 0,0)
 for j in range(9):
  R['cost',j]*=2;R['e',j]*=2
  if difs is None:columns.add(((ii['e',j],1),))
 if eps:
  for q in range(2):columns.add(((ii['Nhat',q],1),))
 return list(R),list(R.values()),sorted(columns)


