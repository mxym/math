from itertools import product
from math import ceil
from fractions import Fraction as F
def run():
 V=[v for v in product(range(7),repeat=4) if (sum(x*x for x in v)+2*v[3]**2)%7==2 and next((i for i in v if i),0)in(1,2,3)]
 n=len(V);assert n==175
 K=[[(0,1,2,-4,4,-2,-1)[(sum(a*b for a,b in zip(v,w))+2*v[3]*w[3])%7]for w in V]for v in V]
 I=[[int(i==j)for i in range(n)]for j in range(n)]
 sq=lambda X:[[x*x for x in r]for r in X]
 def mult(A,B):
  rows=list(zip(*B));return [[sum(map(int.__mul__,x,y))for y in rows]for x in A]
 def sh(A,B,c):return [[x+c*y for x,y in zip(a,b)]for a,b in zip(A,B)]
 def zero(A):return all(not any(r) for r in A)
 assert all(x[i]==2 for i,x in enumerate(K));assert all(sum(x*x for x in r)==1134 for r in K)
 K2=mult(K,K);assert zero(mult(sh(K2,K,21),sh(sh(K2,K,-28),I,-1372)))
 M=[m for m in range(n//2+1)for a in range(n-2*m+1)if 28*m-21*a==350 and 3528*m+441*a==198450];assert M==[50]
 B=[[t-6 for t in row]for row in sq(K)];B2=mult(B,B)
 # (B-84I)(B+21I)(B-28I)(B+196I)
 assert zero(mult(sh(sh(B2,B,-63),I,-1764),sh(sh(B2,B,168),I,-5488)))
 b=max(D for r in range(1,76) for D in range(r,r+45)
  if D-r+ceil(F(256*max(0,2*r-D),336+6*max(0,2*r-D)))<=44)
 assert b==98
 print('PASS 175 projective directions; 75 positive, 100 negative; largest squared-kernel centered eigenvalue <=84; ordinary count <=',b)
if __name__=='__main__':
 if not __debug__:raise ValueError('assertions required')
 run()
