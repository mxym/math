import itertools as it,sys
from math import comb
from collections import Counter

m=23
def b2(z):return z*(z-1)//2
L=lambda w:b2(w)-max(0,w-6)
def hs(s,cut):
 for h1,h2,h5 in it.product(range(cut//3+1),range(cut+1),range(cut+1)):
  h4=5*m-3*s+2*h1+h2-2*h5;h3=s-h1-h2-h4-h5
  if min(h3,h4)>=0 and 3*h1+h2+h5==cut:yield(h1,h2,h3,h4,h5)
def loc(e,s,H):
 O=s-26
 for h1,h2,h5 in it.product(range(H[0]+1),range(H[1]+1),([H[4]]if not e else range(min(1,H[4])+1))):
  for h4 in range(min(H[3],12)+1):
   for h3 in range(min(H[2],12-h4-h1-h2-h5)+1):
    h=(h1,h2,h3,h4,h5);c=sum(h);S=sum((i+1)*x for i,x in enumerate(h));nvals=tuple(i+1 for i,v in enumerate(h)for _ in range(v))
    if not 2<=c<=12-e:continue
    for b in range(13-e-c):
     g=12-e-c-b;a,r=divmod(S+b,3)
     if r or a<1 or b>a or 3*a>L(b+c)or 3*a-2*b>L(c)or g>49-s:continue
     if not e and a<s-27:continue
     if e and (a==1 and s-c<36 or a==2 and s-c<34 or a in (3,4) and s-c<23-a+12):continue
     # When k=12 is not retained, alternatives k<=11 cap18; so the last test only concerns m-a>=19.
     dlow=3 if s<=37 else 2
     R=s-(12-e-g)-2*a
     if any(R<dlow*f+(dlow-2)*j-b2(f+j)for f in range(e+g+1)for j in range(b+1)):continue
     if e and (38-s)<(b==0):continue
     x=[max(0,2*n+1-c,n-a+b)for n in nvals];fl=sorted(max(0,2*n+2-c-xi)for n,xi in zip(nvals,x)if 2*n+2-c<=min(n,b));nfl=2*max(0,c-6)
     if any(xi>min(n,b)for n,xi in zip(nvals,x))or len(fl)<nfl or sum(x)+sum(fl[:nfl])>2*b:continue
     yield a,b,c,g,h
from math import comb
from itertools import combinations_with_replacement as CW
from collections import Counter
def model(s,Q,H,pool):
 A,B,C,G,hq=Q;nb=[C,B,G];W=s-C-2*A-B
 assert W>=0
 Z=[];cost=[];equal={'count':12,'a':92-A,'b':46-B,'c':2*s-C,'F':C,'P':B,'sum_n':3*A-B,'sum_x':2*B,'sum_y':2*(A-B)}
 for k in range(1,6):
  equal['qload',k]=hq[k-1];equal['allload',k]=2*H[k-1]-hq[k-1]
 le={'blind':38-s};types=set()
 def add(z,p=0):Z.append(z);cost.append(p)
 def make(n,x,y,r):
  return [1,n,x,r]
 for a,b,c,g,h in pool:
  for role in range(3):
   if not nb[role]:continue
   T=role,c,a==b
   for n in (range(1,6) if role==0 else [0]):
    if n and (not hq[n-1] or not h[n-1]):continue
    if h[4] and n!=5:continue
    for x in range(max(0,2*n+1-C,n-A+B) if n else 0,min(B,n)+1):
     for y in range(max(0,2*n+1-c,n-a+b) if n else 0,min(b,n-x)+1):
      if (not n and role==1 and not b) or (role==2 and not g):continue
      r=n-x-y;d=(c-1-2*n+y if n else c-2 if role==1 else c)
      if not 0<=d<=W:continue
      z={'count':1,'a':a,'b':b,'c':c,'F':int(role==0),'P':int(role==1),'sum_n':n,'sum_x':x,'sum_y':y,'blind':int(b==0)}
      if n:z['qload',n]=1
      for k in range(1,6):z['allload',k]=h[k-1]
      for k in range(1,5):
       z[T,'socket',k]=h[k-1]-int(n==k)
      for K,v in zip(('Cnt','Load','Priv','Cent'),[c-int(role==0),3*a-b-n,2*b-y,a-b-r]):z[T,K]=v
      # Marked edge incidences: FF0 is central at both ends; FF+ is private
      # at this end and FF- is central. FP/ PF uses the private P side.
      for K,v in zip(('FF0','FF+','FF-','FP','PF','pair','markedpair'),[x,y,2*r,x,2*(role==1),b-int(role==1),y]):z[T,K]=v
      for dest in range(3):
       z[T,'cand',dest]=-(nb[dest]-int(role==dest));le[T,'cand',dest]=0
      # Every non-root block at this tip can hit at most one incident marked pair
      # from any one old q-block. Classes 0/1/2/3 correspond x,y,r and a P-block.
      kq=n if role==0 else int(role==1)
      groups=(x,y,r,0) if role==0 else (0,0,0,int(role==1))
      pn=b-(y if role==0 else int(role==1));cn=a-kq-pn
      for mask in range(1,16):
       number=sum(v for h,v in enumerate(groups)if (mask>>h)&1)
       bound=min(number,2)*pn+min(number,3)*cn
       z[T,'mass',mask]=-bound;le[T,'mass',mask]=0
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
   if H[n-1] <= hq[n-1]:continue
   for x in range(max(0,2*n+1-c,n*alli),n+1):
    for y in range(max(0,2*n+1-d,n*allj),n+1-x):
     r=n-x-y
     z=Counter()
     for T,nbr,values in [(t,q,(1,n,x,r)),(u,p,(1,n,y,r))]:
      for k,v in zip(('Cnt','Load','Priv','Cent'),values):z[T,k]-=v
      z[T,'cand',nbr]+=1;z[T,'socket',n]-=1
     if x>=2*n+1-c+int(p==0) and y>=2*n+1-d+int(q==0):add(dict(z),comb(n,2))
     # Reserve at most one real marking per edge (because no triple at the root repeats).
     marks=[]
     if p==q==0:
      if r:marks.append(('FF0','FF0'))
      if x:marks.append(('FF+','FF-'))
      if y:marks.append(('FF-','FF+'))
     if p==0 and q==1 and y:marks.append(('FP','PF'))
     for v,w in marks:
      zz=z.copy();zz[t,v]-=1;zz[u,w]-=1
      togroup={'FF0':0,'FP':0,'FF+':1,'FF-':2,'PF':3}
      for X,k in [(t,togroup[v]),(u,togroup[w])]:
       for mask in range(1,16):
        if (mask>>k)&1:zz[X,'mass',mask]+=n-1
      add(dict(zz),comb(n,2))
  z=Counter()
  for T,nbr in [(t,q),(u,p)]:z[T,'pair']-=1;z[T,'cand',nbr]+=1
  add(dict(z))
  if p==q==0:
   z[t,'markedpair']-=1;z[u,'markedpair']-=1;add(dict(z))
 return Z,cost,equal,le,nverts

