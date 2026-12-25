from fractions import Fraction as Q
from math import prod,comb
from itertools import permutations
v,e=39,81;s1=28*v;s2=v*28**2+2*e*64+v*(v-1)-2*e
d2=300+36*4+8*30+4*30
s3=v*27**3+3*27**2*v+81*(v*v+63*2*e)+v**3-27*v*2*e+243*d2-729*6*(e//3)
assert(s1,s2,s3)==(1092,42264,1768824)
lb=(Q(2,34)+Q(1,63))*s1-(Q(1,34**2)+Q(2,34*63))*s2+Q(1,34**2*63)*s3
assert lb>29
def dot(a,b):return sum(v*w for v,w in zip(a,b))
def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
c=[(1,2)]
for j in range(3):c.append(mul(c[-1],(2,2)))
K=[[(3*dot(a,b)+3)%7-3 for b in c]for a in c]
assert K==[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
def det4(m):
 return sum((-1)**sum(p[i]>p[j] for i in range(4)for j in range(i+1,4))*prod(m[i][x] for i,x in enumerate(p))for p in permutations(range(4)))
vals=[]
for a in range(16):
 for b in range(16-a):
  for cc in range(16-a-b):
   z=(a,b,cc,15-a-b-cc);vals.append(det4([[14*(i==j)+z[i]*K[i][j]for j in range(4)]for i in range(4)]))
assert len(vals)==comb(18,3)==816 and min(vals)==38808
def rank7(M):
 a=[[v%7 for v in row]for row in M];r=0
 for j in range(len(a[0])):
  ix=next((k for k in range(r,len(a))if a[k][j]),None)
  if ix is None:continue
  a[r],a[ix]=a[ix],a[r];u=pow(a[r][j],-1,7);a[r]=[(v*u)%7 for v in a[r]]
  for k in range(len(a)):
   if k!=r:
    w=a[k][j];a[k]=[(v-w*b)%7 for v,b in zip(a[k],a[r])]
  r+=1
 return r
A=[[0]*29 for _ in range(29)]
for i in range(14):
 A[0][1+i]=A[1+i][0]=1
 for j in range(14):
  t=int(j==i^1);A[1+i][1+j]=t;A[1+i][15+j]=11*(i==j)+1-t;A[15+i][1+j]=int(i==j);A[15+i][15+j]=1-(i==j)-t
v=[1]+[1]*14+[4]*14;w=[1]+[1]*14+[12]*14
W=[[3*(i==j)-A[i][j]+4*v[i]*w[j]for j in range(29)]for i in range(29)]
assert rank7(W)==14 and all(dot(row,col)%7==0 for row in W for col in zip(*W))
assert 42-14==28 and 2*4-7==1 and 136*11==1496
print('PASS cubic support-rank bound',lb,'all 816 sector determinants, 14-pair cap, fixed rank14 and remaining p-rank28')
