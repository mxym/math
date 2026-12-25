from itertools import product, combinations_with_replacement
from functools import cache
import sys
def maxclique(A,base=2):
 assert all(not(A[i]>>i&1) for i in range(len(A)))
 best=0;nodes=0
 def rec(P,d):
  nonlocal nodes,best
  nodes+=1
  order=[];col=[];M=P;k=0
  while M:
   avail=M;k+=1
   while avail:
    one=avail&-avail;i=one.bit_length()-1
    order.append(i);col.append(k);M^=one;avail=(avail^one)&~A[i]
  for i,k in zip(reversed(order),reversed(col)):
   if d+k<=best:return
   q=P&A[i]
   if q:rec(q,d+1)
   elif d+1>best:best=d+1
   P^=1<<i
 rec((1<<len(A))-1,0)
 return best+base,nodes

def solve(S):
 best=7;nodes=0
 for a,b in combinations_with_replacement(S,2):
  c=5
  det=(1+2*a*b*c-a*a-b*b-c*c)%7
  assert det
  iv=pow(det,-1,7)
  adj=((1-c*c,b*c-a,a*c-b),(b*c-a,1-b*b,a*b-c),(a*c-b,a*b-c,1-a*a))
  for u,v in ((1,1),(1,3),(3,1),(3,3)):
   # ambient 5D is square determinant; even allowing both determinants here is safe
   if det*u*v%7 not in (1,2,4):continue
   def cov(x):
    return tuple(iv*sum(i*j for i,j in zip(row,x))%7 for row in adj)+(u*x[3]%7,v*x[4]%7)
   A=[]
   for pri in product(S,repeat=3):
    for z,w in product(range(7),repeat=2):
     x=pri+(z,w);f=cov(x)
     if sum(a*b for a,b in zip(x,f))%7==1:A.append((x,f))
   E=[sum(1<<i for i,(y,h)in enumerate(A) if sum(c*d for c,d in zip(f,y))%7 in S)for x,f in A]
   k,n=maxclique(E,3);best=max(best,k);nodes+=n
   pass
 assert best==12 and nodes==24605;print('three widths clique 12;',nodes,'nodes')

from math import comb
def T(x,b):q,r=divmod(x,b);return b*q*(q-1)//2+q*r
def phys(n,t):
 return min(2*comb(n,2)+T(4*n,8-x)+T(4*n,8-y)+T(3*n,22-t+x+y)+T(3*n,49-t+x+y)for x in range(5)for y in range(5)if 0<=t-x-y<=19)
def twodistance():
 # Remaining clique after orienting the equiangular 5D neighbors; also the two-apex t15 code.
 S=(1,2);n=6;best=4;nodes=0
 for eta in ((1,1),(3,3)):
  j=2;det=(n*n-j*j)%7;iv=pow(det,-1,7)
  def ip(U,V):
   a,b,x,y=U;c,d,z,w=V
   return (iv*(n*(a*c+b*d)-j*(a*d+b*c))+eta[0]*x*z+eta[1]*y*w)%7
  pts=[v for a,b in product(S,repeat=2)for x,y in product(range(7),repeat=2)for v in [(a,b,x,y)]if ip(v,v)==n]
  A=[sum(1<<i for i,w in enumerate(pts)if ip(v,w)in S)for v in pts]
  k,l=maxclique(A);best=max(k,best);nodes+=l
 assert best==6
 print('two-width base clique 6;',nodes,'nodes')
def fano():
 pts=list(product(range(7),repeat=3));e=(1,0,0)
 def q(v):return (v[0]**2+v[1]**2+3*v[2]**2)%7
 def sub(v,w):return tuple(x-y for x,y in zip(v,w))
 S=(1,2,4)
 pts=[v for v in pts if q(v)in S and q(sub(v,e))in S]
 A=[sum(1<<i for i,w in enumerate(pts)if q(sub(v,w))in S)for v in pts]
 k,n=maxclique(A);assert len(pts)==89 and k==10 and n==1966
 print('Fano norm-distance clique 10;',n,'nodes')
def main():
 assert (1-3)**4*(1+4*3)%7 not in (1,2,4) # 5 vectors have nonsquare determinant
 assert (4**3*12)%7 not in (1,2,4)
 twodistance();solve((3,4,5));fano()
 cap={0:36,9:17,10:16,11:14,12:13,13:12,14:10}
 for t,k in cap.items():
  n=k+1
  assert phys(n,t)+sum(T(n,z)for z in (2,7,12,105,196))>7*comb(n,2)
 for t,k in ((10,8),(11,8),(12,7),(13,6),(14,6)):
  assert phys(k+1,t)>6*comb(k+1,2)
 print('PASS all-color, no018, all-source and physical rectangle caps')
if __name__=='__main__':main()
