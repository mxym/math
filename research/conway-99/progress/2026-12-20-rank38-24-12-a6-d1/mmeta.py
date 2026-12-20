"""Generate all exact residue profiles, candidate four-point contacts, and per-site banks for the certified connected 24-vertex component(s)."""
import itertools as I
from collections import Counter
import numpy as np
import sympy as sp
import os,sys,subprocess
def ker7(M):
 A=np.array(M,dtype=np.int64)%7;p=[];k=0
 for i in range(A.shape[1]):
  t=next((v for v in range(k,len(A))if A[v,i]),None)
  if t is None:continue
  A[[t,k]]=A[[k,t]];A[k]=A[k]*pow(int(A[k,i]),-1,7)%7
  for l in range(len(A)):
   if l!=k:A[l]=(A[l]-A[l,i]*A[k])%7
  p.append(i);k+=1
 f=[i for i in range(A.shape[1])if i not in p];B=np.zeros((len(f),A.shape[1]),int);B[:,f]=np.eye(len(f),dtype=int);B[:,p]=-A[:k,f].T%7
 assert np.all(B@np.array(M).T%7==0);return B
def projective(h):
 z=np.asarray(h)%7
 return tuple(map(int,z*pow(int(z[np.flatnonzero(z)[0]]),-1,7)%7))
