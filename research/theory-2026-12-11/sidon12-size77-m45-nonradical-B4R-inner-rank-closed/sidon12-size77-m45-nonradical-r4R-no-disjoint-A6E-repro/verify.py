from math import lcm
from fractions import Fraction
import json,sys
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(tA,tB,cA,cB,eA,eB,require_odd=True):
 e=10;hb=1<<e;S=2*hb;n=N//S
 def qa(t):return qgen(t,6,tA)
 def qA(x):return qa((x>>4)&63)^((x&cA).bit_count()&1)^((eB^((x&eA).bit_count()&1)) if x&hb else 0)
 def qB(x):return qgen(x&15,4,tB)^(((x>>4)&cB).bit_count()&1)
 def select(r,t,c):
  Q=lambda x:qgen(x,r,t)
  def dual(v):return (((v&21)<<1)|((v&42)>>1))&((1<<r)-1)
  fs=[];ds=[]
  for v in range(1,1<<r):
   if Q(v)!=1 or sg(c,v)!=1:continue
   u=dual(v)
   f=tuple(x^(v if sg(u,x)<0 else 0) for x in range(1<<r))
   d=tuple(x^(u if sg(v,x)<0 else 0) for x in range(1<<r))
   assert all(Q(x)==Q(f[x]) and sg(f[x],d[y])==sg(x,y) for x in range(1<<r) for y in range(1<<r))
   fs.append(f);ds.append(d)
  if not fs:fs=ds=[tuple(range(1<<r))]
  return fs,ds
 fa,pa=select(6,tA,cB);fb,pb=select(4,tB,cA|eA)
 def parts(g):
  rem=set(range(len(g[0])));O={}
  while rem:
   x=min(rem);w={x};search=[x]
   while search:
    y=search.pop()
    for p in g:
     a=p[y]
     if a not in w:w.add(a);search.append(a)
   assert w<=rem
   rem-=w;O[x]=sorted(w)
  return O
 def combine(A0,B0):
  x={}
  for u in (0,hb):
   for a,A in A0.items():
    for b,B in B0.items():
     z=u+(a<<4)+b;x[z]=[u+(aa<<4)+bb for aa in A for bb in B]
  return x
 GF=fa+fb
 O=combine(parts(fa),parts(fb));P=combine(parts(pa),parts(pb));G=list(O);X=list(P);D=len(X)
 FT={k:[sum(sg(k,j) for j in P[l]) for l in X] for k in G}
 XT={k:[sum(sg(k,j) for j in O[l]) for l in G] for k in X}
 V=[]
 for k in G:
  q0=qB(k);h=int(bool(k&hb))
  for b in (([0,8,-8] if not q0 else [4,-4,12,-12]) if not h else ([6,-2,-10] if not q0 else [-6,2,10])):
   for a in range(-11,14,4):
    if abs(a)+abs(b)<=13 and ((h and not require_odd) or (a%8==1)==qA(k)):V.append((k,a,b))
 L=len(V);J=L+8*D;zero=[0]*J
 def moment(k,pa,pb,kind):
  return [((XT[k][G.index(z)] if kind=='x' else int(z==k))*a**pa*b**pb) for z,a,b in V]+[0]*(J-L)
 def target(k,t):return L+t*D+X.index(k)
 M=[];rhs=[]
 def ub(a,b):M.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-x for x in a],-b)
 for k in G:
  x=k;eq(moment(k,0,0,'f'),n-(x==0))
  for e,n0 in ((0,45),(1,32)):
   for power in range(1,5):
    v=moment(k,power if e==0 else 0,power if e==1 else 0,'f')
    for j,b in zip(X,FT[k]):
     if power==1:v[target(j,e)]=-n*b
     if power==2:v[target(j,e+2)]=-2*n*b
     if power==3:v[target(j,e)]=-(3*n0-2)*n*b;v[target(j,e+4)]=-6*n*b
     if power==4:v[target(j,e+2)]=-(12*n0-16)*n*b;v[target(j,e+6)]=-24*n*b
    cons=n0 if power==2 else 3*n0*n0-2*n0 if power==4 else 0
    eq(v,n*cons-(n0**power if x==0 else 0))
 for k in X:
  x=k
  v=moment(k,2,2,'x')
  ub(v,N*1440-45**2*32**2);ub([-a for a in v],45**2*32**2-N*(832 if x else 1440))
  for e,d0 in ((0,32),(1,45)):
   v=moment(k,1 if e==0 else 2,2 if e==0 else 1,'x')
   p0=45*32**2 if not e else 45**2*32
   ub(v,N*d0-p0)
   v=[-a for a in v];v[target(k,e)]=N*d0;ub(v,p0)
   v=v[:];v[target(k,e)]=N*(d0-2);v[target(k,e+4)]=-2*N;ub(v,p0-2*N)
   v=zero[:];v[target(k,e)]=(45 if not e else 32)//3;v[target(k,e+4)]=1;ub(v,(45 if not e else 32)//3)
   v=zero[:];v[target(k,e+2)]=2*((45 if not e else 32)-2);v[target(k,e+6)]=6;ub(v,990 if not e else 496)
  v=zero[:];v[target(k,2)]=v[target(k,3)]=1;ub(v,0 if x==0 else 1)
  if x==0:
   for i in (6,7):
    v=zero[:];v[target(k,i)]=1;ub(v,0)
 for k in X:
  for e in (0,1):
   v=zero[:];v[target(k,e)]=1;ub(v,1)
 return len(GF),len(G),len(X),M,rhs

