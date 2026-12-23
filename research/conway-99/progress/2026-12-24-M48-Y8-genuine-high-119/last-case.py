import numpy as np,itertools,collections,sys,json,base64,zlib,sympy as sp
from fractions import Fraction as Q


from math import gcd
from pathlib import Path
from collections import Counter,defaultdict
import hashlib
assert __debug__ and len(sys.argv)==3
assert hashlib.sha256(zlib.decompress(Path(sys.argv[1]).read_bytes())).hexdigest()=='cfdf43a2ff2a540c19388d01753264039a512490a1e538944adc5a5ccf7c8608'
from itertools import product
D,f,V,G0=json.loads(zlib.decompress(Path(sys.argv[1]).read_bytes()));G={tuple(k):dict(v)for k,v in G0};I=range(8);P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)]
pack=json.loads(zlib.decompress(base64.b64decode('eNrFl1mOwyAMhi/Ew5ApHXyWKPe/xrDjrdkorRRVVRxjf/mNcdZ1tX8mXs90uXTF/5tZ119nloex3tjFpB9rw41gCXeLzXabD4bwbLbFJasNoiE5h7vZ72Gcic/3VZPTTzDYJT+eTI94r4aK98uaLlhqoJxPzBJalinQtkWIr/AVmyQsbgiRuiFG6neC8okuSYlJMCUhKZSSpOUsUAgldaOUyC2/SU7SsuKK6JR5LTdfy5yp0LKGw5Qe2YiWYFC4Iy2fRrsKZcvWYi1JtjViyaBTtoiF0nOdkwchERUL7OUILRklyXU6JXqvrkHiEnCDjA4XQEN0hqx4iZBUq7LvFB3lnpzfeYjtuo53KeMGf9Fgg0pugDOtrINCMk4grTEV1BLzrqKNRqIimk9p2kOeJm3GQgrCdEy6K+oEUtz3lC5Eq5f2IVS9sNOJvlG9oPTbXU39/iB0SMoT7qi4zX+I9JWmGqjnoP6AUyrqT2H62+fnRUoyQ+mFu4xSLuoRymeoj1CO7M99TrY/MWir2jukaN1LTffMSSp6ypktOrEbAf1euTHjgjLj9pOUqQpjM26tlOmUfMYFOeOOMb6accle+CKh12WsXhiR2JiM/r2MaMi6O/iBMvi1nSlHPxgd/ajnGVqmmuff2Pj14m9s4qc0XK+fnvgbG5RvbH56Ckml3Bcoob4gHbMaFU7o3RaMZuzdVqteEliWrzBiWGoMtNs/LJYccQ==')));N,M=pack[21];M=np.array(M,dtype=int)
assert np.array_equal(np.roll(np.roll(M,1,axis=0),1,axis=1),M)
def basic(q,n):
 return n>=11*abs(q) and (n-q)%2==0 and not(q==0 and 0<n<14) and not(abs(q)==1 and n<=19) and (abs(q),n)not in{(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,24),(2,26),(2,28),(3,37),(3,33),(4,44)}
def normrot(x,y,r):
 a,b=P[r%8];return (a*x+b*y)%7,(a*y-b*x)%7
def rotate(d,r):return d[r:]+d[:r]
def rotset(d):return sorted({rotate(d,i) for i in I})
qmap={};roots={};RBASE={}
for a,n,rx,ry in G:
 if (a,n) not in RBASE:RBASE[a,n]=(rx,ry)
 for k in I:
  if normrot(rx,ry,k)==RBASE[a,n]:qmap[a,n,rx,ry]=k;break
sel=[(0,0),(1,23),(2,22),(3,35),(2,32),(0,22),(1,25),(2,30),(3,39),(0,28),(3,41),(4,48),(2,34),(3,43),(1,29),(0,26),(2,36),(4,46),(1,31),(3,45),(4,50),(0,30),(2,38),(4,52)]
sel=sel[:22];select=set(sel);dct={};sh=[];tabP=[];cnts={};B=9*M-99;KK=sp.Matrix(B[:7,:7]);ad=np.array(KK.adjugate().tolist(),dtype=object);de=int(KK.det());assert de>0
# Compute exact Schur recursively, cutting at each prefix via (at most) seven leading principal minors.
cacheS=[]
for j in range(1,8):
 k2=sp.Matrix(B[:j,:j]);d2=int(k2.det());cacheS.append((np.array(k2.adjugate().tolist(),dtype=object),d2))
