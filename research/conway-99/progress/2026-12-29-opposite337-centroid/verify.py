from fractions import Fraction as F
from itertools import product
from math import comb,ceil
def solve(A,b):
 a=[list(map(F,row))+[F(z)]for row,z in zip(A,b)]
 for i in range(len(a)):
  p=next(t for t in range(i,len(a))if a[t][i]);a[i],a[p]=a[p],a[i]
  a[i]=[x/a[i][i]for x in a[i]]
  for j in range(len(a)):
   if j!=i:a[j]=[x-a[j][i]*q for x,q in zip(a[j],a[i])]
 return [r[-1]for r in a]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
S=[[F(3*(i==j)-(i//2!=j//2),7)+F(1,63)for j in range(4)]for i in range(4)]
left=[F(4,3)]*2+[F(-2,3)]*2;right=left[::-1]
assert dot(left,solve(S,left))==dot(right,solve(S,right))==F(504,65)
assert dot(left,solve(S,right))==-F(224,65)
assert 65*(26-F(504,65))==1186 and 65*(15-F(224,65))==751
def cap(m):
 # 65 times the maximum squared norm of a same-diagonal long-family residual sum
 return 1186*m*m-130*(19*comb(m,2)+max(0,ceil(F(m*m,6)-m)))
def ok(m,n,t):
 return t*t*m*m*n*n<=cap(m)*cap(n)
def one(k):
 return max([0]+[m for m in range(1,19)if ok(m,1,abs(65*k-751))])
def whole(k):
 return max([0]+[m+n for m,n in product(range(1,19),repeat=2)if ok(m,n,abs(65*k-751))])
print('one opposite field, one-sided overlap thresholds 0..25:',[one(k)for k in range(26)])
print('mixed total for overlap all <=10, all >=13:',whole(10),whole(13))
assert (one(4),one(19),whole(10),whole(13),whole(9),whole(14))==(4,5,18,18,15,15)
assert 2*(one(4)+one(19))==18
# A sharper global range price: no low overlaps 5..18 => cross per-square maximum <=81; use only injective midrange translated fields.
assert 99*84//4==2079
def bal(m,h):
 q,r=divmod(m,h);return h*comb(q,2)+r*q
assert bal(86373,18*2079)==2*86373-3*37422
print('rank38: per square independent <=18, 37422 balanced slots; low-018 illustration:',bal(86373,18*2079))
