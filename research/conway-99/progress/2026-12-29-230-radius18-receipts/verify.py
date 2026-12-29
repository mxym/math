from fractions import Fraction as F
from itertools import product
from math import ceil
from functools import lru_cache
@lru_cache(None)
def H(h,x,A,B):
 if h<1:return F(1)
 if h==1:return x
 return ((2*h+39)*x*H(h-1,x,A,B)-(h-1)*A*B*H(h-2,x,A,B))/(h+40)
# 43-dimensional harmonic kernel
d=(F(20,49),F(87,196));R=F(87,4)
def gain(h,e,i):
 vals=([(e,F(11,7)),(8+e,F(-3,7)),(6-2*e,F(4,7))] if i==0 else [(3-e,F(33,28)),(18-e,F(-23,28)),(63+2*e,F(5,28))])
 am=sum(b*H(h,x,R,d[i])for b,x in vals)
 rows=([ (1,d[0]),(1,F(-8,49)),(12,F(-1,49))] if i==0 else [(1,d[1]),(12,F(-25,196)),(71,F(3,196))])
 norm=(14,84)[i]*sum(b*H(h,x,d[i],d[i]) for b,x in rows)
 return am, norm
c2=F(3109,10**7);c3=F(4372,10**7)
def real():
 for h,i,c in [(2,0,c2),(3,1,c3)]:
  u,hg=gain(h,0,i);v,k=gain(h,1,i)
  assert hg==k and hg>0 and u*v>0 and abs(u)<=abs(v) and u*u>=c*hg*R**h
ray=(0,-1,0,-2,2,0,1,48,-48)
def finite():
 # 9 ordered-pair relations, including equality and opposition as separate degeneracies
 Z=[z for z in product(range(7),repeat=6)if sum(a*a for a in z)%7==1];assert len(Z)==16856
 def rel(z):
  opp=tuple((-i)%7 for i in z)
  return [7 if w==z else 8 if w==opp else sum(x*y for x,y in zip(z,w))%7 for w in Z]
 a=rel(Z[0]);scale=sum(ray[i]**2 for i in a);assert scale>0
 for s in range(9):
  b=rel(Z[a.index(s)]);dot=sum(ray[i]*ray[j]for i,j in zip(a,b));assert 48*dot==scale*ray[s]
def kl(r,t):
 x=1-F(4*r,87);f=F(ray[t],48)
 return [f,x,x*f,(H(2,x,F(1),F(1))-c2)/(1-c2),(H(3,x,F(1),F(1))-c3)/(1-c3)]
weights=(2121330,26983586,374352,119462097,464663336)
def val(r,t):return sum(w*x for w,x in zip(weights,kl(r,t)))
def tags(r):return [(1-r)%7]+([7] if r%7==0 else [8] if r%7==2 else [])
def cost36():
 # nonunit 036s have at most 2 doubles of each sign. Every inverse orientation shares positive doubles.
 def C(n,s):q,j=divmod(s,n);return n*q*q+(2*q+1)*j
 for a in [1,2]:
  for b in range(a+1): # choose orientation making a the larger number of doubles
   t=[]
   for m in range(1,8): # m>=7 contains subset of seven
    sp,sm,z=18-3*a-b,18-3*b-a,63+3*(a+b)
    for k in range(m,(4-a)*m+1):
     def l(s,u):n=(4-u)*m-k;return 4*C(s,n)-4*m*n+s*m*m
     lo=l(sp,a)+l(sm,b)+4*C(z,2*k-(12+a+b)*m)
     if lo<=84*m*m-72*m*(m-1):t.append((m,k))
   assert max(m for m,k in t)<7
   assert max(k for m,k in t) == (6 if (a,b) in ((2,1),(2,2))else 7)
def run():
 real();finite();cost36()
 T=[(r,t)for r in range(19,34)for t in tags(r)]
 s=-max(val(r,t)for r,t in T);assert s>0
 K=1+F(sum(weights),s);W=1+val(18,4)/s
 assert 614<K<615 and W>0 and tags(18)==[4] and all(x>0 for x in weights)
 print('sphere 16856/9; far relations',len(T),'K=',K,'r18 tariff=',W)
 vals=[]
 for V in (15571,15577):
  m=4*V;lb=ceil((F(m*m,99)-K*m)/(2*W));M=ceil(F(V-(99*614//4),2)); vals.append((M,lb))
 assert vals==[(188,144879),(191,147354)]
 print('PASS maximum 614 per station at minimum 19, r<=18 disjoint pairs and conditional marked r18 pairs:',vals,'nonunit <=7, unit <=63 marked-root receipts per actual axis')
if __name__=='__main__':run()
