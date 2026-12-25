"""Exact rank-38 mixed good/bad four-zone + two-step signed-Sidon prices."""
from math import isqrt
from functools import cache
from fractions import Fraction as F
def up(n,d=1):return -((-n)//d)
def T(n,k):
 if not k:return 0 if n==0 else 10**15
 q,r=divmod(n,k);return k*q*(q-1)//2+r*q
@cache
def D(m,b):
 return min(T(x,4)+T(16*m+2*b-x,20)+T(8*m+4*b-x,20)+T(9*m-5*b+x,51)for x in range(4*m+1))-7*m*(m-1)-b*(m-1)+T(b,2)
@cache
def old(m,b,j):
 n=max(0,up(4*D(m,b)-3*m+2*b,42),up(D(m,b),12),
       up(4*D(b,b)-b,42), up(2*D(b,b)-b,20) if j>=10 else 0,
       up(b*(b-1),15) if b>=10 else 0,
       b-5-int(b==6 or (b==7 and j==9)),
       up((m-1)*(5*b-m),70) if m>=15 else 0,up(11*m-201,8),
       up(m+3*b-29,2),up(2*m+4*b-47,3),up(3*m+5*b-66,4),up(3*m+7*b-76,5))
 return n
# (j, denominator, coefficient m, coefficient b, per-root subtraction)
CUTS=((9,5,4,15,208),(9,4,5,14,244),(10,15,13,40,564),(10,4,5,14,240),
      (11,1,1,3,44),(11,2,3,8,146))
def compatible(m,b,n,j):
 if n<old(m,b,j):return False
 req=D(m,b);g=m-b
 for c in range(min(n,isqrt(3*m*n)//2)+1):
  y=max(0,T(2*c,m)-n+c)
  if y>n-c:continue
  for p in range(min(c,g*(g-1)//2)+1):
   w=T(2*p,g)
   if w+y>n-c:break
   t=12 if j==11 else 10
   if (19-j)*n+(j-8)*c+p-(t-j)*w-((15 if p else 16)-j)*y>=req:return True
 return False
def tail(d,a,c,k):
 # scale 260: quadratic = 7d(14m²+8mb+29b²)-2470dm-3120(am+cb-k).
 assert 196*d*64>=2470*d+3120*a
 f=98*d*64**2-(2470*d+3120*a)*64+3120*k;e=56*d*64-3120*c
 assert 4*203*d*f>=e*e
def reduced(m,b,x):
 return (x*x/4+(16*m+2*b-x)**2/20+(8*m+4*b-x)**2/20+(9*m-5*b+x)**2/51)/2-7*m*m-b*m+b*b/4
QCUTS=((9,5,1,9,123),(9,4,2,9,156),(9,4,1,6,86),
       (10,9,2,17,237),(10,2,1,5,86),(11,4,1,8,114),(11,2,1,5,85))
def cok(m,b,q,j):
 if q<0:return False
 g=m-b
 for c in range(max(0,old(m,b,j)-q),min(m*(m-1)//2,q+m//2)+1):
  if 4*c*c>3*m*(q+c):continue
  y=max(0,T(2*c,m)-q)
  if y>q:continue
  for p in range(min(c,g*(g-1)//2)+1):
   w=T(2*p,g)
   if w+y>q:break
   if (19-j)*q+11*c+p-((12 if j==11 else 10)-j)*w-((15 if p else 16)-j)*y>=D(m,b):return True
 return False
def qtail(d,a,c,k):
 # D<=12N<=24Q+6m in a triangle-free cheap graph.
 assert 196*d*64>=4030*d+6240*a
 e=56*d*64-6240*c;f=98*d*64**2-(4030*d+6240*a)*64+6240*k
 assert 4*203*d*f>=e*e
def main():
 # Prove the quadratic identity at a rational basis and an arbitrary offset via polynomial unisolvence.
 from itertools import product
 for m,b,h in product(map(F,range(3)),repeat=3):
  x=(36*m+14*b)/13
  assert reduced(m,b,x+h)==F(7,260)*(14*m*m+8*b*m+29*b*b)+F(377,2040)*h*h
 for j,d,a,c,k in CUTS:
  tail(d,a,c,k); mx=-10**5; improved=0
  for m in range(64):
   for b in range(m+1):
    n=(a*m+c*b-k-1)//d
    mx=max(mx,a*m+c*b-d*old(m,b,j))
    if n<old(m,b,j):continue
    improved+=1
    assert not compatible(m,b,n,j),(j,d,a,c,k,m,b,n)
  print(f'j={j}: {d}N≥{a}B+{c}H−{k*4158}; direct strengthened fibers={improved}; baseline intercept={mx}')
 for j,d,a,c,k in QCUTS:
  qtail(d,a,c,k)
  for m in range(64):
   for b in range(m+1):
    q=(a*m+c*b-k-1)//d
    assert not cok(m,b,q,j),(d,a,c,k,m,b,q)
  print(f'j={j}: {d}Q≥{a}B+{c}H−{k*4158}')
 for B,H in ((50000,20000),(85000,0),(63159,42106),(90000,60000),(100000,75000)):
  print(B,H,[(j,max(0,max(up(a*B+c*H-k*4158,d)for j0,d,a,c,k in CUTS if j0<=j)),max(0,H-9*4158,max(up(a*B+c*H-k*4158,d)for j0,d,a,c,k in QCUTS if j0<=j)))for j in (9,10,11)])
 print('PASS exact mixed physical accounting, all six faces, whole range m>=0')
if __name__=='__main__':main()
