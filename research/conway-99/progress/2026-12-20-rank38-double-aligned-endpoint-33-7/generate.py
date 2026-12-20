"""Exact doubly-aligned 39-site input, marked split pairs in dimension five. Produces JSON for the Node star checker. Python 3.9+, NumPy only. No data download."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
import numpy as np,sys

def lcm(a,b):return a*b//gcd(a,b)

def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b

def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]

def inv(A):
 n=len(A);t=[[F(v) for v in row]+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if t[j][i]);t[j],t[i]=t[i],t[j]
  h=t[i][i];t[i]=[a/h for a in t[i]]; r=t[i]
  for j in range(n):
   if j!=i and t[j][i]:
    v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],r)]
 den=reduce(lcm,(a.denominator for r in t for a in r[n:]),1)
 return den,[[int(a*den) for a in r[n:]] for r in t]

def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t

def submatrix(A,p):return [[A[i][j] for j in p] for i in p]

def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc

def dots(v,n):return [(v>>i)&1 for i in range(n)]

def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv

def triH(pi):
 A=[0]*39
 def edge(a,b):
  assert a!=b and not(A[a]>>b&1);A[a]|=1<<b;A[b]|=1<<a
 for a,b in combinations(range(3),2):edge(a,b)
 for q in range(3):
  for i in range(12):
   edge(q,3+12*q+i)
   if i%2==0:edge(3+12*q+i,4+12*q+i)
 for i in range(12):edge(3+i,15+i);edge(15+i,27+i);edge(27+i,3+pi[i])
 return A

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)

def fastbank(pi):
 A=triH(pi);n=39;H=matrix(A);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H;assert np.min(K)>=0
 pairs=[[v for v in combinations(range(3+12*j,15+12*j),2) if (v[0]-3)//2!=(v[1]-3)//2] for j in range(3)]
 ops=[]
 for s,d,u in [(-9,27,1),(11,44,-2)]:
  T=intmat(A,s,d,u);p=psd_profile(T);assert len(p)==36
  p=np.array(p);op=np.array([i for i in range(n) if i not in p]);D,J=inv(submatrix(T,p));J0=np.zeros((39,39),dtype=object);J0[np.ix_(p,p)]=np.array(J,dtype=object)
  # diagonal gap polynomial alpha + sum linear[p] + sum two[p,q]
  one=J0.sum(1);alpha=(d+u)*D-u*u*one.sum();lf=-2*u*s*one-s*s*J0.diagonal();sq=-2*s*s*J0
  # omitted-column consistency: a mass plus six row contributions
  T=np.array(T,dtype=object);Z=J0@T[:,op]
  ox=u*(Z.sum(0)-D); oz=s*(Z-D*np.eye(n,dtype=int)[:,op])
  ops.append((alpha,lf,sq,ox,oz,u,s,D,J0))
 vals=[];wc=[];qs=[]
 for pair in pairs[0]:
  ix=np.array([pair+b+c for b in pairs[1] for c in pairs[2]],dtype=int)
  ok=np.ones(len(ix),dtype=bool)
  for i,j in combinations(range(6),2):ok &= K[ix[:,i],ix[:,j]]>0
  ix=ix[ok]; v=np.zeros((len(ix),39),np.int16);v[np.arange(len(ix))[:,None],ix]=1;ix=ix[(v@(H+I)<=2).all(1)]
  q=[]
  for a,f,ss,ox,oz,*_ in ops:
   norm=a+f[ix].sum(1)
   for i,j in combinations(range(6),2):norm+=ss[ix[:,i],ix[:,j]]
   mask=(norm>=0)&(oz[ix].sum(1)+ox==0).all(1)
   ix=ix[mask];q=[z[mask] for z in q]+[norm[mask]]
  vals.extend(ix.tolist());qs.extend(zip(*[r.tolist() for r in q]))
 W=np.array(vals,dtype=np.int64);V=np.zeros((len(W),39),dtype=np.int16);V[np.arange(len(W))[:,None],W]=1
 M=intmat(A,-1,3,4);P,_,_=p7(M);r=len(P);dsc=gramrank(M)[1];M0=submatrix(M,P);_,_,uu=p7([r0+[int(i==j) for j in range(r)] for i,r0 in enumerate(M0)])
 J=np.array([u[r:] for u in uu],dtype=np.int16);U=4-V[:,P];Y=U@J%7;nr=(-np.sum(Y*U,axis=1))%7
 return A,H,W,V,np.array(qs,dtype=object),ops,pairs,U,Y,nr,dsc

def exportstar(s,orb):
 import json
 z=json.load(open(sys.argv[1]));ir=int(sys.argv[2]);i,j,k=next(t for t in z['basis'] if t[0]==ir);case={'pi':z['pi'],'h':z['all'][i],'h2':z['all'][j],'h3':z['all'][k]};pi=tuple(case['pi']);orbit_size=1;bank=fastbank(pi);A,H,W,V,Q,ops,pairs,U,Y,nr,dsc=bank;p=p7(intmat(A,-1,3,4))[0];h=np.r_[np.zeros(3,dtype=int),case['h']];h2=np.r_[np.zeros(3,dtype=int),case['h2']]
 ok=V@h%7==0;W=W[ok];V=V[ok];Q=Q[ok];U=U[ok];Y=Y[ok];nr=nr[ok];h3=np.r_[np.zeros(3,dtype=int),case['h3']];aobs=(-V@h2)%7+7*((-V@h3)%7)
 options=[]
 for si in range(3,39):
  cp=[j for j in np.where(H[si])[0]if j>=3 and (j-3)//12!=(si-3)//12]
  if len(cp)==2 and not H[cp[0],cp[1]]:
   sizes=[int(np.sum(V[:,si]*V[:,c])) for c in cp]; options.append((sizes[0]*sizes[1],int(V[:,si].sum()),si))
 if s<0:s=min(options)[2]
 rank,disc=gramrank(intmat(A,-1,3,4));assert rank==33 and disc in range(1,7)
 idx=np.flatnonzero(V[:,s]);w=W[idx];v=V[idx];y=Y[idx];n=len(idx);wide=np.zeros((n,39),dtype=int);wide[:,p]=y
 K=(12*np.eye(39,dtype=np.int16)+2-H-H@H)[s]
 def enc(q):
  ret=[[],[]]
  for v0 in q:
   m=sum(1<<int(i) for i in np.flatnonzero(v0));ret[0].append(m%2**32);ret[1].append(m//2**32)
  return ret
 cap=[u for u in bits(A[s]) if u>=3 and (u-3)//12!=(s-3)//12]; assert len(cap)==2 and H[cap[0],cap[1]]==0 and K[cap[0]]==K[cap[1]]==1
 assert not np.any(V[idx,cap[0]]*V[idx,cap[1]])
 oneK=(K==1)
 data={'s':s,'caps':cap,'idx':idx.tolist(),'w':w.tolist(),'nr':nr[idx].tolist(),'K':K.tolist(),'Y':wide.tolist(),'base':(4*y.sum(1)%7).tolist(),
    'mask':enc(v),'sat':enc(v@(H+np.eye(39,dtype=int))>=2),'one':enc(np.array([oneK.astype(int)])),'forms':[]}
 for k,(_,lf,sq,_,_,unit,sc,dd,J0) in enumerate(ops):
  # Pair off = (unit+e*sc)dd -unit * sum(t_i)-sc*sum t_i[contact(j)], t_i=(unit+sc v_i)J0.
  # Quantize outwards with at most 7 units of uncertainty upon summing 7 terms.
  t=(unit+sc*v).astype(object)@J0;z0=dd*unit-unit*t.sum(1);z1=z0+dd*sc;lin=-sc*t;qs=Q[idx,k]
  bw=max(max(abs(int(a)).bit_length() for a in ar.flat) for ar in (z0,z1,lin,qs));S=1<<max(0,bw-18)
  data['forms'].append({'z0':(z0//S).astype(int).tolist(),'z1':(z1//S).astype(int).tolist(),'f':(lin//S).astype(int).tolist(),'q':((qs+S-1)//S).astype(int).tolist(),'eps':0 if S==1 else 7})
 capmin=min(cap,key=lambda z:int(V[:,z]@V[:,s].astype(np.int64)))
 group=[tuple(range(39))] # intentionally no cap quotient; fixed centre cannot be exchanged for a cap endpoint
 assert group
 mp={tuple(z):i for i,z in enumerate(W)};tt=set(np.flatnonzero(V[:,s]*V[:,capmin]).tolist());oc=[]
 while tt:
  u=min(tt);o={mp[tuple(sorted(f[y] for y in W[u]))] for f in group};assert o<=tt;tt-=o;oc.append((u,len(o)))
 assert sum(k for _,k in oc)==int(V[:,capmin]@V[:,s].astype(np.int64))
 od=3*np.eye(39,dtype=np.int64)-H+4;rest=[i for i in range(39) if i not in p];beta=(4-v[:,rest]-y@od[np.ix_(p,rest)])%7
 bp=[] # one more old dependency at rank 35; no isotropic Gram pivot is assumed
 for col in range(len(rest)):
  if np.any(beta[:,col]):bp=[col];break
 data['old_extra']=aobs[idx].astype(int).tolist()
 data['rank']=rank;data['disc']=disc;data['orb']=orb;data['pi']=pi;data['orbit_size']=orbit_size
 assert int(np.max(aobs))>0
 data['classes']=oc;data['capmin']=capmin
 print(json.dumps(data,separators=(',',':')))

exportstar(-1,1)
