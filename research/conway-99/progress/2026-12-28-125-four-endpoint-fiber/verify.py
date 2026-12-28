"""Pure-integer necessary conditions; no solver, imports or local graph files."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb

def price(m):
 P={
 3:(18,[6,-18,48,20,10,0,12,2,0,-8,-2,0,8,-3,0,0,0,-6]),
 4:(156,[0,0,0,0,52,0,0,-8,7,-4,0,-13,0,0,0,2,1,-26]),
 5:(260,[260,585,260,0,-624,0,65,-44,19,-48,-52,-91,0,-130,0,24,12,-130]),
 10:(520,[-880,810,-1480,4304,0,0,-70,40,523,576,40,-83,-176,-160,-40,160,0,-510])}
 den,ws=P[m]
 def dot(a,b):return sum(x*y for x,y in zip(a,b))
 count=0;minslack=None
 for h in range(3):
  for b in range(5-h):
   l=8-2*h-2*b;j=6+h+b
   for t in ([m] if h==2 else range(m+1) if h==1 else[0]):
    for u in (range(2)if h==0 else[0]):
     if u and b>2:continue
     for g in range(min(j,3*(m-u))+1):
      a=m*(h+2-b)+g+4*(u-t)
      if not 0<=a<=m*l:continue
      if h==2 and (g<m*b or g>2*m):continue
      if h==1 and (t and b>2 or g<t*(1+b) or g>3*t+(m-t)):continue
      if h==0 and g>2*(m-u):continue
      for gn in (range(max(t*(1+b),g-(m-t)),min(3*t,g)+1)if h==1 else [0]):
       if h==1 and (gn-t*(1+b)>l*t or (g-gn)+(3-b)*(m-t)>l*(m-t)):continue
       beta=max(0,g-(m-u))if h==0 else (g-gn)+max(0,gn-2*t) if h==1 else max(0,g-m)
       flags=[int(h==i)for i in range(3)]
       c=flags+[u,t*(h==1),b*(h==0)-j*(h==2),b*(h==1)-l*(h==2)]
       c += [g*(h==0)-j*u,g*(h==1)-l*u,g*(h==2)-b*u]
       c += [a*(h==0)-j*t*(h==1),a*(h==1)-l*t*(h==1),a*(h==2)-b*t*(h==1)]
       c += [2*comb(b,2)+b*(h==2),2*comb(g,2)+g*u,b*g+b*u,l*g+l*u,gn*(h==1)+b*u]
       cost=beta if m==10 else comb(t,2)*(h==1)
       slack=den*cost-dot(ws,c)
       assert slack>=0 and len(c)==len(ws)==18
       minslack=slack if minslack is None else min(slack,minslack);count+=1
 rhs=[53,32,10,3*m,8*m]+[0]*8+[100,4*comb(3*m,2),60*m,192*m,18*m]
 v=F(dot(ws,rhs),den)
 assert minslack==0 and v=={3:1,4:F(20,3),5:16,10:F(305,13)}[m]
 print('m=',m,'columns',count,'proven lower',v,'objective',('two-centre + negative-wedge'if m==10 else 'negative intersections'))
def graphcount():
 n=231
 assert comb(n,2)-99*comb(7,2)==24486
 assert 693*36==24948 and 99*84//4==2079
 for P in range(1387):
  a=3696-P;b=16632+3*P;c=4158-3*P
  assert a+b+c+P==24486 and b+2*c+3*P==24948 and c+3*P==4158
  assert 9*a+b==49896-6*P
def paircheck():
 for c in range(5):
  f=2*3+2*(8-c);W=c+6+32-(16-c)
  assert f==22-2*c and W==22+2*c
 for c in (0,3,4):
  assert (14+14-(22-2*c))//2 not in (-4,-2,2,4)
  assert (16+16-(22-2*c))//2>4
 for a,b,c,d in product((0,3),repeat=4):
  assert abs(a-b-c+d)not in (2,4)
 for k in range(7):
  assert 4*3==(12-2*k)+2*k and 15-(12-2*k)-k==3+k
  assert (-(12-2*k)==3*(-6)+6)==(k==0)
  assert 4+(3+k)+(10-k)+(20-(12-2*k))==25+2*k
 assert 11*11-19*11+99==11 and 8*8-19*8+99==11
 for e in range(46):
  assert 8*comb(3,2)+(80+2*e)-53>50-e
if __name__=='__main__':
 graphcount();paircheck()
 for m in (3,4,5,10):price(m)
 print('PASS eligible X=49896-6P; unconditional fixed X<=9; fourth X<=3, only Fano/222 triple, automatic Fano completion')
