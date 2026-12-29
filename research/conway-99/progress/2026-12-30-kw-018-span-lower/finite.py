"""Exact integer squares of two explicit signed test matrices. No eigenvalue approximation."""
from itertools import product
from math import gcd
from functools import reduce
from fractions import Fraction as F
def bank():
 dot=lambda u,v:sum(a*b for a,b in zip(u,v))%7
 neg=lambda u:tuple(-a%7 for a in u)
 x=(2,0,0,0,0,0);P=[a for a in product(range(7),repeat=6)if dot(a,a)==4];assert len(P)==16856
 def rel(x,y):
  if x==y:return 7
  if x==neg(y):return 8
  return dot(x,y)
 rep={};rx=[]
 for z in P:
  k=rel(x,z);rep.setdefault(k,z);rx.append(k)
 assert len(rep)==9;seeds={1:[0,0,417,208,-208,-417,0,10000,-10000],6:[0,283,0,-200,200,0,-283,10000,-10000]};out={8:(1,[1]*9)}
 for k,w in seeds.items():
  q=[sum(w[j]*w[rel(z,rep[t])]for z,j in zip(P,rx))for t in range(9)];g=reduce(gcd,q);q=[a//g for a in q]
  assert q[7]>0 and q==[-q[i]for i in (0,6,5,4,3,2,1,8,7)];out[k]=(-1,q)
 assert out[1][1]==[0,0,25534161,12767089,-12767089,-25534161,0,612820528,-612820528]
 assert out[6][1]==[0,226400,0,-160089,160089,0,-226400,8004450,-8004450]
 return out
def rows(r,N,a,v,d,B):
 def h(t,m):
  x=F(t,18);p,q=F(1),x
  if not m:return p
  for j in range(1,m):p,q=q,((2*j+d-2)*x*q-j*p)/(j+d-2)
  return q
 for i,(sg,k)in B.items():
  for m in (1,2,4):
   if (-1)**m!=sg:continue
   q=[F(vv,k[7])for vv in k]
   val=N+2*sum(h(t,m)*q[t%7]*c for t,c in a.items())
   for t in(3,4,10):val+=2*h(t,m)*(q[7 if t%7==4 else 8]-q[t%7])*v['c',t]
   r[f'natHarm/{(d,i,m)}']=val
if __name__=='__main__':print('PASS exact 16856-site square table',bank())
