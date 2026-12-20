"""Exact two-kernel check for the (3,16) root-system endpoint; default stdlib only."""
from itertools import product
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import sys,json
D=(76,43,32,120);types=((0,4),(1,4),(0,5),(0,3));E=(18,16,2,30);caps=(4,5,3,31)
def dot(x,y): return (x[0]*y[0]+x[1]*y[1]+3*x[2]*y[2])%7
V=[(t,a,v)for t,(p,q)in enumerate(types)for a in (range(1,4)if p else(0,))for v in product(range(7),repeat=3)if any(v)and dot(v,v)==(p-q)%7]
def key(x,y):
 t,a,v=x;u,b,w=y;r=dot(v,w);z=next((j for j in range(1,7)if all(i*j%7==k for i,k in zip(v,w))),0)
 if t>u:t,u=u,t;z=pow(z,-1,7)if z else 0
 elif t==u:z=min(z,pow(z,-1,7))if z else 0
 return t,u,r,z,int(bool(a and a==b))
def cs(t,k):
 if t==1:return F((k+1)**2-121*int(k%2==0),484)
 assert k%2==0
 return F((k//2-5)*(k//2+6),242)
def psd(A):
 n=len(A);prev=1;sg=[]
 for i in range(n):
  d=A[i][i]
  if d<=0:return False
  sg.append(d)
  for j in range(i+1,n):
   for k in range(j,n):
    u=A[j][k]*d-A[i][k]*A[i][j];v,r=divmod(u,prev);assert not r;A[j][k]=A[k][j]=v
  prev=d
 return True
def fieldkeys():
 H=[[key(x,y)for y in V]for x in V];K=sorted(set(k for row in H for k in row));idx={k:j for j,k in enumerate(K)}
 return [[idx[k]for k in row]for row in H],K
def check(fp,quick=False):
 X=json.loads(Path(fp).read_text());S=X['den'];rho=F(*X['rho']);w=(1+rho,F(1),2+rho,rho);H,C=fieldkeys();L=len(C);assert len(X['Q'])==2 and all(len(o)==L for o in X['Q'])
 rs=[];s=float('inf')
 for t in range(4):
  a=next(k for k,x in enumerate(V)if x[0]==t);A=defaultdict(list)
  for i,h in enumerate(H[a]): A[h].append(i)
  orb=list(A.values());rs.append(len(orb))
  for o in X['Q']:
   T=[]
   for J in orb:
    r=[sum(o[H[J[0]][y]]for y in I)for I in orb]
    if not quick:
     for x in J[1:]:assert all(sum(o[H[x][y]]for y in I)==v for I,v in zip(orb,r))
    T.append([v*len(J)for v in r])
   assert all(T[i][j]==T[j][i]for i in range(len(T))for j in range(i))
   if not psd(T):return False,None
 alpha=[F(a,S)for a in X['alpha']];assert len(alpha)==4 and all(j>=0 for j in alpha)
 ex=[];eq=[[]for t in range(4)]
 for i,(t,u,r,z,h)in enumerate(C):
  for k in range(-120,121):
   if k*k>D[t]*D[u] or k%11!=10 or k%7!=(2*r)%7 or k%2!=h:continue
   if (t==2 or u==2)and k not in (-34,-12,10,32):continue
   if t==u==2 and z!=1 and r not in(1,5):continue
   if k*k==D[t]*D[u]and t==u and z!=1:continue
   y=F(44*X['Q'][0][i]+k*X['Q'][1][i],44*S)+w[t]*w[u]-(alpha[t]*cs(t,k)+alpha[u]*cs(u,k))/2
   if t==u and z==1 and(h or t!=1):eq[t].append(y)
   else:ex.append(y)
 R=max([0]+ex);B=[max(F(0),max(v)-R)for v in eq];T=[(alpha[t]*(E[t]+cs(t,D[t]))+caps[t]*B[t]+99*R)/w[t]for t in range(4)]
 if not quick:print('sphere size',len(V),'orbital parameters',L,'radial orders',rs,'; dimensions checked (two each).');print('offdiag slack',R,'; cert upper',max(T),'=',float(max(T)),' required>=',39+57*rho,flush=True)
 return True,max(T)
def gen(rho):
 import numpy as np
 r=F(rho);f='double14-schur316lo-0-'+str(float(r))+'.npz';a=np.load(f);x=a['x'];K=a['keys'].tolist();N=len(K);S=10**8
 for pad in (300,1000,3000,10000,30000,100000):
  Q=[[round(x[i+j*N]*S)+pad*(t==u and z==1 and(h or t!=1)) for i,(t,u,g,z,h)in enumerate(K)]for j in range(2)]
  data=dict(den=S,rho=[r.numerator,r.denominator],alpha=[round(v*S)for v in x[2*N+1:2*N+5]],Q=Q)
  p='double14-Schur316-'+str(float(r))+'.json';Path(p).write_text(json.dumps(data,separators=(',',':'))+'\n')
  ok,t=check(p,True);print('pad',pad,ok,float(t)if t else None,flush=True)
  if ok:break
 if ok:check(p)
if __name__=='__main__':
 if len(sys.argv)>2:gen(sys.argv[2])
 else:
  ok,t=check(sys.argv[1]);assert ok and t<39+57*F(*json.loads(Path(sys.argv[1]).read_text())['rho'])