Z=sorted((t for t in I.combinations_with_replacement(range(7),4)if sum(t)%7==0),key=lambda t:(max(Counter(t).values()),len(set(t)),-int(0 in t),t))
BP=list(I.combinations_with_replacement(range(7),2));from functools import lru_cache
F0=sp.Matrix([[sum(v==p for v in I.combinations(q,2))for q in Z]for p in BP])
PI=list(F0.rref()[1]);FR=sorted(set(range(30))-set(PI));SL=list(F0.T.rref()[1]);II=F0.extract(SL,PI).inv();DEN=int(sp.ilcm(*(x.q for x in II)))
CON=np.array(DEN*II,dtype=np.int64);F0=np.array(F0,dtype=np.int64);mu=-CON@F0[np.ix_(SL,FR)]
def profiles(lam,k):
 V,H,C,X,pp,F,R=domain(lam,k);gg,O=dirorbits(lam,k,H);n0=0;states=[];max0=0;allsol=[]
 for j,h,ob in O:
  vv=np.array(h)@H%7;A=np.array([sum(w for (i,j),w in zip(pp,R)if tuple(sorted((vv[i],vv[j])))==p)for p in BP]);ids=np.flatnonzero(X@vv%7==0);ct=Counter(tuple(sorted(vv[t]))for t in C[ids]);lim=np.array([min([ct[t]]+[int(a)//int(u)for a,u in zip(A,F0[:,i])if u])for i,t in enumerate(Z)])
  cand=np.array(list(I.product(*(range(int(lim[t])+1)for t in FR))),dtype=int);const=CON@A[SL];res=const[:,None]+mu@cand.T
  good=np.flatnonzero(((res%DEN==0)&(res>=0)&(res<=DEN*lim[PI,None])).all(0));n=0
  if len(good):
   sols=np.zeros((len(good),30),int);sols[:,FR]=cand[good];sols[:,PI]=res[:,good].T//DEN
   n=int((F0@sols.T==A[:,None]).all(0).sum())
  if n:
   n0+=len(ob);states.append((j,n,len(ob)));allsol.append((j,h,ob,sols[(F0@sols.T==A[:,None]).all(0)]))
  max0=max(max0,n)
 print('PROFILE',lam,'open lines',n0,'total400','openorbits',len(states),'max profile count',max0,states,flush=True)
 return allsol

def single_profiles(z,at,Q,cands,glob,ZZ=Z):
 # The 10 far words through i have a fixed table of residues on their other three sites.
 V=np.asarray(z);s=z[at];cc=Counter(tuple(sorted(z[w]))for w in cands if at in w)
 sets=[k for k,t in enumerate(ZZ)if cc[t]and glob[k]]
 A=[];cap=[]
 for k in sets:
  ls=list(ZZ[k]);ls.remove(s);a=np.bincount(ls,minlength=7);A.append(a);cap.append(min(int(glob[k]),cc[ZZ[k]]))
 b=np.bincount(V,weights=np.array(Q[at],dtype=int),minlength=7).astype(int);b[s]-=10;assert b.sum()==30
 found=[];M=[(j,tuple(int(t)for t in a),c)for j,a,c in zip(sets,A,cap)]
 def go(rem,r,sel):
  if not M or not any(r):
   if not any(r):found.append(tuple(sorted(sel)))
   return
  rc=[]
  for j,(k,a,c)in enumerate(rem):
   c=min([c]+[u//v for u,v in zip(r,a)if v]);rc.append((k,a,c))
  for d in range(7):
   if sum(a[d]*c for _,a,c in rc)<r[d]:return
  rc=[q for q in rc if q[2]]
  if not rc:return
  # Rows covering rare residual residues first
  zz=sorted((sum(bool(a[d]) for _,a,_ in rc),d)for d in range(7)if r[d])[0][1]
  left=next(q for q in rc if q[1][zz]);rc.remove(left);k,a,c=left
  for b0 in range(c+1):go(rc,tuple(x-b0*y for x,y in zip(r,a)),sel+[k]*b0)
 go(M,tuple(b),[])
 assert all(len(x)==10 for x in found)
 return found


INPUT=["HIGH 28 4 02265dd 04c1de5 0bc8794","HIGH 28 4 02265dd 04c1de5 0f48794","HIGH 39 4 04c1de5 021ab3e 09af08b","HIGH 53 4 04c1de5 09af08b 0f74650","HIGH 54 4 04c1de5 09bd0ca 0bf4458","HIGH 56 4 05063dd 021ab3e 0af9c22","HIGH 56 4 05063dd 021ab3e 0be1cc2","HIGH 62 4 05063dd 022c6be 0779c14","HIGH 81 4 05063dd 0af9c22 0de54c1","HIGH 82 4 05063dd 0bbc60a 07cd584","HIGH 83 4 05063dd 0de54c1 07af08c"]
def fromhex(row):
 def dec(h):
  a=int(h,16);return tuple((a>>(3*(7-j)))&7 for j in range(8))
 _,b0,d,p1,p2,pp=row.split();p=tuple(i^1 for i in range(8));q,r,pi=map(dec,[p1,p2,pp]);a=[set()for j in range(24)]
 def E(i,j):a[i].add(j);a[j].add(i)
 for j in range(8):
  for c,m in enumerate([p,q,r]):E(8*c+j,8*c+m[j])
  E(j,8+j);E(8+j,16+j);E(16+j,pi[j])
 return a

UU=[0,1,2,3,4,6,10]
def domain(cls0,rep):
 n=24;V=list(range(n));Adj=fromhex(INPUT[UU[cls0]]);A=np.array([[int(j in Adj[i])for j in V]for i in V],int);color=np.array(V)//8
 Q=2-A-A@A-(color[:,None]==color[None,:]);np.fill_diagonal(Q,10);assert Q.min()==0
 H=ker7(np.vstack([3*np.eye(24,dtype=int)-A,np.ones(24,dtype=int)]));assert len(H)==4
 C=[]
 for t in I.combinations(V,4):
  if max(Counter(color[list(t)]).values())>2:continue
  if any(not Q[i,j]for i,j in I.combinations(t,2)):continue
  v=np.zeros(24,int);v[list(t)]=1
  if max(v+A@v)<=2:C.append(t)
 C=np.array(C);X=np.zeros((len(C),24),int);X[np.arange(len(X))[:,None],C]=1
 pp=[(i,j)for i in V for j in range(i)if Q[i,j]>0];F=np.array([X[:,i]&X[:,j]for i,j in pp]);R=np.array([Q[i,j]for i,j in pp]);return V,H,C,X,pp,F,R
def dirorbits(cls0,rep,H):
 C=tuple(j//8 for j in range(24));A=fromhex(INPUT[UU[cls0]]);gg=[]
 for sig in I.permutations(range(3)):
  for z in range(8*sig[0],8*sig[0]+8):
   f={0:z};pile=[0];ok=True
   while pile and ok:
    i=pile.pop();b=f[i]
    for y in A[i]:
     v,=[x for x in A[b]if C[x]==sig[C[y]]]
     if y in f:
      if f[y]!=v:ok=False;break
     else:f[y]=v;pile.append(y)
   if ok:gg.append(tuple(f[i]for i in range(24)))
 hh=[h for h in I.product(range(7),repeat=4)if next((u for u in h if u),0)==1];v=[np.array(q)@H%7 for q in hh];mp={projective(q):i for i,q in enumerate(v)};todo=set(mp.values());out=[]
 while todo:
  g=min(todo);orb=sorted({mp[projective(v[g][list(w)])]for w in gg});assert set(orb)<=todo;todo-=set(orb);out.append((g,hh[g],orb))
 return gg,out

import subprocess,sys
def little_profiles(vv,c,tids,ww,glob):
 # exact residue sum multiplicities in one small site's ten far neighbours
 tgt=np.bincount(vv,weights=[2-(i//8==c)for i in range(24)],minlength=7).astype(int)
 opt=[];caps={};tsorted=[]
 for t in range(30):
  u=int(glob[t]);ls=[w for w,wid in zip(ww,tids)if wid==t and sum(y//8==c for y in w)<2];u=min(u,len(ls))
  if u:
   z=np.bincount(Z[t],minlength=7);opt.append((t,tuple(map(int,z)),u))
 def go(rem,v,sel,out):
  if not any(v):out.append(tuple(sorted(sel)));return
  new=[]
  for t,z,n in rem:
   p=min([n]+[v[d]//z[d]for d in range(7)if z[d]])
   if p:new.append((t,z,p))
  if not new:return
  use=[(sum(p*z[d]for t,z,p in new),sum(z[d]>0 for t,z,p in new),d)for d in range(7) if v[d]]
  if any(a<v[d]for a,n,d in use):return
  _,_,q=min(use,key=lambda k:(k[1],k[0]-v[k[2]]));p0=next(z for z in new if z[1][q]);new.remove(p0)
  t,a,n=p0
  for m in range(n+1):go(new,tuple(s-m*b for s,b in zip(v,a)),sel+(t,)*m,out)
 out=[];go(opt,tuple(tgt),(),out);assert all(len(k)==10 for k in out)
 return out

import os,sys,subprocess
DIR=os.path.dirname(os.path.abspath(__file__))+os.sep
def dumpmeta(g):
 V,H,C,X,pp,F,R=domain(g,0);Q=np.eye(24,dtype=int)*10
 for (i,j),v in zip(pp,R):Q[i,j]=Q[j,i]=v
 pack=['30',' '.join(str(x)for a in Z for x in a)]
 for step,hv0,obs,recs in profiles(g,0):
  f1=sum(int(z)*7**i for i,z in enumerate(hv0));hh=np.array(hv0)@H%7
  ii=np.flatnonzero(X@hh%7==0);cc=C[ii];tt=np.array([Z.index(tuple(sorted(hh[w])))for w in cc])
  for ix,glob in enumerate(recs):
   tk=glob[tt]>0;t=tt[tk];words=cc[tk]
   banks=[single_profiles(hh,i,Q,words,glob)for i in range(24)]
   dat=[str(len(words))]+[' '.join(map(str,row))for row in Q]+[' '.join(map(str,glob))]
   dat+=[' '.join(map(str,[a,*w]))for a,w in zip(t,words)]
   for b in banks:dat.append(str(len(b)));dat+=[' '.join(map(str,p)) for p in b]
   r=subprocess.run([DIR+'coh24dump'],input='\n'.join(dat)+'\n',text=True,stdout=subprocess.PIPE,check=True)
   txt=r.stdout.splitlines()
   if not txt[0].startswith('OPEN'):print('META_SKIP',g,step,f1,ix,txt[0],flush=True);continue
   keep=list(map(int,txt[1].split()[1:]));required=list(map(int,txt[2].split()[1:]));mask=lambda w:sum(1<<int(v)for v in w)
   W=words[keep];T=t[keep];banks=[single_profiles(hh,i,Q,W,glob)for i in range(24)]
   bsmall=[little_profiles(hh,c,T,W,glob)for c in range(3)];
   if not all(banks+bsmall):print('META_EMPTY',g,step,ix,flush=True);continue
   pack.append(' '.join(map(str,[f1,ix,len(W),len(required)])));pack+=[' '.join(str(mask(w))for w in W),' '.join(str(mask(words[j]))for j in required),' '.join(map(str,glob))]
   for b in banks+bsmall:pack.append(str(len(b)));pack+=[' '.join(map(str,p))for p in b]
   print('META_OPEN',g,step,f1,ix,len(W),len(required),max(map(len,banks)),list(map(len,bsmall)),flush=True)
 pack.append('-1');open(DIR+'mmeta'+str(g)+'.in','w').write('\n'.join(pack)+'\n')
if __name__=='__main__':dumpmeta(int(sys.argv[1]))