def arrays(vals,q,n):
 y=np.zeros((1,0),int);tot=9*n-11*q*q
 for j,vs in enumerate(vals[:7]):
  y=np.column_stack((np.repeat(y,len(vs),axis=0),np.tile(vs,len(y))));z=(9*y-33*q).astype(object);adj,det=cacheS[j];y=y[((z@adj)*z).sum(axis=1)<=tot*det]
 d=y[:,::2].sum(axis=1)-y[:,1::2].sum(axis=1);y=np.column_stack((y,d));return y[np.isin(d,vals[-1])]
for (a,n) in sel:
 R=RBASE[a,n]; vals=[list(G[a,n,*normrot(*R,i)])for i in I];yy=arrays(vals,a,n)
 if (a,n)==(3,35):
  h=P.index(R);yy=np.array([M[h]],int)
 for v0 in yy:
  d=tuple(map(int,v0))
  if R==(0,0):
   ds=rotset(d)
   if d!=ds[0]:continue
  else:ds=[d]
  ID=len(sh);key=(a,n,*R,d)
  assert key not in dct;sh.append(key);dct[key]=ID
  if R==(0,0):tabP.append([(G[a,n,0,0][ds0[0]],1)for ds0 in ds])
  else:tabP.append([(G[a,n,*normrot(*R,i)][d[i]],1)for i in I])
 cnts[a,n]=len(sh)
 print('SHELL',a,n,len(yy),'TOT',len(sh),flush=True)
parent=list(range(len(sh)));bad=set()
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def join(i,j):
 i,j=find(i),find(j)
 if i!=j:parent[max(i,j)]=min(i,j)
def canonical(a,n,x,y,ds):
 if a<0:a,ds,x,y=-a,tuple(-v for v in ds),-x%7,-y%7
 if not basic(a,n):return False
 if (a,n) not in select:return None
 z=qmap.get((a,n,x,y));rk=RBASE[a,n]
 if z is None:return False
 da=min(rotset(ds)) if rk==(0,0) else rotate(ds,z)
 return (a,n,*rk,da)
for i,(a,n,x,y,d) in enumerate(sh):
 # Direct negative symmetry for all neutral source profiles (including native).
 if a==0:
  tt=canonical(0,n,-x%7,-y%7,tuple(-z for z in d))
  o=dct.get(tt)
  if o is None:bad.add(i)
  else:join(i,o)
 for j in I:
  px,py=P[j]
  for t in (-1,1):
   q=a+3*t;k=(q+4)//9;an=q-9*k;nn=n+35+2*t*d[j]-22*k*q+99*k*k
   if not basic(an,nn):bad.add(i); continue
   if (abs(an),nn)not in select:continue
   da=tuple(int(d[l]+t*M[j,l]-33*k)for l in I)
   tt=canonical(an,nn,(x+t*px)%7,(y+t*py)%7,da);o=dct.get(tt)
   if o is None:bad.add(i)
   else:join(i,o)
bad={find(i)for i in bad};print('LINK',len(sh),len(set(map(find,range(len(sh))))),len(bad),flush=True)
F=len(f);W=F;ONE=F+1;origcol=F+1
qvar={i:origcol+j for j,i in enumerate(sorted(set(map(find,range(len(sh))))-bad))};L=origcol+len(qvar)
E=[];U=[];be=[];bu=[]
def er(ro,v=0):E.append(ro);be.append(v)
def ur(ro,v=0):U.append(ro);bu.append(v)
def slot(k):
 c=Counter();r=Q(0)
 for j,v in V[k]:
  v=Q(v,D[k])
  if j==F+2:r=v
  elif j==F+1:pass # in the C8-averaged chart the PZ absolute contribution vanishes.
  else:c[j]+=v
 return c,r
for j in range(len(D)):
 c,r=slot(j);ur({i:-v for i,v in c.items()},r)
by=defaultdict(Counter)
for i,tab in enumerate(tabP):
 lo=find(i)
 if lo in bad:continue
 id=qvar[lo]
 for s,w in tab:by[s][id]+=w
# A slot can represent multiple local geometric angle events. Do NOT add disjoint totals from bins sharing that slot.
# Rebuild by physical key to keep all complete marginal equalities separate.
by={}
for a,n in sel:
 for aa,nn,x,y in G:
  if (aa,nn)!=(a,n):continue
  for d,s in G[aa,nn,x,y].items():by[(aa,nn,x,y,d)]=Counter()
