from pathlib import Path as P
import os,sys,json,subprocess,itertools,hashlib
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,vstack,hstack,eye
from collections import Counter
from itertools import combinations
def run(f,*cmd):
 p=subprocess.Popen(['./emit','rows',*cmd],stdin=f,stdout=subprocess.PIPE,text=True)
 while s:=p.stdout.readline():
  a=s.split();ix,t=map(int,a[1:3])
  if a[0]=='N':yield ix,t,None;continue
  nr,nc=map(int,a[3:]);b=np.fromstring(p.stdout.readline(),sep=' ',dtype=int);e=np.fromstring(p.stdout.readline(),sep=' ',dtype=int).astype(bool);cs=[];rs=[];vs=[];hi=[];tags=[]
  for j in range(nc):
   v,r,m,h,*l=map(int,p.stdout.readline().split());assert len(l)%2==0;tags.append((v,r,m));hi.append(h);rs.extend(l[::2]);vs.extend(l[1::2]);cs.extend([j]*(len(l)//2))
  X=coo_matrix((vs,(rs,cs)),shape=(nr,nc)).tocsr();assert len(b)==len(e)==nr
  yield ix,t,(X,b,e,hi,tags)
 assert p.wait()==0

def gram(ar):
 C=range(4);PI=[(ar[20+r*5+v],15^(1<<((r+2)%4)) if v==0 else 1<<(v-1)) for r in C for v in range(5)]+list(zip(ar[40:46],(3,5,9,6,10,12)))
 diag=[[[0,-1,1][0] for i in C] for j in C]
 F=[[0 if i==j else -1 if (i-j)%4==2 else 1 for i in C] for j in C]
 B=[[sum(x[i]*x[j]for x in F)+4+sum((m>>i&1)*(m>>j&1)for m in ar[1:20:2])+sum(z*(m>>i&1)*(m>>j&1)for z,m in PI) for j in C]for i in C]
 G=[[23 if i==j else -5 if (i-j)%2 else 2 for j in C]+[7*x+4 for x in F[i]]for i in C]+[[7*F[j][i]+4 for j in C]+B[i] for i in C]
 assert all(B[i][i]==26 for i in C)
 return G

def negative_form(A):
 """Exact inertia by positive principal pivot and fraction-free Schur complement; a nonzero off-diagonal on a zero diagonal is indefinite."""
 m=[list(map(int,r))for r in A];d=1
 while m:
  p=m[0][0]
  if p<0:return True
  if p==0:
   if any(m[0][1:]):return True
   m=[r[1:]for r in m[1:]];continue
  t=[[p*m[i][j]-m[i][0]*m[0][j]for j in range(1,len(m))]for i in range(1,len(m))]
  # An intervening identically null pivot does not change the scaling; a positive division may always be skipped if not integral.
  if all(x%d==0 for r in t for x in r):t=[[x//d for x in r]for r in t];d=p
  else:d=1
  m=t
 return False
def replaycaps(z,G,bd,h):
 key=','.join(map(str,bd));r=z.archive[key];ids=np.asarray(r,dtype=int);assert len(ids)==len(set(map(int,ids))) and np.all((ids>=0)&(ids<len(h))) and np.all(h[ids]>0)
 if not len(ids):return h
 vv=z.vs[ids];w,V=np.linalg.eigh(G);H=(V*(1/np.maximum(w,1.e-6)))@V.T;Y=np.rint(np.clip(vv@H*256,-10000,10000)).astype(np.int64)
 # G entries <500, y at most 10000, dimension 22, so every product/sum here is comfortably below 2^63.
 g=np.einsum('ij,ij->i',Y@G,Y)-512*np.einsum('ij,ij->i',vv,Y)+196*256**2
 for v in vv[g>=0]:assert negative_form(np.block([[G,v[:,None]],[v[None,:],np.array([[196]])]]))
 h[ids]=0;return h

class Base:
 register={}
 def __init__(z,e,j):
  f='safe5e%d.rows'%e;z.e=e;z.j=j;z.archive=z.register.get((e,j),{})
  with open(f)as fd:_,_,(X,z.b,z.eq,h,tag)=next(run(fd,str(j),str(j+1)))
  ar=list(map(int,P(f).read_text().splitlines()[j].split())); c=ar[:20:2];bits=ar[1:20:2];z.a=a=np.zeros((18,18),int)
  def edge(i,j):a[i,j]=a[j,i]=1
  for i in range(4):edge(10+i,10+(i+1)%4);edge(10+i,14+i);edge(10+(i+1)%4,14+i)
  for i,g in enumerate(c):
   if g>=0:edge(i,10+g)
  bm=np.array([[-(x>>g&1)for g in range(4)]for x in bits]+[[0 if i==g else -1 if (i-g)%4==2 else 1 for g in range(4)]for i in range(4)]+[[-1]*4]*4)
  z.q=q=np.r_[np.ones(18,int),[2]*4];z.g0=9*np.block([[21*np.eye(18,dtype=int)+2-7*a,7*bm+4],[7*bm.T+4,np.array(gram(ar))[4:,4:]]])-11*np.outer(q,q)
  tag=np.array(tag);o=sum(tag[:,1]<-1);v,r,m=tag[o:].T;z.vars={(int(i),int(v)):k for k,(v,r,i)in enumerate(tag[:o])};z.core=X[:,:o].tocsc();z.X=X[:,o:].tocsr();z.h=np.array(h[o:]);z.v=v;z.vn=vn=((v[:,None]>>np.arange(18))&1);neg=((m[:,None]>>np.arange(4))&1);z.vs=np.c_[7-63*vn,14-63*neg];z.tau=vn[:,:10].sum(1)//2
  d=P(f+'.rp%d.del'%j)
  if d.exists():z.h[np.array([int(t)for t in d.read_text().split()],int)]=0
 def setup(z,v):
  ii=[z.vars.get((i,int(u)),-1)for i,u in enumerate(v)if u];b=z.b.copy()
  if min(ii)<0:return 'invalid',None
  b-=np.asarray(z.core[:,ii].sum(1)).ravel()
  A=z.a.copy();A[:10,:10]=((v[:,None]>>np.arange(10))&1);h=z.h.copy();vng=z.vn@A;h[np.max(vng+z.vn,axis=1)>2]=0
  qt=10-z.tau-z.vn@(A[:,:10].sum(1)//2);h[(qt<0)|(qt>2*(14-z.vn.sum(1)))]=0
  G=z.g0.copy();G[:10,:10]-=63*A[:10,:10];assert np.max(np.abs(G))<500
  if z.archive:return b,replaycaps(z,G,v,h)
  raise AssertionError('missing certified cap file')
def setup(f,j):
 with open(f)as fd:_,_,(X,b,eq,h,tag)=next(run(fd,str(j),str(j+1)))
 ar=list(map(int,P(f).read_text().splitlines()[j].split()));c=np.array(ar[:20:2]);bits=np.array(ar[1:20:2]);a=np.zeros((18,18),int)
 def edge(u,v):a[u,v]=a[v,u]=1
 for i in range(4):edge(10+i,10+(i+1)%4);edge(10+i,14+i);edge(10+(i+1)%4,14+i)
 for i,u in enumerate(c):
  if u>=0:edge(i,10+u)
 h=np.array(h,dtype=int);tag=np.array(tag);v,r,m=tag.T;o=sum(r< -1);vn=((v[:,None]>>np.arange(18))&1).astype(int);tau=vn[:,:10].sum(1)//2
 file=P(f+'.rp%d.del'%j)
 if file.exists():h[o+np.array([int(x)for x in file.read_text().split()],int)]=0
 fix=(a[:,:10].sum(axis=1)//2);e=ar[-1]
 # e-sized labeled S; retain one per orbit of equal wing and mother signature.
 for s0 in combinations(range(10),e):
  s=np.zeros(10,dtype=int);s[list(s0)]=1;mask=sum(1<<k for k in s0)
  if any(s[k]<s[k+1] and(c[k],bits[k])==(c[k+1],bits[k+1]) for k in range(9)):continue
  pp=sum(s*(bits==0))
  if (e==8 and not 3<=pp<=4)or(e==4 and pp>3):continue
  hn=h.copy();hn[:o]*=(s[m[:o]]!=0)&((v[:o]&mask)==v[:o])
  nt=fix.copy();nt[:10]=s;qt=10-tau-vn@nt
  hn[o:] *= (qt[o:]>=0)&(qt[o:]<=2*(14-vn[o:].sum(1)))
  # Counts of pairs (external half-height1 or2, external station of half-height i), counted two ways.
  # Moment directly: common sums of tau(u)*tau(v) can be refined by reciprocal type-specific unknown edges.
  yield mask,(X,b,eq,hn,tag),nt,qt,ar

def msmodel(f,j,nmark=8,withprefix=True,sm=0):
 with open(f)as fd:_,_,(X,b,e,h,tag)=next(run(fd,str(j),str(j+1)))
 ar=list(map(int,P(f).read_text().splitlines()[j].split()));c=ar[:20:2];bits=ar[1:20:2];a=np.zeros((18,18),int);bm=np.zeros((18,4),int)
 def edge(u,v):a[u,v]=a[v,u]=1
 for i in range(4):edge(10+i,10+((i+1)%4));edge(10+i,14+i);edge(10+((i+1)%4),14+i)
 for i,yy in enumerate(c):
  if yy>=0:edge(i,10+yy)
  bm[i]=[-(bits[i]>>r&1)for r in range(4)]
 for i in range(4):
  bm[10+i]=[0 if r==i else -1 if ((i-r)%4==2)else 1 for r in range(4)];bm[14+i]=[-1]*4
 X=X.tocsr();h=np.array(h);tag=np.array(tag);o=sum(tag[:,1]<-1);dfile=P(f+'.rp%d.del'%j)
 if withprefix and dfile.exists():h[o+np.array([int(v)for v in dfile.read_text().split()],int)]=0
 v,r,mm=tag.T;vn=((v[:,None]>>np.arange(18))&1).astype(int);neg=((mm[:,None]>>np.arange(4))&1).astype(int);wk=(r>=0).astype(int)-neg.sum(1);I=(wk==-2).astype(int);cut=nmark//10;strict=cut>=1;nmark=nmark%10; marks=list(range(10,10+nmark));II=np.r_[np.zeros(14,int),np.ones(4,int)];pos=np.r_[np.array(bits)==0,np.zeros(8,bool)]
 sig=np.c_[np.ones(len(v),int),vn[:,marks],neg,I]
 q=np.c_[14-vn.sum(1),(2-vn-vn@a)[:,marks],4*(1-neg)+vn@((bm==1).astype(int)-(bm==-1).astype(int)),4+2*wk+vn@pos-vn[:,:10].sum(1)//2-vn@II]
 ss=((sm>>np.arange(10))&1).astype(int);nt=a[:,:10].sum(1)//2;nt[:10]=ss;qt=10-vn[:,:10].sum(1)//2-vn@nt;h[:o]*=(ss[mm[:o]]!=0)&((v[:o]&sm)==v[:o]);h[o:]*=(qt[o:]>=0)&(qt[o:]<=2*q[o:,0]);sig=np.c_[sig,vn[:,:10].sum(1)//2];q=np.c_[q,qt];
 live=(h>0);A=X[:,live];ht=h[live];pp=np.flatnonzero(live);fr=sig.shape[1];new=sig
 if cut>=2:new=np.c_[new,vn[:,:10].sum(1)//2]
 if cut>=3:new=np.c_[new,q[:,-2]]
 g,buck=np.unique(new[pp[pp>=o]],axis=0,return_inverse=True);g=g[:,:fr];nd=len(g);B=pp>=o;typ=np.full(len(pp),-1);typ[B]=buck;cb=np.bincount(buck,weights=ht[B]).astype(int);ms=[sum((int(v)<<i)for i,v in enumerate(tt[1:1+nmark]))for tt in g]
 def starcap(mask):
  ind=[marks[i]for i in range(nmark)if mask>>i&1];caps=[81]+[14-a[k].sum()for k in ind]+[2-a[k,l]-a[k]@a[l]for k,l in combinations(ind,2)];return min(caps)
 rcaps={}
 for u in range(o,len(tag)):
  k=int(r[u]),int(mm[u]);rcaps[k]=0
 for u in rcaps:
  wing,m=u
  if wing>=0:rcaps[u]=ar[20+5*wing] if m.bit_count()==3 else ar[21+5*wing+(m.bit_length()-1)]
  elif m:rcaps[u]=ar[40+[3,5,9,6,10,12].index(m)]
  else:rcaps[u]=51-sum(t<0 for t in c)-sum(ar[40:46])
 role=[]
 for i,tt in enumerate(g):
  ix=np.flatnonzero(typ==i)[0];u=int(r[pp[ix]]),int(mm[pp[ix]]);role.append(u);cb[i]=min(cb[i],starcap(ms[i]),rcaps[u])
 edges=[];R=[];C=[];V=[];bounds=[]
 def add(ii,jj,v):
  if v:R.append(ii);C.append(jj);V.append(int(v))
 for k,ko in enumerate(pp):
  if ko<o:continue
  assert min(q[ko])>=0
  for rr,vv in enumerate(q[ko]):add(typ[k]*fr+rr,k,-vv)
 for i,tt in enumerate(g):
  for j in range(i,nd):
   cap=cb[i]*(cb[i]-1)//2 if i==j else cb[i]*cb[j]
   v=ms[i]&ms[j];sc=starcap(v);cap=min(cap,sc*(sc-1)//2)
   if role[i]==role[j]:n=rcaps[role[i]];cap=min(cap,n*(n-1)//2)
   if strict:
    a1,m1=role[i];a2,m2=role[j];iso1=m1 if a1<0 else m1&(1<<a1);iso2=m2 if a2<0 else m2&(1<<a2)
    if (iso1&m2)or(iso2&m1):continue
    if v:cap=min(cap,cb[i]//2 if i==j else min(cb[i],cb[j]))
   if not cap or v.bit_count()>1:continue
   jj=len(pp)+len(bounds);edges.append((i,j));bounds.append(cap)
   for k,v in enumerate(g[j]):add(i*fr+k,jj,v)
   for k,v in enumerate(tt):add(j*fr+k,jj,v)
 nx=len(bounds);Y=coo_matrix((V,(R,C)),shape=(nd*fr,len(pp)+nx)).tocsr();X=vstack([hstack([A,csr_matrix((len(b),nx))]),Y],format='csr');b=np.r_[b,np.zeros(nd*fr,int)];e=np.r_[e,np.ones(nd*fr,bool)];h=np.r_[ht,bounds]
 return (X,b,e,h),pp,tag,o,role,edges,rcaps,a

def allmodel(f,j,nmark=8,withprefix=True):
 with open(f)as fd:_,_,(X,b,e,h,tag)=next(run(fd,str(j),str(j+1)))
 ar=list(map(int,P(f).read_text().splitlines()[j].split()));c=ar[:20:2];bits=ar[1:20:2];a=np.zeros((18,18),int);bm=np.zeros((18,4),int)
 def edge(u,v):a[u,v]=a[v,u]=1
 for i in range(4):edge(10+i,10+((i+1)%4));edge(10+i,14+i);edge(10+((i+1)%4),14+i)
 for i,yy in enumerate(c):
  if yy>=0:edge(i,10+yy)
  bm[i]=[-(bits[i]>>r&1)for r in range(4)]
 for i in range(4):
  bm[10+i]=[0 if r==i else -1 if ((i-r)%4==2)else 1 for r in range(4)];bm[14+i]=[-1]*4
 X=X.tocsr();h=np.array(h);tag=np.array(tag);o=sum(tag[:,1]<-1);dfile=P(f+'.rp%d.del'%j)
 if withprefix and dfile.exists():h[o+np.array([int(v)for v in dfile.read_text().split()],int)]=0
 v,r,mm=tag.T;vn=((v[:,None]>>np.arange(18))&1).astype(int);neg=((mm[:,None]>>np.arange(4))&1).astype(int);wk=(r>=0).astype(int)-neg.sum(1);I=(wk==-2).astype(int);cut=nmark//10;strict=cut>=1;nmark=nmark%10; marks=list(range(10,10+nmark));II=np.r_[np.zeros(14,int),np.ones(4,int)];pos=np.r_[np.array(bits)==0,np.zeros(8,bool)]
 sig=np.c_[np.ones(len(v),int),vn[:,marks],neg,I]
 q=np.c_[14-vn.sum(1),(2-vn-vn@a)[:,marks],4*(1-neg)+vn@((bm==1).astype(int)-(bm==-1).astype(int)),4+2*wk+vn@pos-vn[:,:10].sum(1)//2-vn@II]
 live=(h>0);A=X[:,live];ht=h[live];pp=np.flatnonzero(live);fr=sig.shape[1];new=sig
 if cut>=2:new=np.c_[new,vn[:,:10].sum(1)//2]
 if cut>=3:new=np.c_[new,q[:,-1]]
 g,buck=np.unique(new[pp[pp>=o]],axis=0,return_inverse=True);g=g[:,:fr];nd=len(g);B=pp>=o;typ=np.full(len(pp),-1);typ[B]=buck;cb=np.bincount(buck,weights=ht[B]).astype(int);ms=[sum((int(v)<<i)for i,v in enumerate(tt[1:1+nmark]))for tt in g]
 def starcap(mask):
  ind=[marks[i]for i in range(nmark)if mask>>i&1];caps=[81]+[14-a[k].sum()for k in ind]+[2-a[k,l]-a[k]@a[l]for k,l in combinations(ind,2)];return min(caps)
 rcaps={}
 for u in range(o,len(tag)):
  k=int(r[u]),int(mm[u]);rcaps[k]=0
 for u in rcaps:
  wing,m=u
  if wing>=0:rcaps[u]=ar[20+5*wing] if m.bit_count()==3 else ar[21+5*wing+(m.bit_length()-1)]
  elif m:rcaps[u]=ar[40+[3,5,9,6,10,12].index(m)]
  else:rcaps[u]=51-sum(t<0 for t in c)-sum(ar[40:46])
 role=[]
 for i,tt in enumerate(g):
  ix=np.flatnonzero(typ==i)[0];u=int(r[pp[ix]]),int(mm[pp[ix]]);role.append(u);cb[i]=min(cb[i],starcap(ms[i]),rcaps[u])
 edges=[];R=[];C=[];V=[];bounds=[]
 def add(ii,jj,v):
  if v:R.append(ii);C.append(jj);V.append(int(v))
 for k,ko in enumerate(pp):
  if ko<o:continue
  assert min(q[ko])>=0
  for rr,vv in enumerate(q[ko]):add(typ[k]*fr+rr,k,-vv)
 for i,tt in enumerate(g):
  for j in range(i,nd):
   cap=cb[i]*(cb[i]-1)//2 if i==j else cb[i]*cb[j]
   v=ms[i]&ms[j];sc=starcap(v);cap=min(cap,sc*(sc-1)//2)
   if role[i]==role[j]:n=rcaps[role[i]];cap=min(cap,n*(n-1)//2)
   if strict:
    a1,m1=role[i];a2,m2=role[j];iso1=m1 if a1<0 else m1&(1<<a1);iso2=m2 if a2<0 else m2&(1<<a2)
    if (iso1&m2)or(iso2&m1):continue
    if v:cap=min(cap,cb[i]//2 if i==j else min(cb[i],cb[j]))
   if not cap or v.bit_count()>1:continue
   jj=len(pp)+len(bounds);edges.append((i,j));bounds.append(cap)
   for k,v in enumerate(g[j]):add(i*fr+k,jj,v)
   for k,v in enumerate(tt):add(j*fr+k,jj,v)
 nx=len(bounds);Y=coo_matrix((V,(R,C)),shape=(nd*fr,len(pp)+nx)).tocsr();X=vstack([hstack([A,csr_matrix((len(b),nx))]),Y],format='csr');b=np.r_[b,np.zeros(nd*fr,int)];e=np.r_[e,np.ones(nd*fr,bool)];h=np.r_[ht,bounds]
 return (X,b,e,h),pp,tag,o,role,edges,rcaps,a

def create(e,j,k):
 sm=-k;f=f'safe5e{e}.rows';(X,b,eq,h),pp,tag,o,role,edge,sz,A=msmodel(f,j,14,True,sm)if sm else allmodel(f,j,14,True)
 # Integer role keys agree with explicit-ring model. Core variables choose one two-neighbour option each.
 allowed=[r for r,n in sz.items()if n>0];keys=sorted(allowed);ord={r:18+i for i,r in enumerate(keys)};ns=18+len(keys);n=np.r_[np.ones(18,int),[sz[r]for r in keys]]
 assert n.sum()==99 and np.all(n>0)
 var=tag[pp];core=var[:,1]<-1;vv=var[:,0];fc=((vv[:,None]>>np.arange(10))&1)[core];ci=var[core,2];col=var[~core];ff=((col[:,0,None]>>np.arange(18))&1);tr=np.asarray([ord[(r,m)]for v,r,m in col]);fr=np.asarray([ord[role[i]]for i,_ in edge]);to=np.asarray([ord[role[i]]for _,i in edge]);nd=core.sum();ne=len(col);gid=csr_matrix((np.ones(ne),(np.arange(ne),tr-18)),shape=(ne,len(keys)));assert np.all(core[:nd])
 def add(u,y):
  u=np.array(u,np.int64);y=np.array(y,np.int64);p=2*y+1
  q=12*(n@(u*u))+2*(n@u)**2+n@(y*(y+1))-(p[:18]+u[:18])@A@u[:18]
  v=np.r_[(fc@u[:10])*(p[ci]+u[ci]),(ff@(p[:18]+2*u[:18]))*u[tr]+(ff@u[:18])*p[tr],p[fr]*u[to]+p[to]*u[fr]+2*u[fr]*u[to]]
  gd=int(np.gcd.reduce(np.r_[q,v]));assert gd>0;return v//gd,int(q)//gd
 def quotient(x):
  H=np.zeros((ns,ns),float);H[:18,:18]=A
  np.add.at(H[:,:10],ci,x[:nd,None]*fc);H[:18,18:]=(gid.T@(x[nd:nd+ne,None]*ff)).T;H[18:,:18]=H[:18,18:].T
  np.add.at(H,(fr,to),x[nd+ne:]);np.add.at(H,(to,fr),x[nd+ne:]);return H
 return (X,b,eq,h),n,add,quotient

def matrec(z,board,marks):
 b,h=z.setup(board);live=np.flatnonzero(h);X=z.X[:,live];f=z.vn[live];A=z.a.copy();A[:10,:10]=(board[:,None]>>np.arange(10))&1
 neg=(14-z.vs[live,18:])//63;wr=f[:,10:14].sum(1);wid=np.where(wr,np.argmax(f[:,10:14],axis=1),-1);I=neg.sum(1)-wr==2;wk=wr-neg.sum(1);tau=z.tau[live]
 ar=list(map(int,P(f'safe5e{z.e}.rows').read_text().splitlines()[z.j].split()));pos=np.r_[np.array(ar[1:20:2])==0,[False]*8]
 marks=list(marks);nn=len(marks);sg=np.c_[np.ones(len(f),int),f[:,marks],neg,I,tau];bm=(z.g0[:18,18:]-14)//63;fh=14-f.sum(1)
 q=np.c_[fh,(2-f-f@A)[:,marks],4*(1-neg)+f@bm,4+2*wk+f@pos-tau-f[:,14:18].sum(1),10-tau-f@(A[:,:10].sum(1)//2)];assert np.min(q)>=0
 gs,part=np.unique(sg,axis=0,return_inverse=True);ns,fr=gs.shape;cb=np.bincount(part,weights=h[live]).astype(int);rid0=wid*32+neg@(1<<np.arange(4));i0=[np.flatnonzero(part==i)[0]for i in range(ns)];rid=rid0[i0];iso=neg[i0].copy()
 for r in range(4):iso[:,r]*=(wid[i0]<0)|(wid[i0]==r)
 mm=gs[:,1:nn+1];N=neg[i0]
 hits={}
 def sc(p):
  t=tuple(np.flatnonzero(p));x=hits.get(t)
  if x is not None:return x
  cc=[marks[i] for i in t];x=min([81]+[14-A[p].sum()for p in cc]+[2-A[p,q]-A[p]@A[q]for p,q in combinations(cc,2)]);hits[t]=x;return x
 def cap(r):
  u=r//32;m=int(r%32)
  if u>=0:return ar[20+5*u]if m.bit_count()==3 else ar[21+5*u+(m.bit_length()-1)]
  if m:return ar[40+[3,5,9,6,10,12].index(m)]
  return 51-sum(t<0 for t in ar[:20:2])-sum(ar[40:46])
 for i in range(ns):cb[i]=min(cb[i],cap(rid[i]),sc(mm[i]))
 ee=[]; E=iso@N.T;bad=(E>0)|(E.T>0);common=mm@mm.T;R=[];C=[];W=[];hb=[]
 for i,cl in enumerate(part):
  rr=np.flatnonzero(q[i]);R.extend(cl*fr+rr);C.extend([i]*len(rr));W.extend(-q[i,rr])
 ids=np.flatnonzero
 for i,g in enumerate(gs):
  c=ids(g)
  for j in range(i,ns):
   if bad[i,j]or common[i,j]>1:continue
   v=mm[i]&mm[j];n=sc(v);lim=min(n*(n-1)//2,cb[i]*cb[j] if i!=j else cb[i]*(cb[i]-1)//2)
   if rid[i]==rid[j]:p=cap(rid[i]);lim=min(lim,p*(p-1)//2)
   if common[i,j]:lim=min(lim,min(cb[i],cb[j])if i!=j else cb[i]//2)
   if not lim:continue
   k=ids(gs[j]);cc=len(live)+len(hb);ee.append((i,j));hb.append(lim);R.extend(fr*i+k);C.extend([cc]*len(k));W.extend(gs[j,k]);R.extend(fr*j+c);C.extend([cc]*len(c));W.extend(g[c])
 mat=coo_matrix((W,(R,C)),shape=(ns*fr,len(live)+len(hb))).tocsr()
 return (vstack([hstack([X,csr_matrix((len(b),len(hb)))]),mat],format='csr'),np.r_[b,np.zeros(ns*fr,int)],np.r_[z.eq,np.ones(ns*fr,bool)],np.r_[h[live],hb]),live,rid0,np.array([rid[i]for i,j in ee]),np.array([rid[j]for i,j in ee]),{int(i):int(cap(i))for i in rid}

def mat(e,j,k,subset=None):
 # Build exact undirected-role model, no optimisation involved.
 z=Base(e,j);bd=np.loadtxt(f'ring5-{e}-{j}.out',int,ndmin=2)[k];(X,b,eq,h),ids,types,src,dst,sz=matrec(z,bd,list(range(10,14)))
 keys=sorted(sz);ix={v:18+i for i,v in enumerate(keys)};ids0=np.array([ix[v]for v in types]);src=np.array([ix[v]for v in src]);dst=np.array([ix[v]for v in dst]);sizes=np.r_[np.ones(18,int),[sz[t]for t in keys]];assert sizes.sum()==99 and sizes.min()>0
 a=z.a.copy();a[:10,:10]=(bd[:,None]>>np.arange(10))&1;f=z.vn[ids]
 pp=P(f'moment5-{e}-{j}-{k}.cuts');R=[];tar=[]
 for wc in map(json.loads,pp.read_text().splitlines()):
  u,y=map(lambda t:np.array(t,np.int64),wc);assert len(u)==len(y)==len(sizes)and max(abs(u))<=4096 and max(abs(y))<=20000
  v=2*y+1
  # sum(v*A*u + u*A*u) <= 12*sum(u^2)+2 sum(u)^2+sum(y*(y+1))
  rhs=int(12*(sizes@(u**2))+2*(sizes@u)**2+sizes@(y*(y+1))-(v[:18]+u[:18])@a@u[:18])
  coef=np.r_[((f@(v[:18]+2*u[:18]))*u[ids0]+(f@u[:18])*v[ids0]),src*0 + v[src]*u[dst]+u[src]*v[dst]+2*u[src]*u[dst]]
  d=int(np.gcd.reduce(np.r_[rhs,coef]));assert d>0;tar.append(rhs//d);R.append(coef//d)
 if subset is None:subset=list(range(len(tar)))
 return vstack([X,csr_matrix([R[i]for i in subset])],format='csr'),np.r_[b,[tar[i]for i in subset]],np.r_[eq,np.zeros(len(subset),bool)],h

def valid(X,b,eq,h,row):
 ix=[r for r,t in row];v=np.asarray([t for r,t in row],dtype=np.int64);assert len(ix)==len(set(ix))and all(eq[i]or t<=0 for i,t in row)
 R=X[ix];mr=max(map(abs,map(int,v)));assert int(np.max(np.array(abs(R).sum(0)),initial=0))*mr<2**62
 return sum(int(b[i])*int(t)for i,t in row)-sum(int(hi)*int(vi)for hi,vi in zip(h,np.maximum(0,R.T@v)))
