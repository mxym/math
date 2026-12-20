"""Construct the exact rank-38 star bank for an arbitrary triangle neighbourhood.
Input JSON: {"maps":[PtoQ,QtoR,RtoP],"site":integer 3..38}; each map is a 0-based permutation on twelve wing sites, and all three wing mate matchings are consecutive pairs. Requires real PSD and physical near-pair admissibility, finite rank 35 or 36, and a site not lying in a transversal triangle. Input assertions flag out-of-scope or invalid inputs; never treat failure as an exclusion by the star search. Dependency: NumPy.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
from collections import Counter
def lcm(a,b):return a*b//gcd(a,b)
def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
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
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0

import numpy as np, sys, json
from itertools import permutations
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

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)

def fastbank(A):
 n=39;H=matrix(A);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H;assert np.min(K)>=0
 pairs=[[v for v in combinations(range(3+12*j,15+12*j),2) if (v[0]-3)//2!=(v[1]-3)//2] for j in range(3)]
 ops=[]
 for s,d,u in [(-9,27,1),(11,44,-2)]:
  T=intmat(A,s,d,u);p=psd_profile(T);assert p is not None and len(p)<=36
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
def build(ar):
 assert len(ar)==3 and all(sorted(m)==list(range(12)) for m in ar)
 a=[0]*39
 def edge(i,j):
  assert i!=j and not a[i]>>j&1
  a[i]|=1<<j;a[j]|=1<<i
 for i,j in combinations(range(3),2):edge(i,j)
 for h,m in enumerate(ar):
  for i,z in enumerate(m):
   edge(h,3+12*h+i)
   if not i%2:edge(3+12*h+i,4+12*h+i)
   edge(3+12*h+i,3+12*((h+1)%3)+z)
 return a

def graph_sym(ar):
 I=range(12)
 touch={}
 for i,m in enumerate(ar):
  j=(i+1)%3;touch[i,j]=m;touch[j,i]=[m.index(h) for h in I]
 for ang in permutations(range(3)):
  t01,t12,t20=[touch[ang[j],ang[(j+1)%3]] for j in range(3)]
  for axis in permutations(range(6)):
   for signs in product(range(2),repeat=6):
    f=tuple(2*axis[i//2]+((i&1)^signs[i//2]) for i in I);g=[-1]*12;h=[-1]*12
    for i,j in enumerate(ar[0]):g[j]=t01[f[i]]
    if any(g[i^1]!=(g[i]^1) for i in I):continue
    for i,j in enumerate(ar[1]):h[j]=t12[g[i]]
    if any(h[i^1]!=(h[i]^1) or t20[h[i]]!=f[ar[2][i]] for i in I):continue
    yield tuple(ang)+tuple(3+12*ang[j]+k for j,T in enumerate([f,g,h]) for k in T)

def exportstar(s,AR):
 H0=build(AR); assert eligible(H0); bank=fastbank(H0);A,H,W,V,Q,ops,pairs,U,Y,nr,dsc=bank
 M=intmat(A,-1,3,4);gen=[j for j in range(39) if j not in (3,15,27)];p0=p7(submatrix(M,gen))[0];p=[gen[j] for j in p0];r=len(p);assert r in (35,36)
 B=submatrix(M,p);_,dsc,_=p7(B);q=p7([row+[int(i==j) for j in range(r)] for i,row in enumerate(B)])[2];inv7=np.array([row[r:] for row in q],dtype=np.int16)
 U=(4-V[:,p]);Y=U@inv7%7;nr=(-np.sum(Y*U,axis=1))%7;zz=[j for j in gen if j not in p];oldpair=(4-V[:,zz]-Y@np.array(M,dtype=np.int16)[np.ix_(p,zz)])%7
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
 data={'s':s,'rank':r,'diag':1 if dsc in (1,2,4) else 3,'oldpair':(oldpair[idx,0] if zz else np.zeros(len(idx),dtype=np.int16)).tolist(),'caps':cap,'idx':idx.tolist(),'w':w.tolist(),'nr':nr[idx].tolist(),'K':K.tolist(),'Y':wide.tolist(),'base':(4*y.sum(1)%7).tolist(),
    'mask':enc(v),'sat':enc(v@(H+np.eye(39,dtype=int))>=2),'one':enc(np.array([oneK.astype(int)])),'forms':[]}
 for k,(_,lf,sq,_,_,unit,sc,dd,J0) in enumerate(ops):
  # Pair off = (unit+e*sc)dd -unit * sum(t_i)-sc*sum t_i[contact(j)], t_i=(unit+sc v_i)J0.
  # Quantize outwards with at most 7 units of uncertainty upon summing 7 terms.
  t=(unit+sc*v).astype(object)@J0;z0=dd*unit-unit*t.sum(1);z1=z0+dd*sc;lin=-sc*t;qs=Q[idx,k]
  bw=max(max(abs(int(a)).bit_length() for a in ar.flat) for ar in (z0,z1,lin,qs));S=1<<max(0,bw-18)
  data['forms'].append({'z0':(z0//S).astype(int).tolist(),'z1':(z1//S).astype(int).tolist(),'f':(lin//S).astype(int).tolist(),'q':((qs+S-1)//S).astype(int).tolist(),'eps':0 if S==1 else 7})
 capmin=min(cap,key=lambda z:int(V[:,z]@V[:,s].astype(np.int64)))
 group=[f for f in graph_sym(AR) if {f[s],f[capmin]}=={s,capmin}]
 assert group
 mp={tuple(z):i for i,z in enumerate(W)};tt=set(np.flatnonzero(V[:,s]*V[:,capmin]).tolist());oc=[]
 while tt:
  u=min(tt);o={mp[tuple(sorted(f[y] for y in W[u]))] for f in group};assert o<=tt;tt-=o;oc.append((u,len(o)))
 assert sum(k for _,k in oc)==int(V[:,capmin]@V[:,s].astype(np.int64))
 data['classes']=oc;data['capmin']=capmin
 print(json.dumps(data,separators=(',',':')))

import itertools
from itertools import permutations, product
from collections import Counter
def parts(n,lo=1):
 if not n:yield ()
 for r in range(lo,n+1):
  for a in parts(n-r,r):yield (r,)+a
def mat(segments):
 N=12;p=list(range(N));q=list(range(N));off=0
 for r in segments:
  for i in range(r):
   x=off+2*i;y=x+1;z=off+2*((i+1)%r)
   p[x]=y;p[y]=x;q[y]=z;q[z]=y
  off+=2*r
 return tuple(p),tuple(q)
def match(p=tuple(range(12)),m=()):
 if not p:yield m;return
 for j in range(1,len(p)):
  v=p[j]
  yield from match(p[1:j]+p[j+1:],m+((p[0],v),))
def invs(M):
 a=[None]*12
 for i,j in M:a[i]=j;a[j]=i
 return tuple(a)
def coords(A,B):
 seen=set();parts=[]
 for i in range(12):
  if i in seen:continue
  l=[];j=i
  while j not in seen:
   l.extend([j,A[j]]);seen.add(j);seen.add(A[j]);j=B[A[j]]
  parts.append(l)
 return sorted(parts,key=lambda x:(len(x),min(x)))
def auts(arr):
 starts=[];o=0
 for k in arr:starts.append(o);o+=2*k
 opts=[tuple(p for p in permutations(range(len(arr))) if all(arr[i]==arr[j] for i,j in enumerate(p)))][0]
 for sigma in opts:
  for offsets in product(*(range(2*k) for k in arr)):
   f=[]
   for i,k in enumerate(arr):
    b=starts[sigma[i]];z=offsets[i];t=z
    for j in range(2*k):
     f.append(b+t)
     if not j%2:t^=1
     else:t=(t+1 if t%2 else t-1)%(2*k)
   yield tuple(f)
def conj(c,f):
 a=[-1]*12
 for i,j in enumerate(c):a[f[i]]=f[j]
 return tuple(a)
def standardize(a,b,c):
 ps=coords(a,b);sections=tuple(len(x)//2 for x in ps)
 f=[-1]*12
 for j,i in enumerate(k for rr in ps for k in rr):f[i]=j
 eq=mat(sections);assert (conj(a,f),conj(b,f))==eq
 return sections,conj(c,f)
def concomp(abc,start):
 s={start};q=[start]
 while q:
  i=q.pop()
  for p in abc:
   if p[i] not in s:s.add(p[i]);q.append(p[i])
 return s
def components(abc):
 seen=set(range(12));all=[]
 while seen:
  c=concomp(abc,min(seen));seen-=c;all.append(tuple(sorted(c)))
 return all
def good(abc):
 for c in components(abc):
  for mask in range(1,2**(len(c)-1)):
   s={c[j] for j in range(len(c)-1) if mask>>j&1}
   if sum(p[i] not in s for p in abc for i in s)<3:return False
 return True
M=tuple(invs(q) for q in match());canon={};tab=[]
for t in parts(6):
 a,b=mat(t);g=list(auts(t));seen=set(M)
 while seen:
  c=min(seen);ix=len(tab);tab.append((a,b,c));o={conj(c,f) for f in g};assert o<=seen;seen-=o
  for z in o:canon[t,z]=ix
seen=set(range(len(tab)));sh=[]
while seen:
 i=min(seen);abc=tab[i];o={canon[standardize(*p)] for p in permutations(abc)};assert o<=seen;seen-=o;sh.append((i,abc,len(o),good(abc)))
print('all',len(tab),'S3',len(sh),'admissible by component 3edge',len([0 for i,a,m,ok in sh if ok]),Counter(tuple(sorted(map(len,components(a)))) for i,a,m,ok in sh if ok))
def shell(abc):
 # physical triangle labels are P indices: Q/R fibres use explicit re-pairings
 _,B,C=abc
 def rel(a):
  q=[-1]*12;k=0
  for i,j in enumerate(a):
   if i<j:q[i]=k;q[j]=k+1;k+=2
  return q
 q=rel(B);r=rel(C);return [q,[r[q.index(i)] for i in range(12)],[r.index(i) for i in range(12)]]
def fold(ar):
 a=mat((6,))[0];b=tuple(ar[0].index(ar[0][i]^1) for i in range(12));h=[ar[1][j] for j in ar[0]];c=tuple(h.index(h[i]^1) for i in range(12));return (a,b,c)
fixture=[[8,4,11,5,2,0,10,3,6,9,7,1],[0,5,2,4,1,8,9,7,10,6,3,11],[5,1,4,6,7,11,9,10,3,8,0,2]]
abc=fold(fixture);ix=min(canon[standardize(*p)] for p in permutations(abc));print('fixture',ix,good(abc),[len(c) for c in components(abc)])

aa=[];out=[]
for ix,abc,m,ok in sh:
 if not ok:continue
 ar=shell(abc);A=build(ar);assert eligible(A)
 rank,disc=gramrank(intmat(A,-1,3,4));rr=tuple(len(psd_profile(intmat(A,k,l,u)) or []) for k,l,u in [(-9,27,1),(11,44,-2)])
 AK=[[sum(int(a[i]==j) for a in abc) for j in range(12)] for i in range(12)];LK=[[3*int(i==j)-AK[i][j] for j in range(12)] for i in range(12)]
 r12,d12=gramrank(LK);assert rank==25+r12 and (disc in (1,2,4))==(d12 in (1,2,4))
 aa.append([ix,tuple(sorted(map(len,components(abc)))),rank,disc,m,rr,ar]);out.append((rank,disc in (1,2,4),rr))
print('rank census',Counter(out))
for a0 in aa:print('ROW',json.dumps(a0,separators=(',',':')),flush=True)
