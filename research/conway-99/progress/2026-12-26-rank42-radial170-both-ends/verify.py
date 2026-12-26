from itertools import combinations,product
from collections import Counter
import json
lines=[(1,i)for i in range(7)]+[(0,1)]
cells=list(product(range(7),repeat=2));u=19
n17=[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]
n16=[(1,4,3,3,4,1),(2,3,3,3,3,2)]
def forms(v,c):return (v[0]*c[0]+v[1]*c[1])%7
def opts(t,h,k):
 mom=(t[0]**2+t[1]**2)%7;out=set()
 for n in h:
  for s in range(1,7):
   b=[k]+[0]*6
   for i,x in enumerate(n,1):b[i*s%7]=x
   if sum(i*i*x for i,x in enumerate(b))%7==mom:out.add(tuple(b))
 return sorted(out)
ww={(j,k):opts(t,n16 if k==3 else n17,k)for j,t in enumerate(lines)for k in [2,3]}

from functools import cache
def radial(t,r):
 T=[p for p in cells if sum(x*x for x in p)%7==t and p<tuple(-x%7 for x in p)]
 p=next(p for p in cells if sum(x*x for x in p)%7==r)
 return tuple(sum(min(forms(q,p),(-forms(q,p))%7)==j for q in T)for j in range(4))
rs=[1,2,3,4,5,6];cost=[8,16,10,18,12,6]
deck={(t,r):radial(t,r)for r in rs for t in [1,6]}
@cache
def weight(u,t,w):
 if w==16 or w==17:
  v=next(p for p in cells if sum(i*i for i in p)%7==t);l=opts(v,n16 if w==16 else n17,0)
  return sorted({(u-w,z[1]+z[6],z[2]+z[5],z[3]+z[4])for z in l})
 return [(u-w,x,y,w-x-y)for x in range(w+1)for y in range(w+1-x)if (x+4*y+2*(w-x-y))%7==t]
def two(u,t,nums):
 H=tuple(sum(n*deck[t,r][j]for r,n in zip(rs,nums))for j in range(4))
 if H[0]>4*(u-16):return False
 @cache
 def go(k,cap,mn):
  if k==0:return not any(cap)
  if cap[0]>k*(u-mn):return False
  for w in range(mn,u+1):
   for h in weight(u,t,w):
    if all(x<=y for x,y in zip(h,cap)):
     cc=tuple(y-x for x,y in zip(h,cap))
     if go(k-1,cc,w):return True
  return False
 return go(4,H,16)
PR=[p for p in cells if p<tuple(-x%7 for x in p)]
def partitions(n,cap,pc=4):
 if pc==0:
  if not n:yield ()
 else:
  for k in range(min(n,cap)+1):yield from ((k,)+v for v in partitions(n-k,cap,pc-1))
def uns(u,rad):
 C=[[p for p in PR if sum(x*x for x in p)%7==k]for k in rs];S=[(c,list(partitions(n,u-16)))for c,n in zip(C,rad)if n]
 opts0={}
 for t in lines:
  mom=sum(x*x for x in t)%7
  for w in [16,17]:
   h=opts(t,n16 if w==16 else n17,u-w)
   opts0[t,w]={(u-w,z[1]+z[6],z[2]+z[5],z[3]+z[4])for z in h}
 for a in product(*[ls for c,ls in S]):
  f=[(p,m)for (c,ls),ms in zip(S,a)for p,m in zip(c,ms)if m]
  if sum(p[0]**2*m for p,m in f)%7!=1 or sum(p[1]**2*m for p,m in f)%7!=1 or sum(p[0]*p[1]*m for p,m in f)%7:continue
  for t in lines:
   H=[0]*4
   for p,m in f:
    v=forms(t,p);H[min(v,(-v)%7)]+=m
   w=u-H[0]
   if w<16 or w in [16,17]and tuple(H)not in opts0[t,w]:break
  else:yield f

