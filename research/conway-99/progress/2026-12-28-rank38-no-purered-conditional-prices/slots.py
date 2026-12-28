"""Pure-integer finite contact, nonedge-bin, and edge-profile atlas."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations as CM
CK=lambda n:n*(n-1)//2
ind=[];gr={};defn={};pi=[];ns=[];ee=[];dd=[]
def add(group,info):j=len(ind);ind.append((group,info));gr.setdefault(group,[]).append(j);defn[j]=info;return j
# j,q,same, l=number of missing physical edges across agreement (only mixed sign pairs); ne=0/1 for opposite sites being nonadjacent.
def tp(j,q,same,miss,ne,ss,oo,mix,co,ag,nb,squ):
  info=dict(j=j,q=q,same=same,l=miss,ne=ne,ss=ss,oo=oo,m=mix,co=co,h=ag+q,nn=nb,ed=oo-nb,sq=squ)
  pi.append(add('types',info))
for q in (0,1,2):tp(0,q,0,0,0,0,2*(q==2),q*q,0,q,0,0)
tp(1,0,0,0,0,0,0,0,0,1,0,0)
tp(1,1,1,0,0,1,0,2,0,2,0,0)
for m0 in (0,1):tp(1,1,0,m0,0,0,1,2,0,2,m0,0)
for m0 in (0,1):tp(1,2,1,m0,0,1,3,6,1-m0,3,m0,0)
tp(2,0,1,0,0,1,0,0,0,2,0,0)
for m0 in (0,1):tp(2,0,0,m0,0,0,1,0,0,2,m0,0)
for m0 in (0,1):tp(2,1,1,m0,0,1,2,3,1-m0,3,m0,0)
for m0 in (0,1,2):
 for ne in ((0,) if m0 else (0,1)):tp(2,2,1,m0,ne,2,5,8,4-2*m0,4,m0+ne,int(m0==0))
tp(4,0,1,0,0,2,4,0,4,4,0,1)
for s in range(6):
 for a in range(min(2,6-s)):
  for ab in range(a,min(2,6-s)):
   for t in range(3):
    n=a+ab+s
    if n+t<=42:ns.append(add('slot',(s,a,ab,t,n)))
for k in range(43):dd.append(add('vertex',k))
tix=add('T',0)
def edgegen():
 from itertools import combinations_with_replacement
 # For each edge the 12 square labels; each passing line uses 2 or 3, no pair of labels repeated.
 # Form counts of labels occurring 0..5 times, up to individual-line partner constraints.
 def part(h,n,c):
  if h==5:yield tuple(c+[n]);return
  for u in range(n+1):yield from part(h+1,n-u,c+[u])
 for ns in part(0,12,[]):
  s=sum(k*v for k,v in enumerate(ns)); by=sum(CK(k)*v for k,v in enumerate(ns)); m=12-ns[0]
  for r in range((s+2)//3,min(20,s//2)+1):
   x=3*r-s
   if not 0<=x<=r or by>CK(r) or 3*r-2*x>CK(m):continue
   if x>12-ns[5] or 3*r-2*x>CK(m)-max(0,m-6):continue
   if any(k>m-1 and v for k,v in enumerate(ns[1:],1)):continue
   if 3*(r-x)>sum(v*min(k,m-1-k)for k,v in enumerate(ns)if k and v):continue
   if sum(k*v*(5-k) for k,v in enumerate(ns))<max(0,9-r)*x+max(0,13-r)*(r-x):continue
   yield (r,x,ns,by)
for z in edgegen():ee.append(add('edge',z))

from itertools import combinations
def price(w):
 # A sourcewise valid inequality is a nonnegative physical row plus a sum of equalities.
 ge={'U','bad13','g230','g123','e123','F3','g228','pureQ0','axis22','J230','physicalExtraCap','physicalBlind'}
 eq={'red0gone','bluegone','redsinglefull','b4','sumF','sumA','ss','couple','bothSquare','sumE','eVal',*['Q'+str(k)for k in range(6)]}
 assert set(w)<=ge|eq and all(w.get(k,0)>=0 for k in ge)
 def scalar(vals):return sum(w.get(k,0)*v for k,v in vals.items())
 def bind(z):
  j,q,sm,l,nn=[z[i]for i in ['j','q','same','l','ne']]
  blind=(l if(j,q)in [(1,2),(2,1)]else 2*l if (j,q)==(2,2) else 0)
  return scalar(dict(red0gone=int(j==2 and q==0 and sm),bluegone=int(j==1 and sm),redsinglefull=int(j==2 and q==1 and l!=0),bad13=(3-l if (j,q)==(1,2) else 2-l if (j,q)==(2,1) else 4-l+1-nn if (j,q)==(2,2) else 0),g230=-int(j==2)*z['ss'],b4=int(j==4),ss=-z['ss'],couple=-z['co'],bothSquare=-2*z['sq'],physicalExtraCap=z['co'],physicalBlind=blind,g123=-int(j==2 and q==1)-2*int(j==2 and q==2 and not nn),e123=-2*int(j==2 and q==2 and not nn),F3=-int(j==2 and q==2 and nn),g228=-int(j==1 and z['ss']!=0),J230=-l*int(j==2 and q>0),pureQ0=-int(j==2 and q==0 and sm)))
 def nind(z):
  s,a,b,t,n=z
  return scalar(dict(sumF=s,sumA=a+b,ss=CK(n),couple=CK(s+a)+CK(s+b),bothSquare=CK(s),**{'Q'+str(k):-2*int(s==k)for k in range(6)}))
 def eind(z):
  r,x,nn,by=z
  costs=[k for k in range(5)for _ in range(nn[k])]
  assert len(costs)>=x
  return scalar(dict(bad13=-max(0,r-13),sumE=1,eVal=r,physicalExtraCap=-by-sum(costs[:x]),physicalBlind=-max(0,8*r-144,int(r==18)),**{'Q'+str(k):nn[k]for k in range(6)}))
 m={str(j):max(bind(defn[i])for i in pi if defn[i]['j']==j) for j in (0,1,2,4)}
 m['edge']=max(eind(defn[i])for i in ee);m['slot']=max(nind(defn[i])for i in ns);m['T']=max(0,w.get('g230',0)-w.get('axis22',0))
 # Actual physical 221 row in symbolic units, at integer precision.
 coeff={'o':-693*w.get('sumE',0)+693*m['edge']+4158*m['slot'],
        'D':-40*w.get('sumF',0)-16*w.get('sumA',0)-32*w.get('eVal',0)+8*w.get('pureQ0',0),
        'N':w.get('g123',0),'E':w.get('e123',0),'F':3*w.get('F3',0),'U':w.get('g228',0)+w.get('U',0),
        'J':F(-7,4)*w.get('axis22',0)+w.get('J230',0),'L22':33*w.get('axis22',0),'V':m['T']+w.get('g230',0)}
 for j in (0,1,2,4):coeff['b'+str(j)]=m[str(j)]-(w.get('b4',0) if j==4 else 0)
 return coeff
# Conservatively round only in the relaxing direction. Every symbolic quantity is nonnegative.
# Omit sub-unit angular residual using C(259,2), then divide by D coefficient.
import math
def stable(c,name):
 m=-c.pop('D');saved=m
 for k in ('b0','b1','b2','b4'):
  if abs(c[k])<100:
   u=c.pop(k)
   if u>0:c['o']+=u*33411
 keys=['o','N','E','F','U','J','L22','V','b0','b1','b2','b4']
 # scale 10^4 keeps plenty of strict margin
 m=F(1000000,m)
 c={k:math.ceil(v*m) for k,v in c.items()};c['D']=-1000000
 return c



