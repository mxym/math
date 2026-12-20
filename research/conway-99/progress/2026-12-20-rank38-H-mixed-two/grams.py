import sys, numpy as np
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from det import read,build,split
from itertools import combinations
r=read();H=next(x for x in r if x[6]=='3');D=[x for x in r if x[6]=='2'];p=Path('.')
def inverse(a):
 a=a.copy()%7;k=0;ix=[]
 for j in range(a.shape[1]):
  ii=np.flatnonzero(a[k:,j])
  if not len(ii):continue
  s=k+ii[0];a[[s,k]]=a[[k,s]];v=a[k]*pow(int(a[k,j]),-1,7)%7;a=(a-a[:,j,None]*v)%7;a[k]=v;k+=1;ix.append(j)
 return ix,a
for j,t in enumerate(D):
 if j==11:continue
 f=p/('pair-%02d.txt'%j)
 if not f.exists():continue
 z=iter(map(int,f.read_text().split()));sides=[]
 for side in range(2):
  d=next(z);W=np.array([next(z)for i in range(d*18)]);P=np.array([next(z)for i in range(18*18)]);m=next(z);X=[tuple(next(z)for u in range(3))for _ in range(m)];G=[next(z)for i in range(18*18)]
  sides.append(np.array([np.isin(np.arange(18),a)for a in X],dtype=int))
 M=build(H[8:],t[8:]);rk,dt,sg=split(M);assert rk==30 and sg=='-'
 ix,_=inverse(M);A=M[np.ix_(ix,ix)];_,B=inverse(np.c_[A,np.eye(rk,dtype=int)]);iv=B[:rk,rk:];assert np.array_equal(A@iv%7,np.eye(rk,dtype=int))
 X=[]
 for side,S in enumerate(sides):
  Z=np.zeros((len(S),39),dtype=int);a=3+18*side;Z[:,a:a+18]=S;X.append(Z[:,ix])
 l,r0=X;w=np.full(rk,4);parts=[np.array([w@iv@w%7]),-l@iv@w%7,-r0@iv@w%7,l@iv@l.T%7,r0@iv@r0.T%7,l@iv@r0.T%7]
 with (p/('pair-%02d.gram'%j)).open('wb')as o:
  for q in parts:o.write(np.array(q,dtype=np.uint8).tobytes())
