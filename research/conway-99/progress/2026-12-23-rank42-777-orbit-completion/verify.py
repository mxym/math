import numpy as np
from itertools import combinations,product
from collections import Counter
def phys(K):
 n=len(K); I=np.eye(n,dtype=int);E=12*I+2-K-K@K
 assert n==51 and np.all(E>=0) and np.array_equal(K,K.T) and np.all(E.diagonal()==14-K.sum(axis=1))
 W=(27*I-9*K+1)%7;piv=[];r=0
 for j in range(n):
  ids=np.flatnonzero(W[r:,j])
  if not len(ids):continue
  i=int(ids[0])+r;W[[i,r]]=W[[r,i]];W[r]=W[r]*pow(int(W[r,j]),-1,7)%7
  b=W[:,j].copy();b[r]=0;W=(W-b[:,None]*W[r])%7;piv.append(j);r+=1
 if r>42:return 'r'

 G=(27*I-9*K+1)%7;P=np.array(piv);II=np.c_[G[np.ix_(P,P)],np.eye(r,dtype=int)]
 for j in range(r):
  z=np.flatnonzero(II[j:,j]);assert len(z);ii=int(z[0])+j;II[[ii,j]]=II[[j,ii]]
  II[j]=II[j]*pow(int(II[j,j]),-1,7)%7;co=II[:,j].copy();co[j]=0;II=(II-co[:,None]*II[j])%7
 inv=II[:,r:]
 fr=[i for i in range(n)if i not in piv]
 H=np.zeros((len(fr),n),int);H[:,fr]=np.eye(len(fr),dtype=int);H[:,piv]=-W[:r,fr].T
 assert np.all((H@(27*I-9*K+1))%7==0)
 # H (1-2x)=0 mod7. Roots packed as indices 12..14; the private blocks are 15..26,27..38,39..50.
 if r<41:H=np.zeros((0,51),dtype=int)
 target=(4*H.sum(1))%7
 # The 48 physical columns [q;1] sum in outer products to [[E,d],[d^t,48]].
 # Every exact rational nullvector is orthogonal to every physical column.
 import sympy as sp
 from sympy.polys.matrices import DomainMatrix
 d=14-K.sum(1)
 M=np.block([[E,d[:,None]],[d[None,:],np.array([[48]])]])
 ker=DomainMatrix.from_Matrix(sp.Matrix(M.tolist())).nullspace().to_Matrix()
 uc=[]
 from math import gcd
 for v in ker.tolist():
  vv=[int(x)for x in v];g0=gcd(*vv);vv=[x//g0 for x in vv];assert np.all(np.array(vv,dtype=object)@M.astype(object)==0);uc.append([x%101 for x in vv])
 if uc:
  T=np.array(uc,int);mods=np.r_[np.full(len(H),7),np.full(len(T),101)]
  H=np.vstack([H,T[:,:51]]);target=np.r_[target,(-T[:,51])%101]
 else: mods=np.full(len(H),7)
 by=[];bmask=[]
 for a in range(3):
  v=[c for c in combinations(range(15+12*a,27+12*a),2) if E[c[0],c[1]]>0]
  vv=np.array([H[:,i]+H[:,j]for i,j in v],int)
  by.append(vv);bmask.append(v)
 dic={}
 for x in range(4096):
  fs=[i for i in range(12)if x>>i&1]
  if len(fs)>8 or any(E[i,j]<=0 for i,j in combinations(fs,2)):continue
  k=bytes((H[:,fs].sum(1)%mods).astype('uint8'));dic.setdefault(k,[]).append(tuple(fs))
 cols=[];law=Counter()
 for k,xy in enumerate(bmask[0]):
  ss=(target-by[0][k]-by[1][:,None,:]-by[2][None,:,:])%mods
  for (i,j),h in np.ndenumerate(ss[:,:,0]):
   sols=dic.get(bytes(ss[i,j].astype('uint8')))
   if not sols:continue
   pr=xy+bmask[1][i]+bmask[2][j]
   if any(E[x,y]<=0 for x,y in combinations(pr,2)):continue
   for fs in sols:
    J=pr+fs
    if any(E[x,y]<=0 for x in fs for y in pr):continue
    q=np.zeros(51,dtype=int);q[list(J)]=1
    if np.any(K@q>2-q):continue
    f=(1-2*q[P])%7
    if r==42 and int(f@inv@f)%7:continue
    cols.append(q);law[sum(q[:12])]+=1
 if not cols:return 'no-column'
 C=np.array(cols);M=C.T@C
 # duplicate columns possible in actual graph, so use only zero/nonzero link rather than sums.
 void=np.argwhere((E>0)&(M==0))
 if len(void):return ('no-pair',len(cols),tuple(void[0]))
 return ('unresolved',r,len(cols),dict(law))

import numpy as np,sys,ast,time
from collections import Counter
from itertools import combinations,product, permutations
from functools import lru_cache
def pc(n): return n.bit_count()
def nodes(n,m): return [i for i in range(n) if m>>i&1]
def restore(d,cc,code):
 assert d==0
 G={(i,s):[4*i+2*(s<0)+b for b in range(2)] for i in range(3)for s in (1,-1)}
 a=[0]*12
 def setblock(mask,pairs):
  for j,(x,y) in enumerate(pairs):
   if mask>>j&1: a[x]|=1<<y; a[y]|=1<<x
 for i in range(3):setblock(cc[i],product(G[i,1],G[i,-1]))
 setblock(code,[p for s in (1,-1)for i,j in combinations(range(3),2)for p in product(G[i,s],G[j,s])])
 return a,None,G
def choices(A,G,i,s):
 inds=[G[i,-s],G[(i+1)%3,s],G[(i+2)%3,s]]
 X=sum(inds,[]); lists=[]
 for m in range(64):
  ys=[X[z] for z in nodes(6,m)];b=sum(1<<z for z in ys)
  h=[pc(m>>(2*j)&3)for j in range(3)]
  if min(h[0]+h[1],h[0]+h[2])<1 or max(h[0]+h[1],h[0]+h[2])>2:continue
  # a site's selected far-neighbors induce a matching (edges have exactly one cap)
  if any(pc(A[y]&b)>1 for y in ys):continue
  if any(pc(A[x]&A[y])+1>2-(A[x]>>y&1)for x,y in combinations(ys,2)):continue
  lists.append((m,b))
 def rec(start,rs,d,used,mismatch):
  if len(rs)==6:
   if d==[2]*6 and mismatch==(2,2):yield tuple(rs)
   return
  cnt=6-len(rs)
  for k in range(start,len(lists)):
   m,b=lists[k];vs=nodes(6,m)
   if any(d[z]>=2 for z in vs)or any(d[z]+cnt-1<2 for z in range(6)if z not in vs):continue
   if any(pc(b&old)>1 for old in rs):continue
   h=[pc(m>>(2*j)&3)for j in range(3)];mm=tuple(x+(h[0]+a==2) for x,a in zip(mismatch,h[1:]))
   if max(mm)>2:continue
   dd=[v+(j in vs)for j,v in enumerate(d)]
   yield from rec(k+(pc(m)>1),rs+[b],dd,used,mm)
 return list(rec(0,[],[0]*6,0,(0,0)))


from collections import Counter
def cuspFast(A,F,AA,dom,H,N,Z,trace,rows,groups,cap=550):
 from functools import lru_cache
 n=H+N;A=np.asarray(A,int);F=np.asarray(F,int);gg=np.asarray(groups,int)
 XX=np.zeros((H+6,n),int);XX[:H,:H]=np.eye(H,dtype=int);XX[H:,H:]=np.eye(6,dtype=int)[gg].T
 AX=np.zeros((H+6,n),int);AX[:H,:H]=A;AX[:H,H:]=F.T;AX[H:,:H]=XX[H:,H:]@F;AX[H:,H:]=rows.T
 if np.any(AX@XX.T != XX@AX.T):return False,Counter({'node':0,'asymmetric':1})
 AL=[];offset=[]
 for i,di in enumerate(dom):
  offset.append(len(AL))
  for d in di:AL.append(np.r_[F[i],[(d>>j)&1 for j in range(N)]])
 AL=np.array(AL,int);TBL={}
 for i,j in combinations(range(N),2):
  m=2-int(AA[i,j]);X0=dom[i];Y0=dom[j];k0=[0]*len(X0);k1=[0]*len(Y0)
  for x,a0 in enumerate(X0):
   xy=(a0>>j)&1
   for y,a1 in enumerate(Y0):
    if (a1>>i)&1!=xy or pc(a0&a1)+xy>m:continue
    k0[x]|=1<<y;k1[y]|=1<<x
  TBL[i,j]=k0;TBL[j,i]=k1

 # Two proposed normal endpoints must jointly pass the outside Gram budget after
 # projecting away the fixed named/class totals. Integer rounded coefficients define
 # actual test vectors, independently of floating-point quality.
 sm0=XX.sum(1);d0=14*sm0-AX.sum(1)
 G0=Z*(12*(XX@XX.T)+2*np.outer(sm0,sm0)-AX@XX.T-AX@AX.T)-np.outer(d0,d0)
 w,V0=np.linalg.eigh(G0);on=w>1e-6
 J=np.array([H+j for j in range(N)for h in dom[j]])
 d=14-AL.sum(1)
 C0=Z*(12*XX[:,J]+2*sm0[:,None]-AX[:,J]-AX@AL.T)-np.outer(d0,d)
 YY=(V0[:,on]@((V0[:,on].T@C0)/w[on,None])).T
 L=2048
 while L>1:
  Y=np.rint(L*YY).astype(np.int64)
  absY=max(sum(abs(int(a))for a in row) for row in Y)
  upper=int(max(1,abs(G0).max(),abs(C0).max(),Z*1000))*(absY+L)**2
  if upper<2**61:break
  L//=2
 else:raise ValueError('projection overflow')
 GY=Y@G0
 D=L*L*d*(Z-d)-2*L*np.einsum('ij,ij->i',Y,C0.T)+np.einsum('ij,ij->i',GY,Y)
 cntedge=0
 for i,j in combinations(range(N),2):
  U=slice(offset[i],offset[i]+len(dom[i]));T=slice(offset[j],offset[j]+len(dom[j]))
  GX=Z*(2-AL[U,H+j,None]-AL[U]@AL[T].T)-np.outer(d[U],d[T])
  M2=L*L*GX-L*(Y[U]@C0[:,T]+C0[:,U].T@Y[T].T)+GY[U]@Y[T].T
  ls=TBL[i,j];rs=TBL[j,i];di=D[U];dj=D[T]
  # Ordinary inequalities filter where strict integer checks are worthwhile.
  maybe=(M2.astype(float)**2>np.outer(di.astype(float),dj.astype(float))*(1+1e-12)) | (di[:,None]<0)|(dj[None,:]<0)
  for l,r in zip(*np.nonzero(maybe)):
   l=int(l);r=int(r)
   if ls[l]>>r&1 and (int(di[l])<0 or int(dj[r])<0 or int(M2[l,r])**2>int(di[l])*int(dj[r])):
    ls[l]^=1<<r;rs[r]^=1<<l;cntedge+=1
 if not all(any(v)for v in TBL.values()):return False,Counter({'node':0,'pair-root':1,'det-cuts':cntedge})
 sm=[]
 for i,j in combinations(range(N),2):
  if gg[i]!=gg[j] or not np.array_equal(F[i],F[j])or not np.array_equal(rows[i],rows[j]):continue
  sm.append((i,j))

 # Each pattern specifies the full matching on a physical signed chamber pair.
 # For same-sign cross pairs enforce the exact far-neighbour triangle budgets.
 pats=[]
 for UV,os in BLOCKS:
  entries=[]
  for row in os:
   obj=[sum(1<<l for l,b in enumerate(dom[x])if b>>y&1) for x,y in zip(UV,row)]
   if all(obj):entries.append(obj)
  if not entries:return False,Counter({'no-block':1})
  pats.append((UV,entries))
 def scan(D):
  return [(xy,[o for o in os if all(D[x]&q for x,q in zip(xy,o))]) for xy,os in pats]
 def ac(D,T):
  while T:
   i=T.pop();V=D[i]
   if not V:return False
   s=nodes(len(dom[i]),V)
   for j in range(N):
    if i==j:continue
    tb=TBL[i,j];x=D[j];w=0
    for h in s:
     w|=tb[h]
     if not x&~w:break
    else:
     a=x&w
     if not a:return False
     if x!=a:D[j]=a;T.add(j)

  new=set()
  for xy,os in scan(D):
   if not os:return False
   for w,x in enumerate(xy):
    b=0
    for pp in os:b|=pp[w]
    q=D[x]&b
    if q!=D[x]:
     D[x]=q;new.add(x)
     if not q:return False
  if new:return ac(D,new)
  return True
 cnt=Counter()
 def rankQ(B):
  q=(27*np.eye(len(B),dtype=int)-9*B+1)%7;r=0
  for j in range(len(q)):
   ix=np.flatnonzero(q[r:,j])
   if not len(ix):continue
   i=ix[0]+r;q[[i,r]]=q[[r,i]];z=q[r]*pow(int(q[r,j]),-1,7)%7
   q[r+1:]=(q[r+1:]-q[r+1:,j,None]*z)%7;r+=1
   if r>42:return False
  return True
 def filt(D):
  fixed=[i for i in range(N)if pc(D[i])==1];ids=[H+i for i in fixed];rs=[offset[i]+D[i].bit_length()-1 for i in fixed]
  X=np.vstack([XX,np.eye(n,dtype=int)[ids]]);M=np.vstack([AX,AL[rs]])
  if not np.array_equal(X@M.T,M@X.T):cnt['asymmetric']+=1;return None
  sm=X.sum(1);ds=14*sm-M.sum(1);G=Z*(12*(X@X.T)+2*np.outer(sm,sm)-M@X.T-M@M.T)-np.outer(ds,ds)
  w,V=np.linalg.eigh(G)
  if w[0]<-1e-6:
   y=np.rint(V[:,0]*8192).astype(int)
   if int(y.astype(object)@G@y.astype(object))<0:cnt['partialPSD']+=1;return None
  if len(fixed)==N:
   I=[*range(H),*range(H+6,H+6+N)];B=M[I]
   if not rankQ(B):cnt['rank']+=1;return None
   return set()
  S=[];J=[];la=[]
  for j in range(N):
   if pc(D[j])==1:continue
   for h in nodes(len(dom[j]),D[j]):S.append(offset[j]+h);J.append(H+j);la.append(h)
  B=AL[S];dd=14-B.sum(1);C=Z*(12*X[:,J]+2*sm[:,None]-M[:,J]-M@B.T)-np.outer(ds,dd)
  t=V.T@C;pos=w>1e-6;neg=~pos;coeff=t[pos]/w[pos,None];sc=(coeff*t[pos]).sum(0);nul=(t[neg]*t[neg]).sum(0)if np.any(neg)else np.zeros(len(S));di=dd*(Z-dd)
  bad=np.flatnonzero((sc>di+1e-5)|(nul>1e-5));fl=set()
  for k in bad:
   j=J[k]-H;h=la[k]
   c=-V[:,pos]@coeff[:,k]
   if nul[k]>1e-5:c-=V[:,neg]@t[neg,k]*(di[k]+2)/nul[k]
   y=np.rint(4096*c)
   if not np.all(np.isfinite(y))or max(abs(y))>1e10:continue
   y=y.astype(np.int64);lim=(sum(abs(int(q))for q in y)+4096)**2*int(max(np.max(np.abs(G)),max(abs(C[:,k])),di[k]))
   y1=y.astype(object)if lim>=2**63 else y
   q=int(y1@G@y1)+8192*int(y1@C[:,k])+4096**2*int(di[k])
   if q<0:
    cnt['domainPSD']+=1;fl.add(j);D[j]^=1<<h
    if not D[j]:cnt['empty-domain']+=1;return None

  # Conditional two-profile Gram support with up to three small pivot domains.
  # Gram of L*u_candidate-sum(Y_i*u_i) is physical for ANY integer choice Y.
  J0=np.array(J,dtype=int)-H;B0=AL[S];L0=256;YY=(V[:,pos]@coeff).T
  if not np.all(np.isfinite(YY)) or np.max(abs(YY))*L0>1e11:return fl
  while L0>=1:
   WY=np.rint(L0*YY).astype(np.int64)
   norm=int(abs(WY).sum(axis=1).max());lim=(norm+L0)**2*int(max(1,abs(G).max(),abs(C).max(),Z*1000))
   if lim<2**61:break
   L0//=2
  if L0==0:return fl
  WY2=WY@G
  diag=L0*L0*di-2*L0*np.einsum('ij,ij->i',WY,C.T)+np.einsum('ij,ij->i',WY2,WY)
  live=np.array([bool(D[j]>>h&1)for j,h in zip(J0,la)])
  pools=sorted((pc(D[j]),j)for j in set(J0)if pc(D[j])>1)
  for width,pivot in pools[:3]:
   ii=np.flatnonzero((J0==pivot)&live)
   if len(ii)==0:return None
   # Unidentified nonedges/edges with failed reciprocal pairs are excluded by TBL.
   hit=B0[ii,H+J0] if False else B0[ii][:,H+J0]
   VV=L0**2*(Z*(2-hit-B0[ii]@B0.T)-np.outer(dd[ii],dd))
   VV=VV-L0*(WY[ii]@C+C[:,ii].T@WY.T)+WY2[ii]@WY.T
   # Only inspect floating-negative determinant candidates; always confirm by Python ints.
   bad=(VV.astype(float)**2>np.outer(diag[ii].astype(float),diag.astype(float))*(1+1e-12))|(diag[ii,None]<0)|(diag[None,:]<0)
   for v in np.flatnonzero((J0!=pivot)&live):
    j=int(J0[v]);h=la[v];has=False
    for q1,u0 in enumerate(ii):
     if not (TBL[pivot,j][la[u0]]>>h&1):continue
     if not bad[q1,v] or (int(diag[v])>=0 and int(diag[u0])>=0 and int(VV[q1,v])**2<=int(diag[v])*int(diag[u0])):has=True;break
    if not has:
     D[j]^=1<<h;live[v]=False;fl.add(j);cnt['pairDomainPSD']+=1
     if not D[j]:cnt['empty-domain']+=1;return None
  return fl
 def rec(D,T,sw):
  cnt['node']+=1
  if cnt['node']>cap:return 'limit'
  if not ac(D,T):return False
  while True:
   nf=sum(pc(r)==1 for r in D);U=filt(D)
   if U is None:return False
   if not U:break
   if not ac(D,U):return False
   if nf==sum(pc(h)==1 for h in D):break
  j=min(range(N),key=lambda i:(pc(D[i])if pc(D[i])>1 else 999999))

  groups=sorted([(len(os),k,xy,os)for k,(xy,os)in enumerate(scan(D))if len(os)>1],key=lambda t:(t[0],-len(t[2])))
  if groups:
   nopt,k,xy,os=groups[0]
   if nopt<=pc(D[j])+1 and len(xy)>=4:
    # branch only if at least one endpoint's admissible row changes; otherwise the distinct matchings coincide on all live rows, impossible by construction.
    for opts0 in os:
     dd0=D.copy()
     for x,o in zip(xy,opts0):dd0[x]&=o
     if dd0==D:raise AssertionError('redundant selected pattern')
     out=rec(dd0,set(xy),[])
     if out:return out
    return False
  if pc(D[j])==1:
   K=np.vstack([np.c_[A,F.T],AL[[offset[x]+D[x].bit_length()-1 for x in range(N)]]]);ans=phys(K)
   ans0=ans[0] if isinstance(ans,tuple)else ans;cnt['fullLeaf']+=1;cnt['outside-'+ans0]+=1
   if ans0 in ('r','no-column','no-pair'):return False
   print('UNRESOLVED',ans,[hex(sum(int(v)<<i for i,v in enumerate(row))) for row in K],flush=True);return 'core'
  swap=[(r,s)for r,s in sw if r!=j and s!=j];skip=set()
  for h in nodes(len(dom[j]),D[j]):
   b=dom[j][h]
   if b in skip:continue
   im={b};todo=[b]
   while todo:
    c=todo.pop()
    for r,s in swap:
     if ((c>>r)^(c>>s))&1:
      m=c^(1<<r)^(1<<s)
      if m not in im:im.add(m);todo.append(m)
   skip.update(im);K=D.copy();K[j]=1<<h;keep=[(r,s)for r,s in swap if ((b>>r)^(b>>s))&1==0]
   out=rec(K,{j},keep)
   if out:return out
  return False
 # Explicit labelled perfect matching tickets (blocks 1 and 13). Reuse only immutable CSP tables.
 if IX not in (215,254):
  result=rec([(1<<len(v))-1 for v in dom],set(range(N)),[])
  return result,cnt
 ids=(1,13);known=0
 NOPT=[len(pats[i][1])for i in ids];assert NOPT==([12,7]if IX==215 else [20,20])
 for tick,ts in enumerate(product(*[range(k)for k in NOPT])):
  if tick<DROP or tick%DIV!=PART:continue
  initial=[(1<<len(v))-1 for v in dom]
  for ident,t in zip(ids,ts):
   sites,os=pats[ident]
   for site,bits in zip(sites,os[t]):initial[site]&=bits
  cnt.clear()
  result=rec(initial,set(range(N)),[]) if all(initial) else False
  print("TICKET",IX,tick,ts,result,cnt["node"],flush=True)
  if result is not False: return result,cnt
  if cnt['fullLeaf']:print('EXTERIOR',tick,dict(cnt),flush=True)
  known+=1
 print('COUNT',IX,PART,DIV,known,flush=True)
 return False,cnt

# All 4 actual records, one orbit with a second named labelling.
import json,sys
def run(CC,KEY,OO,cap):
 a,b,G=restore(0,CC,KEY);E=[choices(a,G,i,s)[oo]for (i,s),oo in zip(G,OO) ];m=sum((list(x)for x in E),[]);grp=lambda p:p//6;axis=lambda p:p//12
 def cross(x,y):
  i,j=axis(x),axis(y);s,t=grp(x)%2,grp(y)%2
  if i==j:return s!=t
  I=3<<(4*i+2*(1-s));J=3<<(4*j+2*s);I2=3<<(4*j+2*(1-t));J2=3<<(4*i+2*t)
  if (pc(m[x]&(I|J))==2)!=(s!=t) or (pc(m[y]&(I2|J2))==2)!=(s!=t):return False
  return pc(m[x]&m[y])<=int(s==t)
 Y=[[y for y in range(36)if cross(x,y)]for x in range(36)]
 
 import time
 from collections import Counter

 K=[0]*51 # far 0..11, normal 12..47, root 48..50
 def add(x,y): K[x]|=1<<y;K[y]|=1<<x
 for x in range(12):
  for y in nodes(12,a[x]):add(x,y)
 for x in range(36):
  add(12+x,48+axis(x))
  for f in nodes(12,m[x]):add(f,12+x)
 for i,j in combinations(range(3),2):add(48+i,48+j)
 for x in range(36):
  for j in range(3):
   ys=[y for y in Y[x]if axis(y)==j]
   if len(ys)==1:add(12+x,12+ys[0])
 
 H=15;N=36;Z=48;fg=list(range(12))+list(range(48,51));fam=np.arange(36)//6
 A=np.array([[(K[x]>>y)&1 for y in fg]for x in fg]);F=np.array([[(K[12+x]>>y)&1 for y in fg]for x in range(36)])
 rows=[];dom=[]
 for x in range(36):
  i=axis(x);s=grp(x)%2;v=[0]*6
  for j in range(3):
   if j==i:t=1-s
   else:t=s^(pc(m[x]&((3<<(4*i+2*(1-s)))|(3<<(4*j+2*s))))==2)
   v[2*j+t]=1
  rows.append(v);q=[]
  for P in product(*[[y for y in Y[x]if axis(y)==j]for j in range(3)]):
   new=sum(1<<(12+y)for y in P);known=K[12+x];M=new|known
   if any(pc(M&K[y])>2-(M>>y&1)for y in range(51)if y!=12+x):continue
   if any(pc(K[y]&M)>1 for y in nodes(51,M)):continue
   if any(pc(K[y]&K[z])+(K[y]>>z&1)>=2 and not((known>>y&1) and (known>>z&1))for y,z in combinations(nodes(51,M),2)):continue
   q.append(new>>12)
  if not q:return False,{'empty-initial':1}
  dom.append(q)

 global BLOCKS;BLOCKS=[]
 for g,h in combinations(range(6),2):
  i,ss=divmod(g,2);j,tt=divmod(h,2)
  if i==j and tt==ss:continue
  X=[x for x in range(6*g,6*g+6)if any(grp(y)==h for y in Y[x])]
  Z0=[x for x in range(6*h,6*h+6)if any(grp(y)==g for y in Y[x])]
  assert len(X)==len(Z0)
  if not X:continue
  if i!=j and ss==tt:
   miss=3-i-j;far0=[4*miss+2*ss,4*miss+2*ss+1];good=[]
   for f0 in far0:
    nb=[r for r in nodes(12,a[f0])if r//4!=miss]
    un=[y for y in nb if not any(a[y]>>q&1 for q in nb)]
    assert len(un)%2==0
    aa=sum(any(m[x]>>f0&m[x]>>q&1 for x in range(36))for q in un)
    lim=2-len(un)+aa;good.append([1+len(un)//2-aa+t for t in (0,1)if 2*t<=lim])
  os=[]
  for P in permutations(Z0):
   if not all(y in Y[x]for x,y in zip(X,P)):continue
   if i!=j and ss==tt:
    if any(sum(m[x]>>f0&m[y]>>f0&1 for x,y in zip(X,P))not in gg for f0,gg in zip(far0,good)):continue
   rev=dict(zip(P,X));os.append([*P,*[rev[v]for v in Z0]])
  if not os:return False,{'empty-far-squares':1}
  BLOCKS.append((X+Z0,os))
 return cuspFast(A,F,F@F.T,dom,H,N,Z,None,np.array(rows),fam,cap=cap)
def witness_sets(cc,key):
 A,_,G=restore(0,cc,key);sorts=list(G)
 opts=[choices(A,G,i,s) for i,s in sorts]
 pairs=list(combinations(range(12),2))
 budget=[2-(A[x]>>y&1)-pc(A[x]&A[y]) for x,y in pairs]
 one=sum(1<<t for t,q in enumerate(budget)if q<2)
 def bm(i,s):return sum(1<<x for x in G[i,s])
 def lift(g,opt):
  i,s=sorts[g]; b=sum(1<<t for t,(x,y) in enumerate(pairs)if any((m>>x&m>>y)&1 for m in opt))
  cross=[]
  for j,t in sorts:
   Q=bm(i,-s)|bm(j,s)
   cross.append(tuple(m for m in opt if (pc(m&Q)==2)==(s!=t)) if i!=j else opt)
  return b,cross
 lifts=[[lift(g,opt) for opt in os]for g,os in enumerate(opts)]
 def compatible(g,n,h,r):
  i,s=sorts[g];j,t=sorts[h];b,c=lifts[g][n];d,e=lifts[h][r]
  if b&d&one:return False
  if i==j:return not(b&d)
  X=c[h];Y=e[g];assert len(X)==len(Y)==(2 if s!=t else 4)
  if s!=t:
   Q=bm(i,-s)|bm(j,s)
   return any(all(not(a&z) and (a|z)&Q==Q for a,z in zip(X,P)) for P in permutations(Y))
  return any(all(pc(a&z)<=1 for a,z in zip(X,P)) for P in permutations(Y))
 @lru_cache(None)
 def ok(g,n,h,r):return compatible(g,n,h,r)

 allsets=set()
 def dfs(dom,once,twice,sel):
  if not dom:allsets.add(tuple(sel[g]for g in range(6)));return
  g=min(dom,key=lambda j:len(dom[j]))
  for n in dom[g]:
   b=lifts[g][n][0]
   if b&twice:continue
   D={j:[r for r in dom[j]if ok(g,n,j,r)]for j in dom if j!=g}
   if all(D.values()):dfs(D,once|b,twice|(b&once),{**sel,g:n})
 dfs({g:list(range(len(opt)))for g,opt in enumerate(opts)},0,0,{})
 return A, opts, allsets

REPS=[[9,19,19,21,19,19],[9,19,19,11,21,19],[9,19,19,29,21,19],[9,21,19,10,25,19],[9,21,19,11,11,19],[9,21,19,11,29,19],[9,21,19,16,14,19],[9,21,19,21,9,19],[9,21,19,21,31,19],[9,21,19,29,11,19],[9,21,19,29,29,19],[9,21,19,36,25,19],[9,9,21,21,19,19],[9,9,21,11,21,19],[9,9,21,29,21,19],[9,11,21,10,25,19],[9,11,21,11,11,19],[9,11,21,11,29,19],[9,11,21,16,14,19],[9,11,21,21,9,19],[9,11,21,21,31,19],[9,11,21,29,11,19],[9,11,21,29,29,19],[9,11,21,36,25,19],[9,14,21,11,16,19],[9,14,21,29,16,19],[9,25,21,11,10,19],[9,25,21,29,10,19],[9,25,21,10,24,19],[9,25,21,36,24,19],[9,25,21,11,36,19],[9,25,21,29,36,19],[9,29,21,10,25,19],[9,29,21,11,11,19],[9,29,21,11,29,19],[9,29,21,16,14,19],[9,29,21,21,9,19],[9,29,21,21,31,19],[9,29,21,29,11,19],[9,29,21,29,29,19],[9,29,21,36,25,19],[9,31,21,21,19,19],[9,31,21,11,21,19],[9,31,21,29,21,19],[9,21,9,10,25,21],[9,21,9,11,11,21],[9,21,9,11,29,21],[9,21,9,16,14,21],[9,21,9,21,9,21],[9,21,9,21,31,21],[9,21,9,29,11,21],[9,21,9,29,29,21],[9,21,9,36,25,21],[9,9,11,11,21,21],[9,9,11,29,21,21],[9,11,11,10,25,21],[9,11,11,11,11,21],[9,11,11,11,29,21],[9,11,11,16,14,21],[9,11,11,21,31,21],[9,11,11,29,11,21],[9,11,11,29,29,21],[9,11,11,36,25,21],[9,14,11,11,16,21],[9,14,11,29,16,21],[9,25,11,11,10,21],[9,25,11,29,10,21],[9,25,11,36,24,21],[9,25,11,11,36,21],[9,25,11,29,36,21],[9,29,11,10,25,21],[9,29,11,11,11,21],[9,29,11,11,29,21],[9,29,11,16,14,21],[9,29,11,21,31,21],[9,29,11,29,11,21],[9,29,11,29,29,21],[9,29,11,36,25,21],[9,31,11,21,19,21],[9,31,11,11,21,21],[9,31,11,29,21,21],[9,16,14,10,25,21],[9,16,14,11,11,21],[9,16,14,11,29,21],[9,16,14,16,14,21],[9,16,14,21,31,21],[9,16,14,29,11,21],[9,16,14,29,29,21],[9,16,14,36,25,21],[9,10,25,11,11,21],[9,10,25,11,29,21],[9,10,25,16,14,21],[9,10,25,21,31,21],[9,10,25,29,29,21],[9,24,25,36,24,21],[9,24,25,11,36,21],[9,24,25,29,36,21],[9,36,25,10,25,21],[9,36,25,11,11,21],[9,36,25,11,29,21],[9,36,25,16,14,21],[9,36,25,21,31,21],[9,36,25,29,11,21],[9,36,25,29,29,21],[9,36,25,36,25,21],[9,9,29,29,21,21],[9,11,29,11,11,21],[9,11,29,11,29,21],[9,11,29,16,14,21],[9,11,29,21,31,21],[9,11,29,29,11,21],[9,11,29,29,29,21],[9,11,29,36,25,21],[9,14,29,11,16,21],[9,14,29,29,16,21],[9,25,29,11,10,21],[9,25,29,29,10,21],[9,25,29,36,24,21],[9,25,29,11,36,21],[9,25,29,29,36,21],[9,29,29,10,25,21],[9,29,29,11,11,21],[9,29,29,11,29,21],[9,29,29,16,14,21],[9,29,29,21,31,21],[9,29,29,29,11,21],[9,29,29,29,29,21],[9,29,29,36,25,21],[9,31,29,21,19,21],[9,31,29,11,21,21],[9,31,29,29,21,21],[9,19,31,21,19,21],[9,19,31,11,21,21],[9,19,31,29,21,21],[9,21,31,11,11,21],[9,21,31,11,29,21],[9,21,31,16,14,21],[9,21,31,21,31,21],[9,21,31,29,11,21],[9,21,31,29,29,21],[9,21,31,36,25,21],[11,11,11,11,11,11],[11,11,11,11,11,29],[11,11,16,11,11,14],[11,11,21,11,11,31],[11,11,29,11,11,29],[11,16,14,11,11,29],[11,21,19,11,11,31],[11,21,31,11,11,29],[11,29,11,11,11,29],[11,29,21,11,11,31],[11,29,29,11,11,29],[11,14,11,11,16,29],[11,14,16,11,16,14],[11,14,21,11,16,31],[11,14,29,11,16,29],[11,14,36,11,16,25],[11,19,19,11,21,31],[11,19,31,11,21,29],[11,31,11,11,21,29],[11,31,21,11,21,31],[11,31,29,11,21,29],[11,31,36,11,21,25],[11,11,11,11,29,29],[11,11,21,11,29,31],[11,11,29,11,29,29],[11,16,14,11,29,29],[11,21,19,11,29,31],[11,21,31,11,29,29],[11,29,21,11,29,31],[11,29,29,11,29,29],[11,25,21,11,36,31],[11,11,16,16,14,14],[11,11,21,16,14,31],[11,11,29,16,14,29],[11,16,14,16,14,29],[11,21,19,16,14,31],[11,21,31,16,14,29],[11,29,11,16,14,29],[11,29,16,16,14,14],[11,29,21,16,14,31],[11,29,29,16,14,29],[11,29,36,16,14,25],[11,36,24,16,14,25],[11,36,25,16,14,29],[11,19,19,21,19,31],[11,19,31,21,19,29],[11,31,11,21,19,29],[11,31,21,21,19,31],[11,31,29,21,19,29],[11,31,36,21,19,25],[11,11,21,21,31,31],[11,11,29,21,31,29],[11,11,36,21,31,25],[11,16,14,21,31,29],[11,21,19,21,31,31],[11,21,31,21,31,29],[11,29,11,21,31,29],[11,29,21,21,31,31],[11,29,29,21,31,29],[11,29,36,21,31,25],[11,36,25,21,31,29],[11,29,11,29,11,29],[11,29,21,29,11,31],[11,29,29,29,11,29],[11,14,21,29,16,31],[11,14,29,29,16,29],[11,19,19,29,21,31],[11,19,31,29,21,29],[11,31,21,29,21,31],[11,31,29,29,21,29],[11,11,29,29,29,29],[11,21,19,29,29,31],[11,21,31,29,29,29],[11,29,21,29,29,31],[11,29,29,29,29,29],[11,25,21,29,36,31],[11,25,21,36,24,31],[11,29,21,36,25,31],[14,16,14,16,14,16],[14,16,14,21,31,16],[14,16,14,29,29,16],[14,24,25,36,24,16],[14,24,25,29,36,16],[14,36,25,21,31,16],[14,36,25,29,29,16],[14,36,25,36,25,16],[14,14,29,29,16,16],[14,25,29,36,24,16],[14,25,29,29,36,16],[14,29,29,29,29,16],[14,29,29,36,25,16],[14,21,31,36,25,16],[19,19,19,19,19,19],[19,19,19,31,21,19],[19,21,19,31,29,19],[19,25,21,31,36,19],[19,29,21,31,29,19],[19,31,21,31,21,19],[19,24,25,31,36,21],[19,36,25,31,29,21],[19,25,29,31,36,21],[19,29,29,31,29,21],[19,31,29,31,21,21],[19,19,31,31,21,21],[19,21,31,31,29,21],[21,31,21,31,21,31],[21,31,29,31,21,29],[21,31,36,31,21,25],[21,21,31,31,29,29],[21,29,29,31,29,29],[21,29,36,31,29,25],[21,36,25,31,29,29],[21,25,29,31,36,29],[29,29,29,29,29,29]]
def coverage():
 A,opts,F=witness_sets((7,7,7),8947848)
 assert len(F)==2704 and len(REPS)==255
 ids=[{tuple(sorted(ms)):i for i,ms in enumerate(os)}for os in opts];spect=[]
 for pi in permutations(range(3)):
  for flip in range(2):
   gg=[2*pi[g//2]+(g%2^flip) for g in range(6)]
   for bt in range(64):
    zz=[2*gg[x//2]+(x%2^(bt>>(x//2)&1))for x in range(12)]
    if any(mv(A[x],zz)!=A[zz[x]] for x in range(12)):continue
    ix=[[ids[gg[g]][tuple(sorted(mv(m,zz)for m in ms))]for ms in opts[g]]for g in range(6)]
    spect.append((gg,ix))
 assert len(spect)==12;allR=set()
 for o in REPS:
  orb=set()
  for gg,ix in spect:
   W=[None]*6
   for g in range(6):W[gg[g]]=ix[g][o[g]]
   orb.add(tuple(W))
  assert allR.isdisjoint(orb)
  allR.update(orb)
 assert allR==F
 print('VERIFIED COVERAGE: 2704 labelled allocations, 12 relabellings, 255 disjoint orbits')
def mv(m,perm):return sum(1<<p for i,p in enumerate(perm)if m>>i&1)

if sys.argv[1:]==['coverage']:coverage()
else:
 IX,PART,DIV,DROP=map(int,sys.argv[1:]);ans,cnt=run((7,7,7),8947848,REPS[IX],800000)
 print('STRICT CHECK',IX,ans,cnt,flush=True);assert ans is False
