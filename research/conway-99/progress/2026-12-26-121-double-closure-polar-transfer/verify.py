from itertools import product, permutations
from math import prod
def wing(E):
 a=[1]*6;b=[1,1,-1,-1,-1,-1]
 u=[1,-1,1,1,-1,-1] if E else [1,-1,1,-1,1,-1]
 v=[u[i]*(1 if i in ((0,1) if E else (2,3)) else -1) for i in range(6)]
 return [tuple(s*x for x in p)for p in zip(a,b,u,v)for s in (1,-1)]
def mask(z):
 a,b,u,v=z
 return {c for c,yn in enumerate((a==b==-1,a==b==1,u==v==-1,u==v==1)) if yn}
def verify(E,F):
 x,y=wing(E),wing(F);M=[[len(mask(p)&mask(q))for q in y]for p in x]
 S=((1,1),(1,-1),(-1,1),(-1,-1));L=[];R=[]
 for s in S:
  L.append([i for i,z in enumerate(x)if (z[0],z[2])==s])
  R.append([i for i,z in enumerate(y)if (-z[0],-z[2])==s])
 assert list(map(len,L))==list(map(len,R))==[3]*4
 n=k=0
 for ww in product(*(permutations(q)for q in R)):
  f={i:j for a,b in zip(L,ww) for i,j in zip(a,b)};n+=1
  if any(M[i][j]+(f[i^1]==j)+(f[i]==(j^1))+(f[i]==j)>2 for i,j in product(range(12),repeat=2)):continue
  if E and F:assert not any(mask(x[i]) and mask(y[f[i]])for i in range(12))
  k+=1
 return n,k
assert verify(True,True)==(1296,256)
assert verify(True,False)==(1296,784)
print('PASS polar-tip 121 transfer: E-E 256/1296, E-D 784/1296; both whole branches remain open')
