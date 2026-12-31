from pathlib import Path as P
import sys,itertools as it,collections,json,math,subprocess,functools
import numpy as np
from sympy import Matrix
binary=None
def det(m):
 A=Matrix(m.tolist());return int(A.det(method='domain-ge'))
masks={d:np.array([sum(1<<u for u in a)for a in it.combinations(range(19),d)],np.int64)for d in range(7)}
@functools.lru_cache(None)
def bits(d):return ((masks[d][:,None]>>np.arange(19))&1)
def Ginput(j,board):
 F=np.array(list(board));n=np.array(list(board.values()));G=(F.T*n)@F;W=F[:,4:].sum(1)-F[:,:4].sum(1);I=[i for i in range(len(n))if W[i]==-2 for _ in range(n[i])];assert len(I)==19 and I[:4]==[4,5,6,7]
 ss=' '.join(map(str,[*G.flat,*(v for k,f in zip(n,F)for v in(k,*f))]));m=subprocess.check_output([binary/'extstage'],input=f'{len(n)} 8 '+ss+'\n',text=True).strip();v=subprocess.check_output([binary/'third'],input=f'{len(n)} '+ss+'\n',text=True).split();assert v[0]=='LIVE';E=np.zeros((len(n),len(n)),int);E[np.tril_indices(len(n))]=[int(a)&int(b)for a,b in zip(m,v[2])];E=np.maximum(E,E.T)
 neg=F[:,4:]<0;seen=(F[:,:4]<0).astype(int)@(F[:4,4:]>0).astype(int)
 for a in range(len(n)):
  for b in range(a+1):
   if any(neg[a]&neg[b]&((seen[a]==0)|(seen[b]==0))):E[a,b]&=1;E[b,a]=E[a,b]
 return F,n,G,W,I,E
def frame(F,n,G,W,I,E,es):
 rem=I.copy();ed=sum((list(x)for x in es),[]);assert len(ed)==4
 for a in ed:rem.remove(a)
 U=np.array(rem+ed);assert list(U[:4])==[4,5,6,7];K=np.zeros((19,19),int)
 for a in (15,17):K[a,a+1]=K[a+1,a]=1
 rho=np.array([2]*15+[3]*4);L=np.diag([192]*15+[216]*4)+72*K-np.outer(rho,rho);B=27*np.eye(19,dtype=int)-9*K+1;assert np.array_equal(B@L,5184*np.eye(19,dtype=int))
 q=np.array([1]*4+[2]*4);S=9*G-11*np.outer(q,q);Y=9*F[U]+q;M=5184*S-7*Y.T@L@Y
 ids=[];bad=False
 for i in range(8):
  ix=ids+[i];d=det(M[np.ix_(ix,ix)])
  if d<0:bad=True;break
  if d:ids=ix
 if bad:return None,None
 A0=Matrix(M[np.ix_(ids,ids)].tolist());iv=A0.inv();den=int(math.lcm(*(int(z.q)for z in iv)));iv=np.array([[int(z*den)for z in row]for row in iv.tolist()],dtype=object);test=M[:,ids].astype(object)@iv@M[ids,:].astype(object);assert np.array_equal(test,M.astype(object)*den)
 QR=np.zeros((len(n),4),int);edge=(F[:,:4]<0).astype(int);neg=(F[:,4:]<0).astype(int);pos=(F[:4,4:]>0).astype(int);
 H=K@F[U];need=-4*F[U]-2*q-H;res=[]
 for i in range(len(n)):
  if W[i]==-2:res.append([]);continue
  w=W[i];allow=[1,2]if w==-1 else[5,6]if w==1 else[3,4]
  if i<4:allow=[int(edge[U,i].sum())]
  rr=[]
  for d in allow:
   if not 0<=d<=6:continue
   m=masks[d];Z=bits(d);E0=E[i,U].copy()
   if w!=0:E0[:4]&=1
   if w==-1:E0[15:]&=1
   if i<4:E0&=(1<<edge[U,i])
   if not E0.all():continue
   ones=sum(1<<j for j,y in enumerate(E0)if y==2);zeros=sum(1<<j for j,y in enumerate(E0)if y==1)
   ok=(m&ones==ones)&(m&zeros==0);Z=Z[ok];m=m[ok]
   if not len(m):continue
   co=edge[i]@edge[U].T
   ok=((Z@K+Z+co)<=2).all(1)
   # common neighbors with each of the four corners: the listed I + actual corners are disjoint.
   if i>=4:
    u=edge[U,:];cw=edge[i]@edge[:4,:];ok&=(Z@u+cw<=2-edge[i]).all(1)
   # Four field negative-degree budgets; the positives of any mother are already known corners.
   if i>=4:
    actual=edge[i]@pos+4*(1+F[i,4:]);at=edge[i]@neg[:4,:];ok&=(Z@neg[U,:]+at<=actual).all(1)
   m=m[ok];Z=Z[ok]
   if not len(m):continue
   f=1-9*Z;hi=5184*196-7*np.sum((f@L)*f,axis=1);v=5184*(63*F[i]+7*q)-7*f@L@Y;v0=v[:,ids].astype(object);hl=v0@iv
   bc=np.array((hl@M[ids,:].astype(object)==v.astype(object)*den).all(1),bool);ss=np.sum(hl*v0,axis=1);bc&=np.array(ss<=hi.astype(object)*den,bool)
   rr+=list(map(int,m[bc]))
  if not rr:return None,None
  res.append(rr)
 return U,res
