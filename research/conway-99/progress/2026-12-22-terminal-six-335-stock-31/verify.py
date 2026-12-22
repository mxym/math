from itertools import product,combinations
from fractions import Fraction as F
from math import comb
from collections import Counter
from pathlib import Path
def role(k):
 return [(u,t,v)for u,t,v in product(range(k),repeat=3)if 6*u+7*t+8*v<=8*(k-26)and(2*u+4*t+v-(k-1))%5==0]
def delta(k,r):
 u,t,v=r;return 4*u+3*t+2*v-2*(k-26)
positive=[]
for u,t,v in role(31):
 d=delta(31,(u,t,v))
 if d<=0:continue
 if 2*comb(u+t,2)+6*comb(t,2)>=6*(8*d//5):positive.append((u,t,v))
assert positive==[(0,5,0)]
assert {r for r in role(31)if r[1]>=4}=={(0,5,0),(2,4,0)}
z=[r for r in role(31)if delta(31,r)==0];assert set(z)=={(0,0,5),(0,2,2),(1,0,3),(1,2,0),(2,0,1)}
for p,q in product(z,repeat=2):
 if not p[0] or not q[0]:continue
 assert 2*(31-sum(p)-sum(q))>32+4*min(sum(p[:2])-1,sum(q[:2])-1)
assert set(r for r in z if not r[0])=={(0,0,5),(0,2,2)}
# Negative anchor -1 versus 27 positive singleton rays.
nposs={(27-g-t-v,t,v,g) for g,t,v in product(range(28),repeat=3)if 6*g+4*t+8*v<=16 and (t+2*v+4*g-54)%5==0}
assert min(k[0]for k in nposs)==23
assert {(u,t,v)for u,t,v in product(range(4),repeat=3)if 6*u+7*t+8*v<=16 and(2*u+4*t+v-42)%5==0}=={(0,0,2),(1,0,0)}
assert all(s-1-s//3>10 for s in range(23,28))
exec(Path(__file__).with_name('five.py').read_text())
# Generic 65/2 dual. Original rays, with ordered fixed tangent point x,y.
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
X=[w for w in product(range(7),repeat=6)if dot(w,w)==1 and next(a for a in w if a)<=3]
x=(1,0,0,0,0,0);y=(1,0,0,1,2,3);assert dot(x,y)==1
L={tuple((a*c+b*d)%7 for c,d in zip(x,y))for a,b in product(range(7),repeat=2)}
labels=[];orb=[];ids={};rep=[];iv=[]
for j,w in enumerate(X):
 a=(dot(w,x),dot(w,y));label=('L',j)if w in L else ('q',*min(a,tuple(-i%7 for i in a)))
 if label not in ids:ids[label]=len(ids);orb.append([]);rep.append(w);labels.append(label)
 i=ids[label];orb[i].append(w);iv.append(i)
N=len(orb);assert N==32
# Nonzero dual multiples on the kernel K=R^t R /8; one row per stabilizer orbit.
mult={4:F(-1,4),5:F(-1,4),11:F(-21,4),29:F(-7,2)};weights=[F(1)for _ in orb]
for i,t in mult.items():
 u=rep[i]
 for j,O in enumerate(orb):
  total=sum(50 if u==v else (2,1,-2,0)[min(dot(u,v),-dot(u,v)%7)] for v in O)
  weights[j]-=t*F(total,len(O))
for j,w in enumerate(rep):
 a,b=dot(w,x),dot(w,y);weights[j]+=5*int(a in(1,6)and w!=x)+F(1,2)*int(b in(1,6)and w!=y)
left=F(0)
for j,w in enumerate(rep):
 if w in(x,y):left+=weights[j]
 elif dot(w,x) and dot(w,y):assert weights[j]>=0
assert left==F(87,2) and left-2*5-2*F(1,2)==F(65,2)
print('Exact generic tangent pair inequality, positive and one-negative 31 cases PASS.')
