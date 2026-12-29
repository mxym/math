from itertools import product
from math import comb
from functools import cache
@cache
def hist(n,m,l,u):
 def visit(k,left,total):
  if k>u:
   if not left and not total:yield ()
   return
  for j in range(left+1):
   nn=left-j;mm=total-j*k
   if nn*(k+1)<=mm<=nn*u:
    for row in visit(k+1,nn,mm):yield (j,*row)
 return tuple((0,)*l+h+(0,)*(4-u)for h in visit(l,n,m))
def check(s,B):
 assert sum(m for n,m,l,u in B)==14*s
 goal=s*(s-1);S={(0,0,0)}
 for n,m,l,u in B:
  terms=set()
  for h in hist(n,m,l,u):
   assert sum(h)==n and sum(i*a for i,a in enumerate(h))==m
   terms.add((sum(comb(i,2)*a for i,a in enumerate(h)),h[3]+4*h[4],h[4]))
  S={(p+a,t+b,q+c)for (p,t,q),(a,b,c)in product(S,terms)if p+a<=goal}
 return sorted((t,q)for p,t,q in S if p==goal)
B0=[(1,4,4,4)]*2+[(4,8,2,2)]*2+[(6,12,0,3)]*2+[(51,64,0,4)]
B1=[(1,4,4,4)]+[(5,14,2,4)]*2+[(10,18,0,4),(6,14,0,4),(46,62,0,4)]
B2=[(6,20,2,4)]*2+[(10,20,0,4)]*2+[(41,60,0,4)]
for s,B,r in zip([8,9,10],[B0,B1,B2],[(8,22,2,5),(14,25,1,6),(24,30,4,7)]):
 out=check(s,B)
 rr=(min(t for t,q in out),max(t for t,q in out),min(q for t,q in out),max(q for t,q in out));print('full',s,rr);assert rr==r
def deleted(x,y,h,z,w):
 return [(1,x,x,x)]+[(5,y,1,4)]*2+[(10,h,0,4),(6,z,0,4),(46,w,0,4)]
for B in (deleted(3,13,16,13,54),deleted(4,12,16,12,56),[(6,16,0,4)]*2+[(10,16,0,4)]*2+[(41,48,0,4)]):
 out=check(8,B);print('eight-shadow',min(out),max(out));assert max(out)[0]==22
h=99*comb(7,3)*2**3;assert h==27720
for G,Q,P,pairs in [(7944,94584,117432,5338),(7660,90608,105504,4796)]:
 T=14*G-6*2772;q,r=divmod(T,h);U=h*comb(q,2)+q*r
 print('stock',G,T,U,(U+21)//22);assert (T,U,(U+21)//22)==(Q,P,pairs)
print('PASS')
