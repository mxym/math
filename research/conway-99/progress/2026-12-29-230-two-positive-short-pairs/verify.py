from fractions import Fraction as F
from itertools import product
from math import comb
def energy(n,m):
 a,b=divmod(m,n);return n*a*a+(2*a+1)*b
def edge(m):return 3*m*m+2*energy(12,8*m)+energy(72,7*m)
def nonedge(m):return min(2*m*m+energy(2,c)+energy(24,16*m-2*c)+energy(71,8*m+c)for c in range(2*m+1))
def cap(m,d):return 30*m*m-d*m*(m-1)
def rank(M):
 M=[[x%7 for x in row]for row in M];r=0
 for j in range(len(M[0])):
  ii=next((i for i in range(r,len(M))if M[i][j]),None)
  if ii is None:continue
  M[r],M[ii]=M[ii],M[r];a=pow(M[r][j],-1,7);M[r]=[x*a%7 for x in M[r]]
  for i in range(r+1,len(M)):
   a=M[i][j];M[i]=[(x-a*y)%7 for x,y in zip(M[i],M[r])]
  r+=1
  if r==len(M):break
 return r
def const(n,b):return [[1 if i==j else b for j in range(n)]for i in range(n)]
def margins(m,d,fun):return(cap(m,d)-fun(m))//2
def counts(ca,cn):
 u=(693*ca+4158*cn)//6;return u,[(g-u+1)//2 for g in [15571,15577]]
assert F(44,9)+(F(154,9))**2/(36-F(44,9))==F(143,10)
assert F(44,9)+(F(154,9))**2/(50-F(44,9))==F(330,29)
assert [(margins(m,d,edge))for m,d in [(4,20),(13,17),(12,17),(11,17)]]==[-6,-13,0,7]
assert [(margins(m,20,nonedge))for m in (15,14,13)]==[-9,1,5]
assert rank(const(8,2))>6 and rank(const(12,5))>6
A=const(6,5);assert rank(A)==6
for b in [[5]*6]+[[5-(i==j) for j in range(6)] for i in range(6)]:
 assert rank([u+[v]for u,v in zip(A,b)]+[b+[1]])==7
sizes=[3,2,2,2,2];assert sum(map(lambda t:comb(t,2),sizes))==7
part=sum(([i]*n for i,n in enumerate(sizes)),[])
B=[[1 if i==j else 4 if a==b else 5 for j,b in enumerate(part)]for i,a in enumerate(part)]
assert rank(B)>6
assert counts(3,12)==(8662,[3455,3458])
assert counts(10,12)==(9471,[3050,3053])
print('PASS exact centroid costs, seven extensions, Turan complement rank',rank(B),'two-root disjoint matching bounds',counts(3,12),counts(10,12))
