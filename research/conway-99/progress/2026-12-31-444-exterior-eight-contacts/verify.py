from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json
if not __debug__:raise RuntimeError('must enable assertions')
exec(compile(Path(__file__).with_name('stars.py').read_text(),'stars.py','exec'))
def check(c,ns,rec):
 m=len(c);terms=[('n',j,0,c[j])for j in range(m)]
 terms.extend(('c',j,k,2*c[j]*(c[k]-(j==k)))for j in range(m)for k in range(j,m))
 terms.extend(('e',j,k,0)for j in range(m)for k in range(j+1,m))
 y,gap=rec;x=[(*terms[i],w)for i,w in y]
 low=0
 for a,z in enumerate(ns):
  const=sum(w for kind,j,k,h,w in x if kind=='n'and j==a);co=[0]*m;pp=[]
  for kind,j,k,h,w in x:
   if kind=='e':
    if j==a:co[k]+=w
    if k==a:co[j]-=w
   if kind=='c':
    pp.append((j,k,w))
    if j==k:co[j]-=w
    if j==a:co[k]+=w
  ix=[(i,w)for i,w in enumerate(co)if w]
  low+=c[a]*(const+min(sum(w*v[i]for i,w in ix)+sum(w*v[i]*v[j]for i,j,w in pp)for v in z))
 assert low-sum(h*w for kind,j,k,h,w in x)==gap>0
 return len(y),gap
for r,b,e in product((2,3),(0,1),(0,1,2)):
 c=[z[0]for z in atoms(r,b,e)];n=list(gen(r,b,e));f=Path(__file__).with_name(f'{r}{b}{e}.json')
 if r==3:assert min(map(len,n))==0;continue
 if b==0 and e<2:assert all(n);continue
 print(r,b,e,sum(map(len,n)),check(c,n,json.loads(f.read_text())))
print('all 12 angular-eight parameter cases replayed; only (2,0,0/1) remain')
caps=(0,1,4,7,12)
def tables():
 T=set()
 for j in (0,2,4,6,8):
  for k in (0,2,3):
   l=k+j//2;m=24-j-2*k
   if l>4 or k and (m-11)*(m-12)<4*k:continue
   u=12-l-k;s=24-2*u
   for a in range(u+1):
    r=u-a
    if r>3:continue
    for E0,E1 in product(range(caps[k]+1),range(caps[l]+1)):
     A=4*k-E0;B=4*l-E1
     if max(A,B)>a or A+B>4*u or k and E0<2*k:continue
     if 9*(a-B)>(m-11)*(m-12)-4*k or 9*(a-A)>(m+j-11)*(m+j-12)-4*l:continue
     for b in range(8-2*r):
      p=15+2*u-5*a-b
      if not 0<=p<=8:continue
      if j==8 and (b,p,2*r)!=(0,1,4):continue
      T.add((j,s,b,p,2*r))
 return T
T=tables();assert len(T)==23
mx=max(6*(7*s-2*v+4*b)+5*j*j for j,s,b,p,v in T);assert mx==608
bound=F(4056-608)/(F(6*(7*576-2*24*7+4*49),55)+5*F(576,8)-608);assert int(bound)==19
print('joint blind/support/frame: 23 records; cap score',mx,'bound',bound)
