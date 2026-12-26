from fractions import Fraction as F
from itertools import combinations,product
from math import lcm
from pathlib import Path
import gzip
def cert(z,A,force=False):
 G=[[F(z[i][j]-16*((A[3+i]>>(3+j))&1))for j in range(18)]for i in range(18)]
 I=list(range(18));T=[[F(i==j)for i in I]for j in I];N=[r[:]for r in G];pos=[];r=0
 while r<18:
  k=next((k for k in range(r,18)if N[k][k]<0),None)
  if k is not None:return ('negative',r,0)
  k=next((k for k in range(r,18)if N[k][k]>0),None)
  if k is None:
   if any(N[i][j]for i in range(r,18)for j in range(r,18)):return ('offdiag',r,0)
   break
  if k!=r:
   N[k],N[r]=N[r],N[k];T[k],T[r]=T[r],T[k]
   for q in N:q[r],q[k]=q[k],q[r]
  p=N[r][r];pos.append(p)
  for a in range(r+1,18):
   c=N[a][r]/p
   if c:
    T[a]=[x-c*y for x,y in zip(T[a],T[r])]
    for j in range(r+1,18):N[a][j]-=c*N[r][j]
  for a in range(r+1,18):N[a][r]=N[r][a]=0
  r+=1
 bs=[tuple(1 if j in v else -1 for j in range(6))for v in combinations(range(6),3)]
 # dark group corrected sign on second half; projective sign choice on its first site
 W=[tuple([*d[:3],*[-x for x in d[3:]],*x,*y]) for d,x,y in product(bs,repeat=3)if d[0]==1]
 ds=[lcm(*(v.denominator for v in row)) for row in T];Z=[[int(x*c) for x in row]for row,c in zip(T,ds)]
 D=lcm(*(p.numerator*c*c for p,c in zip(pos,ds)));C=[112*D*p.denominator//(p.numerator*c*c)for p,c in zip(pos,ds)];V=[]
 for s in W:
  x=[sum(a*b for a,b in zip(row,s))for row in Z]
  if any(x[r:]):continue
  q=sum(t*a*a for t,a in zip(C,x))
  if q<=46*D:V.append((s,x,46*D-q))
 print('rank',r,'legal',len(V),flush=True)
 adj=[0]*len(V)
 for i,(s,x,rx)in enumerate(V):
  for j,(t,y,ry)in enumerate(V[:i]):
   sg=sum(a*b for a,b in zip(s,t))
   if abs(sg)!=2:continue
   ip=sum(k*a*b for k,a,b in zip(C,x,y))
   if min(abs(d*D-ip)for d in (sg,-6,6))**2<=rx*ry:adj[i]|=1<<j;adj[j]|=1<<i
 def go(mask,n):
  if n>=11:return True
  todo=mask;order=[];b=[];k=0
  while todo:
   t=todo;k+=1
   while t:
    bit=t&-t;i=bit.bit_length()-1;t&=~bit;todo&=~bit;t&=~adj[i];order.append(i);b.append(k)
  for i,k in zip(reversed(order),reversed(b)):
   if k+n<11:return False
   if go(mask&adj[i],n+1):return True
   mask^=1<<i
  return False
 return ('undecided' if go((1<<len(V))-1,0) else 'cap10',r,len(V))
