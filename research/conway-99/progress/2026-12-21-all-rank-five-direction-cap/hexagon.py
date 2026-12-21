"""All eight theta-six six-direction cube orbits. Integer projector replay."""
from itertools import combinations,permutations
from fractions import Fraction as F
from collections import Counter
import numpy as np
import sys
c=tuple(map(int,sys.argv[1:]));m=len(c);dims=2*m
S=np.array([[1-2*((w>>(x//2)^x)&1)for x in range(12)]for w in c],dtype=np.int64)
def my(x):return x^1
def val(wing,i,x):
 # An X parent on line j has sign -s_j(x), a Y parent has sign +s_j(x).
 return int((-1 if wing==0 else 1)*S[i//2,x]==1-2*(i%2))
A=np.zeros((27+dims,27+dims),dtype=np.int64)
def edge(i,j,w=1):A[i,j]=A[j,i]=w
for i,j in combinations(range(3),2):edge(i,j)
for x in range(12):
 edge(0,3+x);edge(1,15+x);edge(3+x,3+(x^1));edge(15+x,15+my(x));edge(3+x,15+x)
 for wing in (0,1):
  for i in range(dims):
   if val(wing,i,x):edge(27+i,3+12*wing+x)
for i,j in combinations(range(dims),2):
 u,h=divmod(i,2);v,k=divmod(j,2)
 edge(27+i,27+j,6 if u==v else 2 if int(S[u]@S[v])*(1-2*h)*(1-2*k)>0 else 0)
N=np.array([1]*27+[3]*dims,dtype=np.int64)
G=27*np.diag(N)-9*A+np.outer(N,N)
ids=[i for i in range(27+dims)if i not in (2,25)];I=G[np.ix_(ids,ids)];den=1;n=len(ids)

def adj(M):
 a=[[F(int(v))for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  t=next(k for k in range(i,n)if a[k][i]);a[i],a[t]=a[t],a[i];v=a[i][i];a[i]=[z/v for z in a[i]]
  for j in range(n):
   if i!=j and (t:=a[j][i]):a[j]=[x-t*y for x,y in zip(a[j],a[i])]
 from math import lcm
 D=lcm(*(v.denominator for ri in a for v in ri[n:]));return D,np.array([[int(v*D)for v in ri[n:]]for ri in a],dtype=np.int64)
den,R=adj(I);assert len(ids)==37 and np.array_equal(I@R,den*np.eye(n,dtype=np.int64));assert n*n*30*30*int(np.abs(R).max())<2**60
ab=[v for v in combinations(range(12),2)if v[1]!=(v[0]^1)]
from collections import defaultdict
gvec=[];meta=[];ds=[];pt={};counts=defaultdict(list)
def data(j,a,b):
 sig=-int(S[j,a[0]])
 if len({-int(S[j,x])for x in a}|{int(S[j,y])for y in b})>1:return
 if any((x^1) in b for x in a ):return
 nn=tuple(int(z)for z in ((sum(S[:,y]for y in b)-sum(S[:,x]for x in a))//2))
 if sum(abs(q)for i,q in enumerate(nn)if i!=j)>6:return
 if any(nn[i]and int(S[i]@S[j])*nn[i]*sig<0 for i in range(m)if i!=j):return
 kk=2*j+int(sig<0);d=[2*int(i==(kk^1)) if i//2==j else max(0,(1-2*(i%2))*nn[i//2])for i in range(dims)]
 pre=[1]*3+[1-9*int(x in a)for x in range(12)]+[1-9*int(y in b)for y in range(12)]
 g=np.array(pre+[3-9*n+27*(i==kk)for i,n in enumerate(d)])[ids]
 res=28*den-g@R@g
 if res<0:return
 k=len(gvec);counts[kk].append(k);pt[j,a,b]=k;gvec.append(g);ds.append(d);meta.append((j,a,b,kk))
for j in range(m):
 for a in ab:
  for b in [z for z in combinations(range(12),2)if z[1]!=my(z[0])]:data(j,a,b)
gvec=np.array(gvec);ds=np.array(ds);pred=gvec@R@gvec.T;res=28*den-np.diag(pred)
use_tie=all((w>>4)==0 for w in c)
configs={}
for kk,parts in counts.items():
 j=kk//2;X={u for u in range(12)if val(0,kk,u)};Y={u for u in range(12)if val(1,kk,u)}
 z=[]
 for i,l in combinations(parts,2):
  _,a,b,_=meta[i];_,aa,bb,_=meta[l]
  if set(a)&set(aa)or set(b)&set(bb):continue
  key=j,tuple(sorted(X-set(a)-set(aa))),tuple(sorted(Y-set(b)-set(bb)));k=pt.get(key,-1)
  if k>l:z.append((i,l,k))
 def tiecontact(i):
  _,a,b,_=meta[i];return tuple([x for x in a if x>=8]+[12+y for y in b if y>=8])
 if use_tie:z=[t for t in z if sorted(len(tiecontact(i))for i in t)==[1,1,2]]
 configs[kk]=np.array(z,int)

from itertools import product
from collections import Counter
af=min(range(0,dims,2), key=lambda kk:len(configs[kk])*len(configs[kk^1]))
def det(A):
 A=[list(map(int,row))for row in A];sg=1;p=1;n=len(A)
 for k in range(n-1):
  if not A[k][k]:
   i=next((i for i in range(k+1,n)if A[i][k]),None)
   if i is None:return 0
   A[k],A[i]=A[i],A[k];sg*=-1
  v=A[k][k]
  for i in range(k+1,n):
   u=A[i][k]
   for j in range(k+1,n):
    A[i][j],rr=divmod(v*A[i][j]-u*A[k][j],p);assert not rr
  p=v
 return sg*A[-1][-1]
def psd4(A):
 # Try the four natural positive leading pivots first. Only singular cases need all minors.
 for h in range(1,len(A)+1):
  x=det(A[:h,:h])
  if x<0:return False
  if not x:return all(det(A[np.ix_(a,a)])>=0 for k in range(1,len(A)+1)for a in combinations(range(len(A)),k))
 return True
A0=np.array([sum(1<<u for u in a)for j,a,b,kk in meta]);B0=np.array([sum(1<<u for u in b)for j,a,b,kk in meta])
def common(i,j):return int(A0[i]&A0[j]).bit_count()+int(B0[i]&B0[j]).bit_count()

def tied(U):return next(tiecontact(i)for i in U if len(tiecontact(i))==2)
def checkties(*parts):
 if not use_tie:return True
 cnt=Counter(map(tied,parts))
 for (u,v),n in cnt.items():
  if u<12<=v: cap=0 if (u^1)==v-12 else 2
  else:cap=1
  if n>cap:return False
 return True
def stabilizer():
 group=[];lookup={}
 for i,w in enumerate(S):
  lookup[tuple(w)]=2*i;lookup[tuple(-w)]=2*i+1
 for pp in permutations(range(4)):
  for f in range(16):
   free=[2*pp[x//2]+((x&1)^(f>>pp[x//2]&1))for x in range(8)]
   for tp in permutations(range(8,12)):
    P=free+list(tp)
    for sw in (0,1):
     if any(P[x^1]!=(my(P[x])if sw else P[x]^1)or P[my(x)]!=(P[x]^1 if sw else my(P[x]))for x in range(8,12)):continue
     inds=[]
     for w in S:
      ww=[0]*12
      for x,k in enumerate(w):ww[P[x]]=k*(-1 if sw else 1)
      if tuple(ww)not in lookup:break
      inds.append(lookup[tuple(ww)])
     if len(inds)!=m or inds[af//2]!=af:continue
     J={}
     for k in list(counts[af])+list(counts[af^1]):
      j,a,b,_=meta[k];p=tuple(sorted(P[u]for u in a));q=tuple(sorted(P[u]for u in b));J[k]=pt[j,q,p]if sw else pt[j,p,q]
     group.append(J)
 return group
def allcases():
 group=stabilizer();print('STAB',len(group),flush=True);seen=set();tot=Counter();valid=[]
 for tp in configs[af]:
  t=list(map(int,tp))
  for op in configs[af^1]:
   opp=list(map(int,op));T=t+opp;C=[T[x]for x in (0,1,3,4)]
   base=(27*np.eye(4,dtype=np.int64)+1)*den-pred[np.ix_(C,C)]
   for perm in permutations(range(3)):
    # The three omitted edges in an alternating C6 completely encode the labeled anchor.
    key=tuple(sorted((t[x],opp[perm[x]])for x in range(3)))
    if key in seen:continue
    orb={tuple(sorted((g[x],g[y])for x,y in key))for g in group};assert key in orb;seen.update(orb)
    E=np.zeros((6,6),dtype=np.int64)
    for x in range(3):
     for y in range(3):E[x,3+y]=E[3+y,x]=int(perm[x]!=y)
    ix=[0,1,3,4];B4=base-9*den*E[np.ix_(ix,ix)]
    if psd4(B4):valid.append((T,C,B4,len(orb),E));tot['positive orbits']+=1;tot['positive labels']+=len(orb)
    else:tot['excluded orbits']+=1;tot['excluded labels']+=len(orb)
 assert len(seen)==6*len(configs[af])*len(configs[af^1]);print('ANCHOR',c,den,len(seen),tot,flush=True);return valid

from functools import lru_cache
from itertools import product
# For a positive semidefinite k-frame choose one nonsingular principal basis and form
# its determinant and adjugate. The empty basis is allowed. Positive minors certify exact rank.
def basis(M):
 n=len(M);g=[];d=1
 for i in range(n):
  J=g+[i];v=det(M[np.ix_(J,J)])
  if v>0:g=J;d=v
 k=len(g);W=M[np.ix_(g,g)]
 if k==0:return [],1,()
 def co(i,j):return (-1)**(i+j)*det(np.delete(np.delete(W,j,axis=0),i,axis=1))if k>1 else 1
 return g,d,tuple(tuple(co(i,j)for j in range(k))for i in range(k))
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def actproj(x,H):return tuple(dot(r,x)for r in H)
@lru_cache(None)
def arcs(rp,rn,cv):
 # row margins into each anchor half, and column margins from anchor to the new half
 if sum(rp)+sum(rn)!=2 or sum(cv)!=2:return ()
 u=[(i,j)for i in range(3)for j in range(6)if cv[j] and (rp if j<3 else rn)[i]];out=[]
 for (i,j),(k,l)in combinations(u,2):
  zz=[0]*3;zz[i]|=1<<j;zz[k]|=1<<l
  if all((z&7).bit_count()==p and (z>>3).bit_count()==n for z,p,n in zip(zz,rp,rn))and all(sum(z>>v&1 for z in zz)==q for v,q in enumerate(cv)):out.append(tuple(zz))
 return tuple(out)
def run(T,C,B4,E,extend=False):
 g,d,adj=basis(B4);ix=[(0,1,3,4)[p]for p in g];Tn=[T[p]for p in ix];kdim=len(g)
 @lru_cache(None)
 def vdata(i,mask):
  if any(common(i,j)+((mask>>v)&1)>2 for v,j in enumerate(T)):return
  x=tuple(den*(1-9*((mask>>u)&1))-int(pred[i,q])for u,q in zip(ix,Tn));PX=actproj(x,adj);r=d*int(res[i])-dot(x,PX)
  if r<0:return
  return (i,x,PX,r,mask)
 def inn(a,b,e):
  return d*(den*(28 if a[0]==b[0] else 1-9*e)-int(pred[a[0],b[0]]))-dot(a[1],b[2])
 hs={}
 for ck,uu in sorted(configs.items(),key=lambda x:len(x[1])):
  if ck//2==af//2:continue
  vv=[];tar=tuple(map(int,ds[T,ck]))
  for hhh in uu:
   U=tuple(map(int,hhh))
   if not checkties(U,T[:3] if ck%2==af%2 else T[3:]):continue
   rp=tuple(map(int,ds[list(U),af]));rn=tuple(map(int,ds[list(U),af^1]))
   for masks in arcs(rp,rn,tar):
    xx=[vdata(i,m)for i,m in zip(U,masks)]
    if any(x is None for x in xx):continue
    off=inn(xx[0],xx[1],0)
    if xx[0][3]*xx[1][3]<off*off:continue
    vv.append((U,xx))
  if not vv:return False,'empty half'
  hs[ck]=vv
 classes=sorted((j for j in range(m)if j!=af//2),key=lambda j:len(hs[2*j])*len(hs[2*j+1]))
 for j in classes:
  possible=False
  for uu,xx in hs[2*j]:
   if possible:break
   for vv,yy in hs[2*j+1]:
    if possible:break
    vertices=xx[:2]+yy[:2]
    for perm in permutations(range(3)):
     M=np.zeros((4,4),dtype=object)
     for a in range(4):
      for b in range(a,4):
       e=int(a<2<=b and perm[a]!=b-2)
       M[a,b]=M[b,a]=inn(vertices[a],vertices[b],e)
     if kdim==4 and det(M)!=0:continue
     if not psd4(M):continue
     if not extend:possible=True;break
     # Check that every additional signed half admits at least one full footprint
     # bundle with three individually compatible sites against both cycles.
     gg,dd,ad2=basis(M);qq=[0,1,3,4];qall=uu+vv;rt=37+kdim+len(gg)
     if rt>44:continue
     for o in classes:
      if o==j:continue
      fail=False
      for ck in (2*o,2*o+1):
       hitx=set();hity=set()
       for UU,XX in hs[ck]:
        if not checkties(UU,uu if ck%2==0 else vv,T[:3] if ck%2==af%2 else T[3:]):continue
        # use reciprocal known counts to the second six-cycle as well
        for bm in arcs(tuple(map(int,ds[list(UU),2*j])),tuple(map(int,ds[list(UU),2*j+1])),tuple(map(int,ds[list(qall),ck]))):
         ok=True
         for sta,chk in zip(XX,bm):
          i=sta[0]
          if any(common(i,q)+((chk>>v)&1)>2 for v,q in enumerate(qall)):ok=False;break
          z=tuple(inn(sta,vertices[v],(chk>>qq[v])&1)for v in gg)
          v0=dd*sta[3]-dot(z,actproj(z,ad2))
          if v0<0 or (rt==44 and v0!=0):ok=False;break
         if ok:
          hitx.add(0);break
        if hitx:break
       if not hitx:fail=True;break
      if fail:break
     else:possible=True;break
  if not possible:return False,'no linked full second'
 return True,'surviving'
if __name__=='__main__':
 import time
 t0=time.time();R0=allcases();cs=Counter();surv=[]
 for ix,(T,C,B4,sz,E)in enumerate(R0):
  ok,reason=run(T,C,B4,E,True);cs[reason+'::orbits']+=1;cs[reason+'::labels']+=sz
  if ok:surv.append((ix,sz,T))
  if ix%50==0:pass
 print('FIN',c,cs,surv[:5],time.time()-t0,flush=True)


 expected={
 (0,3,5,6,9,10):(38400,2000,1376,624),
 (3,5,6,9,10,12):(86400,2800,1824,976),
 (0,3,5,6,9,17):(5400,600,588,12),
 (0,3,5,6,10,17):(38400,1600,1076,524),
 (0,5,6,9,10,17):(60000,2000,1496,504),
 (3,5,9,12,17,18):(135000,1200,800,400),
 (0,6,9,12,17,18):(135000,1500,1100,400),
 (0,15,17,18,20,24):(135000,25500,10140,15360)}[c]
 assert not surv and (6*len(configs[af])*len(configs[af^1]),sum(x[3]for x in R0),cs['empty half::labels'],cs['no linked full second::labels'])==expected

