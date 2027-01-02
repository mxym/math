"""Exact checker, no third-party Python packages."""
from pathlib import Path
import sys, tempfile,subprocess,json,gzip,base64
from fractions import Fraction
from math import gcd
from functools import cache,reduce
from itertools import permutations,combinations
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from node import *
def loadproof(g):
 j=P/('prices'+str(g)+'.txt')
 return {int(k):v for k,v in json.loads(gzip.decompress(base64.b85decode(''.join(j.read_text().split())))).items()}
@cache
def autos():
 D=[v>>8 for v in G[:8]];out=[]
 for orient,R in enumerate([D,G[8:]]):
  for p in permutations(range(8)):
   W=[bm(p[j]for j in bits(v))for v in D]
   if set(W)!=set(R):continue
   q=[R.index(w)for w in W]
   u=tuple(z+8*orient for z in q)+tuple(z+8*(1-orient)for z in p)
   assert all(bm(u[t]for t in bits(G[i]))==G[u[i]]for i in range(16));out.append(u)
 assert len(set(out))==len(out)==16
 return out
@cache
def xform(t):return tuple(bm(u[k]for k in bits(t))for u in autos())
@cache
def cover(t):
 pos=bits(t);X={j//8 for j in pos};Y={j%8 for j in pos}
 assert len(X)==len(Y)==2 and len(pos)==4
 return bm(X)+256*bm(Y)
def reps(data,expected):
 domain=set()
 for r in data:
  if 'checked'in r:continue
  m,*ts=map(int,r.split());k=(m,tuple(sorted(map(cover,ts))));assert k not in domain;domain.add(k)
 assert len(domain)==expected
 rem=domain.copy();O=[]
 for k in sorted(domain):
  if k not in rem:continue
  m,c=k;orb={(min(v,v^65535),tuple(sorted(xform(t)[i]for t in c)))for i,v in enumerate(xform(m))}
  assert orb<=rem and k==min(orb);rem-=orb;O.append(k)
 assert not rem
 return O
def qmatrix():
 K=[[27*int(i==j)-9*(G[i]>>j&1)+1 for j in range(16)]for i in range(16)]
 A=[[Fraction(u)for u in k]+[Fraction(int(i==j))for j in range(16)]for i,k in enumerate(K)]
 for i in range(16):
  r=next(j for j in range(i,16)if A[j][i]);A[i],A[r]=A[r],A[i];d=A[i][i];A[i]=[u/d for u in A[i]]
  for j in range(16):
   if j==i:continue
   z=A[j][i];A[j]=[v-z*t for v,t in zip(A[j],A[i])]
 Q=[[int(v*235*63)for v in a[16:]]for a in A]
 assert all(sum(K[i][k]*Q[k][j]for k in range(16))==14805*int(i==j)for i in range(16)for j in range(16));return Q
Q=qmatrix()
@cache
def qdot(m,a,b):
 return sum(Q[i][j]*(1 if (m>>i^m>>j)&1==0 else -1)for i in bits(a)for j in bits(b))
def neg(m,c):
 L=[[235*(2+14*int(i==j))-qdot(m,a,b)for j,b in enumerate(c)]for i,a in enumerate(c)]
 while L:
  if any(r[i]<0 or r[i]==0 and any(r)for i,r in enumerate(L)):return True
  k=next((i for i,r in enumerate(L)if r[i]>0),None)
  if k is None:return False
  a=L[k];p=a[k];X=[i for i in range(len(L))if i!=k]
  L=[[L[i][j]*p-a[i]*a[j]for j in X]for i in X]
  z=reduce(gcd,(u for r in L for u in r),0)
  if z>1:L=[[u//z for u in r]for r in L]
 return False
def run(g):
 ct={12:(4480,280),11:(59568,3780)}[g];prices=loadproof(g)
 with tempfile.TemporaryDirectory()as td:
  b=Path(td)/'front';subprocess.run(['g++','-std=c++17','-O2',str(P/'wide.cpp'),'-o',b],check=True)
  f=Path(td)/'records'
  with f.open('w')as t:subprocess.run([b,str(g)],stdout=t,check=True)
  with f.open()as t:O=reps(t,ct[0])
 assert len(O)==ct[1];J=[];cols=0;gap=10**20
 for i,(m,c)in enumerate(O):
  if neg(m,c):continue
  j=i if g==12 else len(J);J.append(j)
  b,A=model(c,m);p=[0]*len(b)
  for k,v in prices[j]:assert p[k]==0;p[k]=v
  assert all(sum(p[k]*v for k,v in a.items())>=0 for a in A)
  z=-sum(u*v for u,v in zip(p,b));assert z>0;gap=min(z,gap);cols+=len(A)
 assert set(J)==set(prices) and len(J)=={12:22,11:606}[g]
 print('PASS',g,'families',ct,'Gram survivors',len(J),'exact columns',cols,'min',gap)
if __name__=='__main__':run(int(sys.argv[1])if len(sys.argv)>1 else 12)
