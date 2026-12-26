from pathlib import Path
import sys,itertools as I,numpy as np
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR.parent/'2026-12-26-rank42-price156-excluded'))
from scalar import db,scverify,val

from itertools import product
from functools import cache
from collections import Counter
P=sorted([(x,y)for x in range(-5,6)for y in range(-5,6)if (x,y)>(0,0) and max(abs(x),abs(y))<=4 and 4<=x*x+y*y<=26],key=lambda q:(-(q[0]*q[0]+q[1]*q[1]),q))
@cache
def bins(i,u,x,y,xy):
 if u<=0 or i==len(P):return int(u==x==y==xy==0)
 if min(x,y)<0 or not 4*u<=x+y<=u*(P[i][0]**2+P[i][1]**2):return 0
 if xy*xy>x*y:return 0
 a,b=P[i];return sum(bins(i+1,u-n,x-a*a*n,y-b*b*n,xy-a*b*n)for n in range(min(u,x//(a*a)if a else 99,y//(b*b)if b else 99)+1))

import json,base64,gzip,time
def walk(i,u,x,y,xy,h):
 if not bins(i,u,x,y,xy):return
 if not u:
  yield h
  return
 a,b=P[i]
 for n in range(min(u,x//(a*a)if a else 99,y//(b*b)if b else 99)+1):
  yield from walk(i+1,u-n,x-a*a*n,y-b*b*n,xy-a*b*n,h+([(a,b,n)]if n else []))
def unsigned_canon(z):
 return min(tuple(sorted((*( (y*e,x*f)if sw else(x*e,y*f)),n)if (((y*e,x*f)if sw else(x*e,y*f))>(0,0)) else(*( (-y*e,-x*f)if sw else(-x*e,-y*f)),n) for x,y,n in z))for e in [-1,1]for f in [-1,1]for sw in [0,1])
n16=[(1,4,3,3,4,1),(2,3,3,3,3,2)]
n17=[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]
pat={w:{tuple(n[j*k%7-1]+n[(-j*k)%7-1] for j in range(1,4))for k in range(1,7) for n in hh}for w,hh in [(16,n16),(17,n17)]}
def test(h):
 for a,b in [(1,0),(0,1),(1,1)]:
  odd=sum(n for x,y,n in h if (x*a+y*b)%2)
  if odd<8 or odd%4:return 0
 for a,b in [(1,k)for k in range(7)]+[(0,1)]:
  c=[0]*4
  for x,y,n in h:
   p=(x*a+y*b)%7;c[min(p,-p%7)]+=n
  w=sum(c[1:])
  if w<16 or (w in pat and tuple(c[1:])not in pat[w]):return 0
 return 1
def code(n):return sum(int(x)*32**i for i,x in enumerate(n))
def codes(h):
 out=set()
 for n in h:
  for s in range(1,7):
   a=[0]*6
   for i,v in enumerate(n,1):a[(s*i)%7-1]=v
   out.add(code(a))
 return np.array(sorted(out),dtype=np.int64)
yes={16:codes(n16),17:codes(n17)}
bad={int(w):codes([tuple(map(int,n.split(',')))for n in t])for w,t in db()['scalar'].items()}
def canon(h):
 return min(tuple(sorted(((y*e,x*f,n)if sw else(x*e,y*f,n))for x,y,n in h))for e in [-1,1]for f in [-1,1]for sw in [0,1])
def sign(h):
 V=np.array([x[:2]for x in h],int);N=np.array([x[2]for x in h],int)
 q=np.arange(np.prod(N+1));O=[]
 for n in N:O.append(q%(n+1));q//=n+1
 Q=np.array(O).T;Q=Q[np.all((2*Q-N)@V==0,axis=1)]
 old=len(Q)
 for a,b in [(1,k)for k in range(7)]+[(0,1)]:
  c=(V@np.array([a,b]))%7
  w=int(N[c!=0].sum())
  if w not in yes and w not in bad:continue
  x=np.array([32**(int(v)-1)if v else 0 for v in c]);y=np.array([32**(6-int(v))if v else 0 for v in c])
  code=Q@(x-y)+N@y;Q=Q[np.isin(code,yes[w]) if w in yes else ~np.isin(code,bad[w])]
 out=set()
 for row in Q:
  f=[]
  for (x,y,n),j in zip(h,row):
   if j:f.append((x,y,int(j)))
   if n>j:f.append((-x,-y,int(n-j)))
  out.add(canon(f))
 return old,len(Q),out
def hist():
 V=[(i,j)for i in [-1,1]for j in [-2,-1,1,2]]
 R=set()
 for m in range(21):
  n=20-m;s=10
  for r in range(11):
   if (2*m-20)+2*(2*r-10):continue
   mags=[m,n,r,10-r];dirs=[(1,1),(1,-1),(1,2),(1,-2)]
   for pp in I.product(*[range(x+1)for x in mags]):
    if sum(pp)!=15 or sum((2*p-n)*v[1]for p,n,v in zip(pp,mags,dirs)):continue
    U={}
    for p,n,v in zip(pp,mags,dirs):U[v]=p;U[(-v[0],-v[1])]=n-p
    orb=[tuple(U.get((a*i,b*j),0)for i,j in V)for a in [-1,1]for b in [-1,1]]
    R.add(min(orb))
 return [(np.array([v for v,n in zip(V,p)if n],int),np.array([n for n in p if n],int))for p in sorted(R)]
def mat(V,N):
 k=len(N);tot=int(np.prod(N+1));ix=np.arange(tot);Q=np.empty((k,tot),np.int16)
 for j,n in enumerate(N):Q[j]=ix%(n+1);ix//=n+1
 vv=V.T@Q;d=Q.sum(0);K=np.full(len(d),-1,int)
 for j,(v1,v2) in enumerate([(0,0),*V]):
  x=(vv[0]==-4*v1)&(vv[1]==-4*v2)
  if j:x&=(Q[j-1]<N[j-1])
  K[x]=j
 ok=(K>=0)&(d<=14);Q,K,d=Q[:,ok],K[ok],d[ok]
 if len(set(K))<k+1:return None
 E=[];r=[]
 def add(x,t):E.append(np.asarray(x,np.int16));r.append(int(t))
 for a,n in enumerate([99-int(N.sum()),*N]):add(K==a,n)
 for j in range(k):add(Q[j],14*N[j])
 for i,j in I.combinations(range(k),2):add((K==i+1)*Q[j]-(K==j+1)*Q[i],0)
 for i in range(k):
  for j in range(i+1):
   if i==j:add(Q[i]*(Q[i]-1)+(K==i+1)*Q[i],2*N[i]*(N[i]-1))
   else:add(Q[i]*Q[j]+(K==i+1)*Q[j],2*N[i]*N[j])
 return np.array(E),np.array(r),K,d

def check(V,N,p):
 d=mat(V,N)
 if d is None:assert p is None;return 0
 E,r,K,dd=d;assert p is not None;val(E,r,p);return 1
def main():
 scverify()
 S=set();heads=[]
 for u in range(20,31):
  count=0
  for h in walk(0,u,60,60,0,[]):
   count+=1
   if test(h):S.add(unsigned_canon(h))
  heads.append(count)
 assert heads==[19518,10384,5158,2170,947,338,117,38,12,2,1]
 print('complete unsigned counts',heads,'orbits after scalar/parity cuts',len(S),flush=True)
 B=set();nn=mm=0
 for h in sorted(S):
  a,b,s=sign(h);nn+=a;mm+=b;B.update(s)
 assert (len(S),nn,mm,len(B))==(57,8023,2641,852)
 rec=json.loads((DIR/'prices.json').read_text())
 dec=lambda s:json.loads(gzip.decompress(base64.b64decode(s)))
 p=dec(rec['3060']);n3060=0
 for i,(V,N)in enumerate(hist()):n3060+=check(V,N,p.pop(str(i),None))
 assert not p
 print('diag(30,60): complete',len(hist()),'strict',n3060,flush=True)
 P={}
 for z in rec['6060']:
  q=dec(z);assert not P.keys()&q.keys();P.update(q)
 c=0;t=0
 for i,row in enumerate(sorted(B)):
  V=np.array([z[:2]for z in row],int);N=np.array([z[2]for z in row],int)
  assert np.all(N@V==0)and np.array_equal(V.T@(N[:,None]*V),60*np.eye(2,dtype=int))
  t+=check(V,N,P.pop(str(i),None));c+=1
 assert not P and (c,t)==(852,830) and n3060==24
 print('diag(60,60): 57 unsigned -> 8023 neutral signs -> 2641 scalar-compatible -> 852 orbits -> 22 local empty, 830 strict',flush=True)
 print('PASS actual E240 rank-two excluded: real rank two implies E>=296 in the selected face')
if __name__=='__main__':main()
