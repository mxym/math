from fractions import Fraction as F
from itertools import product
c=[(1,2),(1,5),(2,1),(2,6)];K=[[0,-1,-1,0],[-1,0,0,-1],[-1,0,0,1],[0,-1,1,0]];I=range(4)
assert all(sum(K[i][k]*K[k][j]for k in I)==2*(i==j)for i,j in product(I,repeat=2))
for i,j in product(I,repeat=2):
 s=(3*sum(x*y for x,y in zip(c[i],c[j])))%7
 A=[z for z in range(-8,9)if z%7==s]
 if i==j:assert A==[-6,1,8]
 elif K[i][j]:assert {z*K[i][j]for z in A}=={-5,2}
 else:assert A==[-7,0,7]
 for sign in (-1,1):
  for sign2 in (-1,1):
   realr=sign*sign2*s%7
   sizes={k for k in (3,4,5,6,9,10,11,12,13,16,17,18,19,20)if(k-11)%7==realr}
   if i==j and sign!=sign2:assert sizes=={3,10,17}
   else:assert not sizes&{3,10,17}
for a in range(56):
 b=55-a;u=a*b;n=[a,b,b,a];s=[k+24 for k in n]
 assert sum(n)==110 and 2*sum(s)==412
 B=sum(2*x*t for x,t in zip(n,s)); X=sum(t*t for t in s)
 assert B==17380-8*u and X==13634-4*u
 assert sum(2*n[i]*s[j]for i,j in product(I,repeat=2)if K[i][j])==16*u+10560
 assert 24*(B+X)+2*(32*u+21120)==786576-224*u
 Vmin=0
 for t in s:
  z,r=divmod(t,3);h=33*r
  # 99 integer entries with summed amount 33*t. A minimizing pair cannot differ by two.
  assert 99*z+h==33*t
  Vmin+=4*((99-h)*(F(t,3)-z)**2+h*(F(t,3)-z-1)**2)
 assert Vmin==176*((a%3!=0)+(b%3!=0))>=176
 assert (786576-224*u-Vmin)//56<=14042-4*u
# Coefficient-wise cancellation using a formal basis [B,X,S0,D,C1,J10,Vnorm].
def add(*args):return [sum(x)for x in zip(*args)]
def times(k,x):return [k*v for v in x]
C8_56=[24,0,-16,8,-28,0,0];J3_56=[0,24,24,-16,0,-28,-1]
assert add(C8_56,J3_56)==[24,24,8,-8,-28,-28,-1]
# Cross transfer: 4(S0-D)=32u+21120-7C5; substituting twice leaves -14 C5.
print('PASS four real residue directions, 56 physical populations, exact global depletion identity and integral centroid price')