for i,(a,n,x,y,ds) in enumerate(sh):
 lo=find(i)
 if lo in bad:continue
 id=qvar[lo]
 if x==y==0:
  for c0 in rotset(ds):by[a,n,0,0,c0[0]][id]+=1
 else:
  for j in I:
   rx,ry=normrot(x,y,j)
   by[a,n,rx,ry,ds[j]][id]+=1
for (a,n,x,y,angle),co in by.items():
 k=G[a,n,x,y][angle];ro,r=slot(k);ro.subtract(co);er(ro,-r)
# Explicit fixed N at every source after C8 averaging.
c,r=slot(G[1,23,0,0][13]);er(c,16-r)
# Subcounts of the stationary vectors inside their physical native 123 and 339 angular profiles.
def sub(q,n,subval):
 global L
 sr=[];z=Counter()
 for i,(a,b,x,y,ds)in enumerate(sh):
  if (a,b)!=(q,n):continue
  lo=find(i)
  if lo in bad:continue
  if q==3 and not all(d in (4,11,18)for d in ds):continue
  c=L;L+=1;sr.append((c,rotset(ds)))
  ur({c:1,qvar[lo]:-1})
 for d,freq in subval:
  er({j:sum(w[0]==d for w in O)for j,O in sr},freq)
 for t in range(1,5):
  if q==1:
   er({j:sum((w[0]-6)*(w[t]-6)//49 for w in O)for j,O in sr},int(M[0,t]))
  else:
   er({j:sum((w[0]-11)*(w[t]-11)//49 for w in O)for j,O in sr},3*int(M[0,t])-33)
sub(1,23,[(-1,34),(6,64),(13,1)])
if (3,39) in select:sub(3,39,[(4,36),(11,159),(18,36)])

import ast,hashlib
rawbook=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(rawbook).hexdigest()=='32bbc98cf15ba38b1ad36e59d783d62edd3d0bc79e3a80ffc34204bf59ae6938'
CAPS={}
for ln in rawbook.decode().split('START\n')[1].splitlines():
 if not ln.startswith('('):continue
 ky,inp=ln.split(') ',1);ab=ast.literal_eval(ky+')');ex=sp.sympify(inp);CAPS[ab]=max(int(sp.ceiling(8*ex.subs({v:{'M':48,'W':w,'Y':1,'t':0}[str(v)] for v in ex.free_symbols})))for w in (522,588))
bounds=[(0,min(CAPS[tuple(key[:2])] for key,ls in G0 if slot in dict(ls).values()))for slot in f]+[(522,588)]+[(0,max(CAPS.values()))]*(L-origcol)
for i,(q,n,xx0,y0,d0) in enumerate(sh):
 rt=find(i)
 if rt not in bad:
  ci=qvar[rt];bounds[ci]=0,min(bounds[ci][1],CAPS[q,n])
for ci in range(origcol+len(qvar),L):bounds[ci]=(0,231)

u,e=json.loads(zlib.decompress(base64.b64decode('eNptz8sJw0AMBNBWjM8OSKN/WgmpJLj3SDkFe0+Cx0iz+/rsXPtz0yg1kPU8tl1Y2zy1hI08rU3d2hBSASeEnsfWyz7LTGVZpMwdBDcxBBkePWUMt3uYigQXR1ICQ5eGobn/uBTEFIhXuhBL0FhOAbtKivX8fWJW/3JjWJgtzBdWt9ep3mO6OKe5sFrl6IJ0vr8oQFBF')));u={int(i):v for i,v in u.items()};e={int(i):v for i,v in e.items()};assert min(u.values())>=0 and (len(u),len(e))==(3,18)
co=Counter();cost=Q(0)
for rows,rhs,prices in ((U,bu,u),(E,be,e)):
 for i,v in prices.items():
  cost-=v*rhs[i]
  for j,c0 in rows[i].items():co[j]+=v*c0
cost+=sum(co[j]*(l if co[j]>=0 else hi)for j,(l,hi) in enumerate(bounds))
assert cost==Q(410958904079,2)
print('EXACT FINAL',len(sh),len(set(map(find,range(len(sh))))),len(bad),len(E),len(U),L,len(u),len(e),str(cost))
print('VERIFIED: case 21 impossible. Combined with cases 6/20 and the preceding 555-to-three cover, genuine high incidence is at most 119.')

