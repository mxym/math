import itertools,numpy as np
from collections import Counter
def board(edges):
 # p,q,h,z=0..3; four leaves ph,pz,qh,qz=4..7; T0,1,2=8..10; a0..2 on p side, b0..2 q side, each misses T_i
 a=np.zeros((17,17),dtype=int)
 def edge(i,j):a[i,j]=a[j,i]=1
 for i,j in itertools.product(range(2),range(2)):
  edge(i,2+j);edge(i,4+2*i+j);edge(j+2,4+2*i+j)
 for i,j in itertools.product(range(2),range(3)):
  v=11+i*3+j;edge(i,v)
  for t in range(3):
   if t!=j:edge(t+8,v)
 for i,j in edges:edge(11+i,14+j)
 b=[1,1,-1,0,-1,-1,-1,-1,-1,-1,-1]+[0]*6
 c=[1,1,0,-1,-1,-1,-1,-1,-1,-1,-1]+[0]*6
 return a,np.array(b),np.array(c)
def heads():
 pp=[(i,j)for i,j in itertools.product(range(3),repeat=2)if i!=j];gn=[(sg,p)for sg in(0,1)for p in itertools.permutations(range(3))]
 def rel(xs,g):
  sg,p=g
  return tuple(sorted((p[y],p[x])if sg else(p[x],p[y])for x,y in xs))
 for i in range(64):
  es=tuple(pp[j]for j in range(6)if i>>j&1)
  if es!=min(rel(es,g)for g in gn):continue
  a,b,c=board(es);h=a@a;mg=np.triu((h>2-a)&~np.eye(17,dtype=bool),1)
  if mg.any():continue
  yield es,a,b,c