import gzip,base64
U0=list(PR)
def norm(p):return sum(x*x for x in p)%7
def canon(p):return min(p,tuple(-x%7 for x in p))
rot=[]
for a,b in cells:
 if (a*a+b*b)%7!=1:continue
 for e in [-1,1]:
  rot.append([PR.index(canon(((a*x-e*b*y)%7,(b*x+e*a*y)%7)))for x,y in PR])
@cache
def vec(i,u,c):
 if i==6:return [()]if u==0 and c==0 else []
 return [(k,)+q for k in range(min(u,c//cost[i])+1)for q in vec(i+1,u-k,c-k*cost[i])]

import numpy as np, math,time
from itertools import product,combinations
from collections import defaultdict
# All 24 unsigned slots; comp21+ primitive shape
NC=np.array(PR,dtype=np.int16)
def rotindex(v,pm):return tuple(v[j]for j in pm)
Ms=np.array([[(x*x-y*y)%7,(x*y)%7]for x,y in PR],np.int32)
ls=np.array(lines,dtype=np.int16)
JH=np.array([[1,32,1024,0][min((x*tx+y*ty)%7,(-x*tx-y*ty)%7)]for x,y in PR for tx,ty in lines],np.int64).reshape(24,8)
# cubic etc action on norm shell configurations.
Csets=[[j for j,p in enumerate(PR)if norm(p)==r]for r in rs]
@cache
def blk(i,r,cap,canon):
 inds=Csets[i];z=list(partitions(r,cap));z=[tuple(v)for v in z]
 if canon:
  a=[tuple(inds.index(pm[j])for j in inds)for pm in rot]
  z=[v for v in z if min(rotindex(v,pm)for pm in a)==v]
 Z=np.zeros((len(z),24),np.int16);Z[:,inds]=z
 return Z
def cross(A):
 n=math.prod(len(x)for x in A);X=np.arange(n);Q=np.zeros((n,24),dtype=np.int16)
 for b in A:Q+=b[X%len(b)];X//=len(b)
 return Q
def masks(u):
 ms=[]
 for t in lines:
  mom=norm(t);ok=np.zeros(32768,dtype=bool)
  for w in range(16,u+1):
   for k0,k1,k2,k3 in weight(u,mom,w):ok[k0+32*k1+1024*k2]=1
  ms.append(ok)
 return ms
def solve170(u,rad,ms,seen,raw):
 non=[i for i in range(6)if rad[i]];big=max(non,key=lambda j:len(blk(j,rad[j],u-16,False)))
 bl=[blk(i,rad[i],u-16,i==big)for i in non];g=[[],[]]
 for z in sorted(bl,key=len,reverse=True):g[math.prod(map(len,g[0]))>math.prod(map(len,g[1]))].append(z)
 X,Y=map(cross,g);M1=X@Ms%7;M2=(-Y@Ms)%7;HC=X@JH;HD=Y@JH
 targ=np.array([0,0]); # trace=2 and equal diagonal force diagonal 1
 for v in set(map(tuple,M1)):
  ii=np.flatnonzero(np.all(M1==v,axis=1));jj=np.flatnonzero(np.all(M2==v,axis=1))
  if not len(jj):continue
  # combine all moment-matched pairs in batches, testing lower weights first
  for start in range(0,len(ii),max(1,100000//len(jj))):
   ids=ii[start:start+max(1,100000//len(jj))]
   a,b=np.repeat(ids,len(jj)),np.tile(jj,len(ids))
   for t in range(8):
    keep=ms[t][HC[a,t]+HD[b,t]];a,b=a[keep],b[keep]
    if not len(a):break
   for v0 in X[a]+Y[b]:
    v=tuple(map(int,v0))
    if v in seen:continue
    orb={rotindex(v,pm)for pm in rot};seen.update(orb);raw.append(min(orb))

def unor(u):
 H=[];seen=set();ms=masks(u)
 for rad in vec(0,u,170):
  if sum(k*r for k,r in zip(rad,rs))%7!=2:continue
  if two(u,1,rad)and two(u,6,rad):solve170(u,rad,ms,seen,H)
 return H
def orient(H,tab):
    def code(n):return sum(x*32**i for i,x in enumerate(n))
    def codes(items):
        out=set()
        for n in items:
            for s in range(1,7):
                v=[0]*6
                for i,a in enumerate(n,1):v[s*i%7-1]=a
                out.add(code(v))
        return np.array(sorted(out), dtype=np.int64)
    permits={16:codes(n16),17:codes(n17)}
    excludes={int(w):codes([tuple(map(int,n.split(',')))for n in ls])for w,ls in tab.items()}
    signed0=0;keep=[]
    for hi,h in enumerate(H):
        f=[(p,n)for p,n in zip(PR,h)if n];V=np.array([p for p,n in f],dtype=np.int64)
        n=np.array([n for p,n in f],dtype=np.int64);total=int(np.prod(n+1))
        d=np.arange(total,dtype=np.int64);R=np.empty((total,len(f)),dtype=np.int8)
        for j,(_,t)in enumerate(f):R[:,j]=d%(t+1);d//=t+1
        R=R[np.all((R@(2*V)-n@V)%7==0,axis=1)]
        ts=sorted([(int(n[V@t%7!=0].sum()),tuple(V@t%7)) for t in lines])
        def test(R,w,col,lib,neg):
            if not len(R)or w not in lib:return R
            vec=np.array([32**(int(j)-1)if j else 0 for j in col],dtype=np.int64)
            ant=np.array([32**(6-int(j))if j else 0 for j in col],dtype=np.int64)
            yes=np.isin(R@(vec-ant)+n@ant,lib[w])
            return R[~yes if neg else yes]
        for w,col in ts:R=test(R,w,col,permits,False)
        signed0+=len(R)
        for w,col in ts:R=test(R,w,col,excludes,True)
        for row in R:
            z=[0]*49
            for (p,nn),v in zip(f,row):
                z[cells.index(p)]=int(v)
                z[cells.index(tuple(-x%7 for x in p))]=nn-int(v)
            keep.append(tuple(z))
    rot49=[[cells.index(((a*x-e*b*y)%7,(b*x+e*a*y)%7))for x,y in cells]for a,b in cells if (a*a+b*b)%7==1 for e in [-1,1]]
    zz=sorted({min(tuple(z[j] for j in pm)for pm in rot49)for z in keep})
    pass
    print('signed before scalar 18..22',signed0,'after',len(keep),'O2 classes',len(zz),flush=True)
    return [[(i//7,i%7,n)for i,n in enumerate(z)if n]for z in zz]

import base64,gzip
def run(tab,proof):
 dec=lambda v:json.loads(gzip.decompress(base64.b64decode(v)))
 for k,expect in [(20,128),(28,6)]:
  hs=unor(k);assert len(hs)==expect
  boards=orient(hs,tab);assert len(boards)==(6 if k==20 else 10)
  prices=dec(proof[str(k)])
  for i,board in enumerate(boards):
   if str(i) in prices:maskproof(board,prices[str(i)])
   elif i==7 and k==28:maskproof(board,0,True)
   elif i==9 and k==28:maskproof(board,dec(proof['aug9']),True)
   else:raise ValueError('missing branch')
 print('PASS N412 radial C170: u20 and u28 both impossible')

from pathlib import Path
import importlib.util,sys
def main():
 root=Path(__file__).resolve().parent
 prev=root.parent/'2026-12-26-rank42-price156-excluded'
 if len(sys.argv)>1:prev=Path(sys.argv[1]).resolve()
 sys.path.insert(0,str(prev))
 spec=importlib.util.spec_from_file_location('prior156',prev/'verify.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 global maskproof
 maskproof=m.maskproof
 m.scverify()
 run(m.db()['scalar'],json.loads((root/'prices.json').read_text()))
if __name__=='__main__':main()
