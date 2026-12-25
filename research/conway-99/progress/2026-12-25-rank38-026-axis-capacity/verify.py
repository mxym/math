"""Full rank-38 signed-free radial PSD check, and true-unit support price."""
from itertools import product
from fractions import Fraction as F
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,(1,1,1,1,5)))%7
def neg(x):return tuple(-v%7 for v in x)
X=[x for x in product(range(7),repeat=5) if x<neg(x) and dot(x,x)==46%7]
def cls(x,y):return 4 if x==y else min(dot(x,y),-dot(x,y)%7)
v=X[0]; C=[[x for x in X if cls(x,v)==i] for i in range(5)]
assert list(map(len,C))==[175,350,350,300,1]
def mv(m,v):return [sum(a*b for a,b in zip(r,v))for r in m]
for k,u,w in [([10,-4,-4,3,150],588,67228),([-4,-17,14,5,250],980,4802)]:
 m=[[sum(k[cls(x,y)]for y in c) for c in C]for c0 in C for x in c0[:1]]
 z=[0,0,0,0,1];b=mv(m,z);c=mv(m,b);d=mv(m,c)
 assert all(r-u*s+w*t==0 for r,s,t in zip(d,c,b))
 assert u>0 and w>0 and u*u>4*w
from fractions import Fraction as F
def eef(e):
 s=26;p=13;l=4*F(s,9)-1;A=18-F(s,4);Y=F(s,4)-A*l/43
 b=F(s*s+1035*s+504*e,3969)-1-l*l/43; K=A*A/43+Y*Y/b
 if not e:return K
 g=F(40,63)-F(4,s);z=lambda h,k:F(2-9*k,63)-F(2*h,s)
 t=min((g*g/2 +(p-D)*z(1,0)**2+(D-2)*z(1,1)**2+(p-8-D+c)*z(-1,0)**2+(8+D-2*c)*z(-1,1)**2+c*z(-1,2)**2)/g for D in range(2,min(p-7,e+1)+1)for c in range(2)if p-8-D+c>=0)
 C=max(abs(F(4-9*k,63)+F(4,s))/g for k in range(4))
 beta=A/43+Y*(t-l/43)/b
 assert beta>0
 return K+2*beta*beta/(1+C*C)
print([float(eef(e)) for e in range(5)])
K=F(683,100);assert min(eef(i)for i in range(5))>K
a,b,c=F(-4,250),F(-17,250),F(14,250)
mu=(c-b)/2
v=b+mu*(F(9,4)-K);assert v==c+mu*(F(1,4)-K)<0
coef=a+mu*(F(49,4)-K)-v;assert coef>0
for r,n in [(12,48),(0,25)]:
 H=1+(1+mu*(F(529,4)-K)+coef*r)/(-v)
 print("unit bound",r,H)
 assert n<H<n+1
assert F(77,2)+7*6==F(161,2)
print("PASS rank38 any 026 <=80 (no016 <=38); true unit <=48 (no016 <=25).")
