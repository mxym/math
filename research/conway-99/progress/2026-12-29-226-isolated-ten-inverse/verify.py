from math import comb
from functools import cache
def cost(n,m):
 a,b=divmod(m,n)
 return (n-b)*comb(a,2)+b*comb(a+1,2)
def profiles(n,m,low,high,cap):
 @cache
 def f(n,m,x,cap):
  if n==0:return int(m==0 and cap>=0)
  if m<n*x or m>n*high or cap<0:return 0
  return sum(f(n-1,m-y,y,cap-comb(y,2)) for y in range(x,min(high,m//n)+1))
 return f(n,m,low,cap)
blocks=[(6,20,3,4),(10,20,2,2),(41,60,1,2)]
counts=[]
for n,m,a,b in blocks:
 base=cost(n,m)
 for x in range(15):
  assert (x-a)*(x-b)>=0
  if a!=b:assert x*(x-1)-(x-a)*(x-b)==(a+b-1)*x-a*b
  else:assert x*(x-1)-(x-2)**2==3*x-4
 z=sum(profiles(n,m,0,10,base+d)-profiles(n,m,0,10,base+d-1) for d in range(4))
 counts.append(z)
assert [cost(n,m) for n,m,*_ in blocks]==[24,10,19]
assert 2*comb(10,2)-(2*24+2*10+19)==3
assert [(a*b)//2 for _,_,a,b in blocks]==[6,2,1]
assert (4-1)*(4-2)//2==3
assert [profiles(n,m,0,10,cost(n,m)) for n,m,*_ in blocks]==[1,1,1]
print("PASS: baselines 24/10/19, slack=3, blind costs 6/2/1, reciprocal extra cost 3; sorted hist counts",counts)