from itertools import product
q=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1)+(x>>2&1)+(x>>3&1))&1
def grp():
 GF=[];GP=[]
 for a in product(range(1,16),repeat=4):
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  if len(set(f))!=16 or any(q(x)!=q(f[x]) for x in range(16)):continue
  g=tuple(next(z for z in range(16) if all(sg(z,a[k])==sg(y,1<<k) for k in range(4))) for y in range(16))
  assert all(sg(f[x],g[y])==sg(x,y) for x in range(16) for y in range(16))
  GF.append(tuple(f));GP.append(g)
 assert len(GF)==120
 return GF,GP
from functools import lru_cache
qH=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1))&1
qR=lambda x:qH(x)^int(bool(x&16))
@lru_cache(maxsize=None)
def grpR0():
 GF=[]
 for a in product(range(1,16),repeat=4):
  if any(qH(a[i]^a[j])^qH(a[i])^qH(a[j])!=int((i,j) in ((0,1),(2,3))) for i in range(4) for j in range(i+1,4)):continue
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  assert len(set(f))==16
  g=tuple(f[x&15]^((qH(f[x&15])^qH(x&15)^int(bool(x&16)))<<4) for x in range(32))
  assert len(set(g))==32 and all(qR(g[x])==qR(x) for x in range(32))
  GF.append(g)
 assert len(GF)==720
 return GF


@lru_cache(maxsize=None)
def grpH(which):
 fQ=q if which==2 else qH
 G=[]
 for a in product(range(1,16),repeat=4):
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  if len(set(f))==16 and all(fQ(x)==fQ(f[x]) for x in range(16)):G.append(tuple(f))
 return G



def qgen(z,r,t):
 return (sum(((z>>i)&1)*((z>>(i+1))&1) for i in range(0,r,2))+t*(((z>>(r-2))&1)+((z>>(r-1))&1)))&1
def types(typ):
 rpA=lambda t:[1,3] if not t else [1,16]
 rpB=lambda t:[1,3] if not t else [1,4]
 if typ==1:
  for t in (0,1):
   for c in rpA(1):yield 1,t,0,c,0,0
 else:
  for a,b in product((0,1), repeat=2):
   for c,d in product(rpB(b),rpA(a)):yield a,b,c,d,0,0


from base64 import b64decode
from gzip import decompress

def run(group, body):
 coarse=((1,0,0,1,0,0),(1,1,0,16,0,0))
 fine=[(1,tB,0,cB,ell,d) for tB,cB in ((0,16),(1,1)) for ell,d in product([0,1,3] if tB==0 else [0,1,4],range(2))]
 collections=[(coarse,0,2),(fine,0,6),(fine,6,12)]
 keys,lo,hi=collections[group]
 docs={}
 for t in body.splitlines():
  if not t:continue
  if t.startswith('gzip '):
   t=decompress(b64decode(t[5:])).decode()
  v=json.loads(t);i=v[0];assert i not in docs
  docs[i]=v
 assert set(docs)==set(range(lo,hi))
 for i in range(lo,hi):
  _,k,cert=docs[i];gap,pairs=cert
  assert tuple(k)==keys[i] and gap>0
  nG,nF,nX,M,b=model(*k,require_odd=bool(group))
  cols=[0]*len(M[0]);rhs=0;seen=set()
  for j,v in pairs:
   assert j not in seen and 0<=j<len(M) and v>0
   seen.add(j);rhs+=v*b[j]
   for x,u in enumerate(M[j]):cols[x]+=v*u
  assert min(cols)>=0 and rhs==-gap
  print('EXACT',group,i,tuple(k),nG,nF,nX,len(pairs),gap,flush=True)

if __name__=='__main__':
 from pathlib import Path
 p=Path(__file__).resolve().parent
 for g in range(3):run(g,(p / f'certificates-{g}.txt').read_text())
