# Python 3 + NumPy/SciPy. HiGHS proposes duals only; int64 products certify each one.
import itertools as I, numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
fcs=[a for a in I.permutations(range(4)) if all(a[a[i]]!=i for i in range(4))]
ps=list(I.permutations(range(4)))
z=range(24)
def cube(it,jv,g):
 s=[1,2,3,0];t=fcs[it];J=ps[jv];k=[J[x] for x in fcs[g]];N=[0]*24
 def edge(x,y):N[x]|=1<<y;N[y]|=1<<x
 for r in [0,8,16]:
  for i in range(4):
   for e in range(4):
    if i!=e:edge(r+i,r+4+e)
 for a,b,P,M in [(0,8,range(4),s),(0,16,range(4),t),(8,16,J,k)]:
  for k in range(4):edge(a+k,b+P[k]);edge(a+4+k,b+4+M[k])
 return N
def bit(m,i):return m>>i&1
pop=int.bit_count
def bits(x):
 while x:
  a=x&-x;yield a.bit_length()-1;x-=a

from functools import lru_cache
from scipy.optimize import linprog
import sys, json, time
def universe(N,p,q):
 pairs=list(I.combinations(z,2));d=[2-bit(N[x],y)-pop(N[x]&N[y]) for x,y in pairs];ban=[sum(1<<y for y in z if y!=x and 2-bit(N[x],y)==pop(N[x]&N[y])) for x in z]
 blocks=[[] for _ in range(5)]
 for a in range(256):
  ap=pop(a&15);am=pop(a>>4)
  if max(ap,am)<=2:blocks[2+ap-am].append((a,ap,am))
 cells=[]
 for v in blocks:
  for (a,ap,am),(b,bp,bm),(c,cp,cm) in I.product(v,repeat=3):
   if max(ap+bm,ap+cm,bp+cm)>2:continue
   m=a+(b<<8)+(c<<16)
   if any((m&ban[x]) for x in bits(m)) or any(pop(m&N[x])>2-bit(m,x) for x in z):continue
   for neg in (0,1):
    alpha=bit(m,p);beta=bit(m,q)
    if alpha+beta and not neg:continue
    xp=2-alpha-pop(m&N[p]); xq=2-beta-pop(m&N[q])
    forced=max(xp,xq,xp+xq-min(1,2-pop(N[p]&N[q])))
    cells.append((m,neg,6+alpha+beta-4*neg,forced,14-pop(m)))
 U=np.array([[1]+[(m>>x)&1 for x in z]+[bit(m,x)*bit(m,y) for x,y in pairs]+[n]+[n*bit(m,x) for x in z] for m,n,_,_,_ in cells],dtype=np.int64)
 C=np.array(cells,dtype=np.int64).T;rhs0=[75]+[9]*24+d;return C,U,C[:,0],rhs0
def sub(C,U,N,p,q,S,r0):
 m,neg,total,forced,maxcap=C
 xS=U[:,1:25]@np.array([bit(S,x)for x in z],dtype=np.int64);dn=total-xS
 mask=(dn>=forced)&(dn<=maxcap);R=[6+bit(N[i],p)+bit(N[i],q)-4*bit(S,i)+4*(i in (p,q))-pop(N[i]&S)for i in z];fn=sum(1<<i for i,x in enumerate(R)if x==0);fp=sum(1<<i for i,x in enumerate(R)if x==9)
 mask &= ((neg==0)|((m&fn)==0))&((neg==1)|((m&fp)==0))
 return U[mask],np.array(r0+[35-pop(S)]+R,dtype=np.int64)
def exact(U,r):
 M=csc_matrix(U);res=linprog(r,A_ub=-M,b_ub=np.zeros(M.shape[0]),bounds=(-1,1),method='highs',options={'threads':1})
 if not res.success:return 0,None
 y=np.rint(res.x*1000000).astype(np.int64);y[0]-=min(0,int(np.min(U@y)));margin=-(r@y)
 if margin<=0:return 0,None
 assert min(U@y)>=0;return margin,y

