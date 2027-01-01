from math import comb
from itertools import combinations_with_replacement as CW
from collections import Counter
def loc(s,e):
 o=s-26;lmin=3 if s<=37 else 2
 for c in range(lmin,13-e):
  L=lambda v:comb(v,2)-max(0,v-6)
  for b in range(13-e-c):
   g=12-e-c-b
   if g>49-s or (s==38 and e and not b):continue
   for a in range(max(1,b),min(23,(L(c)+2*b)//3,L(c+b)//3,((5-e)*c+b+e)//3)+1):
    if not e and a<s-27:continue
    if e and (a==1 and s-c<36 or a==2 and s-c<34 or a in (3,4) and s-c<23-a+12):continue
    if 3*a-b<c:continue
    r=s-(12-e-g)-2*a
    if any(r<lmin*x+(lmin-2)*y-comb(x+y,2) for x in range(e+g+1)for y in range(b+1)):continue
    yield a,b,c,g
def model(s,Q):
 A,B,C,G=Q;nb=[C,B,G];W=s-C-2*A-B
 assert W>=0
 Z=[];cost=[];equal={'count':12,'a':92-A,'b':46-B,'c':2*s-C,'F':C,'P':B,'sum_n':3*A-B,'sum_x':2*B,'sum_y':2*(A-B)}
 le={'blind':38-s};types=set()
 def add(z,p=0):Z.append(z);cost.append(p)
 def make(n,x,y,r):
  return [1,n,x,r]
 for a,b,c,g in loc(s,1):
  for role in range(3):
   if not nb[role]:continue
   T=role,c,a==b
   for n in (range(1,6) if role==0 else [0]):
    for x in range(max(0,2*n+1-C,n-A+B) if n else 0,min(B,n)+1):
     for y in range(max(0,2*n+1-c,n-a+b) if n else 0,min(b,n-x)+1):
      if not n and role==1 and not b:continue
      r=n-x-y;d=(c-1-2*n+y if n else c-2 if role==1 else c)
      if not 0<=d<=W:continue
      z={'count':1,'a':a,'b':b,'c':c,'F':int(role==0),'P':int(role==1),'sum_n':n,'sum_x':x,'sum_y':y,'blind':int(b==0)}
      for K,v in zip(('Cnt','Load','Priv','Cent'),[c-int(role==0),3*a-b-n,2*b-y,a-b-r]):z[T,K]=v
      # Marked edge incidences: FF0 is central at both ends; FF+ is private
      # at this end and FF- is central. FP/ PF uses the private P side.
      for K,v in zip(('FF0','FF+','FF-','FP','PF','pair','markedpair'),[x,y,2*r,x,2*(role==1),b-int(role==1),y]):z[T,K]=v
      for dest in range(3):
       z[T,'cand',dest]=-(nb[dest]-int(role==dest));le[T,'cand',dest]=0
      for D in range(1,13):
       if d>=D:z['rbound',D]=1
      for k in range(10,18):
       z['mates',k]=int(a>=k)-int(a<=18-k);le['mates',k]=0
      add(z,comb(n,2));types.add(T)
 for D in range(1,13):
  le['rbound',D]=min([u-1 for u in range(1,13)if u*D-comb(u,2)>W]+[12])
 nverts=len(Z)
 for t,u in CW(sorted(types),2):
  p,c,alli=t;q,d,allj=u
  if p==q and nb[p]<2:continue
  for n in range(1,5):
   for x in range(max(0,2*n+1-c,n*alli),n+1):
    for y in range(max(0,2*n+1-d,n*allj),n+1-x):
     r=n-x-y
     z=Counter()
     for T,nbr,values in [(t,q,(1,n,x,r)),(u,p,(1,n,y,r))]:
      for k,v in zip(('Cnt','Load','Priv','Cent'),values):z[T,k]-=v
      z[T,'cand',nbr]+=1
     add(dict(z),comb(n,2))
     # Reserve at most one real marking per edge (because no triple at the root repeats).
     marks=[]
     if p==q==0:
      if r:marks.append(('FF0','FF0'))
      if x:marks.append(('FF+','FF-'))
      if y:marks.append(('FF-','FF+'))
     if p==0 and q==1 and y:marks.append(('FP','PF'))
     for v,w in marks:
      zz=z.copy();zz[t,v]-=1;zz[u,w]-=1;add(dict(zz),comb(n,2))
  z=Counter()
  for T,nbr in [(t,q),(u,p)]:z[T,'pair']-=1;z[T,'cand',nbr]+=1
  add(dict(z))
  if p==q==0:
   z[t,'markedpair']-=1;z[u,'markedpair']-=1;add(dict(z))
 return Z,cost,equal,le,nverts
