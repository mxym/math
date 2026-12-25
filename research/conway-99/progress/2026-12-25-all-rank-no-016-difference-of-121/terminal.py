from fractions import Fraction as F
from itertools import product
from math import floor
def bal(n,v):
 if not n:assert v==0;return 0
 q,r=divmod(v,n);return n*q*q+r*(2*q+1)
def V(s,u,a,b):
 J=s+u;i=8+J;B=12*i+2*i*i-sqr(s,a)-sqr(u,b)-sqr(10-2*s,4*(4+u)-a)-sqr(10-2*u,4*(4+s)-b)
 mass=226-2*J-F(120*120,71);h=20*i-a-b-F(120*10*i,71);p=-18+F(19*120,71)
 return 23-F(361,71)-p*p/mass-(-2*i+F(19*10*i,71)-p*h/mass)**2/(B-F((10*i)**2,71)-h*h/mass)
sqr=bal
def check():
 vals=[[V(s,u,a,b)for a,b in product(range(s*(4+u)+1),range(u*(4+s)+1))]for s,u in((0,0),(1,0),(1,1))]
 assert list(map(max,vals))==[F(4402,587),F(22209,3320),F(97980,16411)]
 assert 8*vals[0][0]<60  # 4 records each pair radius >=10
 assert all(9*z/2<30 for z in vals[1][:-1]) and 30<=9*vals[1][-1]/2<31
 coef=(F(-753,166),F(17439,6640),F(-231,415));m=(-57,-54,-54);G=((71,120,90),(120,224,176),(90,176,194))
 assert [sum(v*q for v,q in zip(row,coef))for row in G]==list(m)
 eps=147-sum(x*y for x,y in zip(m,coef));assert eps==F(681,3320)
 def nearest(t,w):
  x=coef[0]+coef[1]*t+coef[2]*w
  return min((x-floor(x))**2,(x-floor(x)-1)**2)
 assert nearest(0,0)>eps
 assert all(nearest(2,w)>F(1,40)for w in(0,1,2,4))
 assert int(40*eps)==8
 heights=[]
 for n4 in (0,1):
  n3=3-3*n4;n1=22+n3+2*n4;n2=71-n1-n3-n4
  heights.append(n2)
 assert min(heights)==43 and 3*(43-8)>90
 assert 2*max(vals[2])<12 and 10+2>21-10
 print('PASS: rank-free no-018 terminal e5 actual line caps J0/J1/J2 = at most 3/2/1, including single-junction integer projection and double-junction signed intersection.')
if __name__=='__main__':check()
