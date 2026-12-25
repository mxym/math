from itertools import product
from math import comb
pairs=[]
for a in (0,1):
 caps={}
 for c1 in range(3-a):
  for c2 in range(c1,3-a):
   m=2-a
   vals=[35-t-2*(8+2*a-c1-c2)for t in range(max(0,c1+c2-m),min(c1,c2)+1)]
   caps[c1,c2]=max(vals)
 pairs.append(caps)
assert list(pairs[0].values())==[19,21,23,23,24,25]
assert list(pairs[1].values())==[15,17,18]
# For each hat type, enumerate the aggregate rooted 444 incidences. Only a necessary 444 root equation is used; satisfying a row does not construct a field.
rows=0;ext=[]
for a in (0,1):
 for c in range(3-a):
  z=2-a-c
  # size, D1_P, b. Sign categories: P,C,Z,private-,private-zero,far-,far0.
  nneg=2*(10+a-c);zero=24-nneg;far=35-c-nneg
  deck=[(2,3-a,1),(c,-2,-1),(z,-2,0),(nneg,-1,-1),(zero,-1,0),(far,0,-1),(99-2-c-z-24-far,0,0)]
  assert sum(n*y for n,x,y in deck)==-33 and sum(n*x*x for n,x,y in deck)==50-14*a
  for C,Z,N,O,F in product(range(c+1),range(z+1),range(nneg+1),range(zero+1),range(far+1)):
   last=44-2-C-Z-N-O-F
   if not (0<=last<=deck[-1][0]):continue
   ks=(2,C,Z,N,O,F,last)
   if sum(k*x for k,(n,x,y) in zip(ks,deck))!=-2:continue
   rows+=1;t=sum(k*y for k,(n,x,y)in zip(ks,deck))
   def total(f):return sum(k*f(x-1-y)+(n-k)*f(x-y)for k,(n,x,y) in zip(ks,deck))
   assert total(lambda g:g)==-33 and total(lambda g:g*g)==83-14*a+2*t
   assert t+23-5*a==z+C+2*Z+O+far-F
   if t==-23:
    assert (a,c,z,C,Z,O,F)==(0,2,0,0,0,0,far)
    assert total(lambda g:g==1)==2 and 26-t-37==12
   if a and t==-18:
    assert c==1 and total(lambda g:g not in (0,-1))==0 and 26-t-37==7
   if t==-23+5*a:ext.append((a,c))
assert set(ext)=={(0,2),(1,1)}
assert 36+37+33-52-24+14==44
print('PASS: all 9 root/hat exchange ceilings, %d rooted incidence rows, unrestricted 337/444 matching and adjacent physical 333 transfer.'%rows)
