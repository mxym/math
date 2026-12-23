# Python standard library only. Exact rank-38 mixed real/original-residue kernels.
from itertools import product
from fractions import Fraction as F
def dot(a,b):return sum(i*j for i,j in zip(a,b))
V=[x for x in product(range(7),repeat=6) if dot(x,x)%7==5]
assert len(V)==16856
def rel(a,b):
 if a==b:return 7
 if all((x+y)%7==0 for x,y in zip(a,b)):return 8
 return dot(a,b)%7
base=V[0]
cells=[[]for _ in range(9)]
for v in V:cells[rel(base,v)].append(v)
sizes=list(map(len,cells));assert sizes==[2450,2352,2400,2450,2450,2400,2352,1,1]
counts=[]
for block in cells:
 x=block[0]
 new=[]
 for box in cells:
  q=[0]*9
  for v in box:q[rel(x,v)]+=1
  new.append(q)
 counts.append(new)
def psd(matrix):
 a=[list(v)for v in matrix];n=len(a)
 assert all(a[i][j]==a[j][i]for i in range(n)for j in range(n))
 rank=0
 for i in range(n):
  p=a[i][i];assert p>=0
  if p==0:assert all(a[i][j]==0 for j in range(i+1,n));continue
  rank+=1
  for j in range(i+1,n):
   for k in range(j,n):
    a[k][j]=a[j][k]=a[j][k]-a[i][j]*a[i][k]/p
 return rank
def kernel(row):
 return psd([[sizes[i]*dot(counts[i][j],row)for j in range(9)]for i in range(9)])
data=[
 ('12','-1 -5/14 -11/7 -1/7 1/7 18/7 5/14 2045/14 -1345/14','2/7 -9/14 2/7 -2/7 -2/7 -5/7 19/14 338/7 2/7',726),
 ('65/6','-37/80 -293/336 -53/96 -87/560 171/560 509/480 223/336 383/4 -481/8','129/280 43/56 -43/80 -129/280 -129/280 -43/80 43/56 387/8 387/8',620),
 ('32/3','-5/13 -29/39 -25/39 -3/13 3/13 38/39 31/39 1156/13 -874/13','6/13 10/13 -7/13 -6/13 -6/13 -7/13 10/13 630/13 630/13',606),
 ('21/2','-1/4 -5/8 -3/4 -1/4 1/4 3/4 7/8 173/2 -62','1/2 3/4 -1/2 -1/2 -1/2 -1/2 3/4 97/2 97/2',596),
 ('41/4','0 -13/28 -25/28 -2/7 2/7 11/28 27/28 554/7 -386/7','4/7 5/7 -3/7 -4/7 -4/7 -3/7 5/7 340/7 340/7',578)]
t=[12,11,10,9,8,7,13,0,10]
for r,aa,bb,cap in data:
 R=F(r);a=list(map(F,aa.split()));b=list(map(F,bb.split()))
 u,v=kernel(a),kernel(b);tar=[1+a[i]+b[i]*(R-t[i])for i in range(9)]
 assert all(tar[i]<=0 for i in range(9)if i!=7)
 assert int(tar[7])==cap
 print('R',r,'quotient ranks',u,v,'sign checks pass; diagonal',tar[7],'cap',cap)
for A,B in product(range(3),repeat=2):
 d=A+B;n=28-3*A-B;m=28-A-3*B;z=43+3*d
 R=13-F((2-A)**2,n)-F((2-B)**2,m)-F((9+d)**2,z)
 bound,index=([(F(65,6),1),(F(32,3),2),(F(21,2),3),(F(41,4),4),(F(41,4),4)])[d]
 assert R<=bound
 plus=z if max(A,B)<=1 else 0
 print(A,B,'sphere',R,'total cap',data[index][3]+plus)