def extend(N,T,p,q,S,ms,Lroots):
 base=len(N);N=list(N);S2=S
 for i,m in enumerate(Lroots,base):
  for x in bits(m):N[x]|=1<<i
  N.append(m);S2|=1<<i
 v=len(N);rr=range(v);pa=list(I.combinations(rr,2));d=[2-bit(N[x],y)-pop(N[x]&N[y])for x,y in pa]
 if min(d)<0:return None,None
 forb=[sum(1<<y for y in rr if y!=x and 2-bit(N[x],y)==pop(N[x]&N[y]))for x in rr]
 R=[6+bit(N[x],p)+bit(N[x],q)-4*bit(S2,x)+4*(x in (p,q))-pop(N[x]&S2)for x in rr]
 if any(a<0 or a>14-pop(N[x])for x,a in enumerate(R)):return None,None
 T2=[]
 for j,(m0,n0) in enumerate(zip(ms,T[:,301])):
  m0,n0=int(m0),int(n0)
  for plus in range(1<<len(Lroots)):
   m=m0+(plus<<base)
   if any(m&forb[x] for x in bits(m)) or any(pop(N[x]&m)>2-bit(m,x) for x in rr):continue
   if any((R[x]==0 and n0)or(R[x]==14-pop(N[x]) and not n0) for x in bits(m)):continue
   a=bit(m,p);b=bit(m,q);need=6+a+b-4*n0-pop(m&S2)
   x0=2-a-pop(N[p]&m);x1=2-b-pop(N[q]&m);c=2-pop(N[p]&N[q])
   if need<max(x0,x1,x0+x1-min(1,c)) or need>14-pop(m):continue
   T2.append([1]+[bit(m,x)for x in rr]+[bit(m,x)*bit(m,y)for x,y in pa]+[n0]+[n0*bit(m,x)for x in rr])
 return np.array(T2,dtype=np.int64),np.array([99-v]+[14-pop(nx)for nx in N]+d+[35-pop(S2)]+R,dtype=np.int64)

import argparse, os, subprocess
if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Exact integer separation of the independent 337 two-root/+8 016 configuration.')
 parser.add_argument('--shard',type=int,default=0);parser.add_argument('--shards',type=int,default=1);parser.add_argument('--boards');parser.add_argument('--extra-log',action='store_true'); opt=parser.parse_args()
 if not 0<=opt.shard<opt.shards: raise SystemExit('invalid shard')
 if opt.boards:
  with open(opt.boards) as f: data=json.load(f)
 else:
  data=json.loads(subprocess.check_output(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'boards.js')]))
 assert len(data)==432 and sum(x[5] for x in data)==7776 and all(x[5]==18 for x in data)
 ct=basic=via26=n26=nvoid=0; rem=[]
 for ix,rr in enumerate(data):
  if ix%opt.shards!=opt.shard:continue
  it,jv,g,pos,i=rr[:5]; assert pos==1
  N=cube(it,jv,g);p=12;q=16+4*pos+i;C,U,_,r0=universe(N,p,q);prev=[]
  for S in rr[6:]:
   T,r=sub(C,U,N,p,q,S,r0);ct+=1; done=False
   for y in prev:
    k=int((T@y).min()); corr=max(0,-k)
    if int(r@y)+int(r[0])*corr<0: 
     assert k+corr>=0
     done=True;break
   if not done:
    margin,y=exact(T,r)
    if margin:
     done=True;prev.append(y)
   if done:basic+=1;continue
   # Two exterior common neighbors of p,q must be physically distinct and nonadjacent.
   assert 2-pop(N[p]&N[q])==2
   ms=T[:,1:25]@(1<<np.arange(24));co=[int(m) for m in ms if bit(int(m),p) and bit(int(m),q)]
   assert len(co)==len(set(co))
   seen=0
   for a,b in I.combinations_with_replacement(co,2):
    if pop(a&b)!=2:continue
    seen+=1; T2,r2=extend(N,T,p,q,S,ms,[a,b])
    if T2 is None:nvoid+=1;continue
    margin,y=exact(T2,r2)
    if not margin: rem.append((rr[:5],S,a,b));print('UNRESOLVED',rem[-1],flush=True)
    else:n26+=1
   via26+=1
   if opt.extra_log: print('26-branches',rr[:5],S,seen,flush=True)
  if opt.extra_log and ix%(opt.shards*20)==opt.shard: print('progress',ix,ct,basic,via26,n26,len(rem),flush=True)
 print('Final shard / total shards / sources / direct / two-further-sites / impossible-extended-core / rational extended certificates / unproved:',opt.shard,opt.shards,ct,basic,via26,nvoid,n26,len(rem))
 if rem:raise SystemExit(1)
