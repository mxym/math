from fractions import Fraction as F
from itertools import product
def qr(z):return sum(F(min(i,j)*(len(z)+1-max(i,j)),len(z)+1)*a*b for i,a in enumerate(z,1)for j,b in enumerate(z,1))
def part(n,m=1):
 if n==0:yield ()
 for d in range(m,min(3,n)+1):
  for k in part(n-d,d):yield (d,)+k
def calc(n,t,empty='same'):
 answer=[]
 for ls in part(n):
  info={}
  for j in [0,1,2]:
   u=2-j;r=F(434,275)-(F(8,25)+F(4,15)*u)
   va=[]
   for p in product(range(2),repeat=n):
    v=F();i=0
    for l in ls:v+=qr([F(1,5)-b for b in p[i:i+l]]);i+=l
    s=r-v
    if s>=0 and (s.numerator*pow(s.denominator,-1,7)%7 in t):va.append(sum(q<<k for k,q in enumerate(p)))
   info[j]=va
  dp={0:1}
  for j in [0,1,1,2,2]:
   nd={}
   for old,v in dp.items():
    for b in info[j]:
     if old&b==0:nd[old|b]=nd.get(old|b,0)+v
   dp=nd
  answer.append((ls,list(map(len,info.values())),dp.get((1<<n)-1,0)))
 return answer
results=calc(5,{0})
print('three occupied corners',results)
assert all(k==0 for _,_,k in results)

from fractions import Fraction as F
from itertools import product,permutations,combinations_with_replacement
from math import prod
def iv(a):return pow(a%7,-1,7)
def m(f):f=F(f);return f.numerator*iv(f.denominator)%7
def bil(u,v):return sum(m(F(min(i,j)*(len(u)+1-max(i,j)),len(u)+1))*a*b for i,a in enumerate(u,1) for j,b in enumerate(v,1))%7
def rank(r):
 M=[row[:] for row in r];k=0
 for j in range(len(M[0])):
  i=next((i for i in range(k,len(M)) if M[i][j]%7),None)
  if i is None:continue
  M[i],M[k]=M[k],M[i];a=iv(M[k][j])
  for i in range(k+1,len(M)):
   d=M[i][j]*a
   for t in range(j,len(M[i])):M[i][t]=(M[i][t]-M[k][t]*d)%7
  k+=1
 return k
A=[set(c) for c in sorted(set(tuple(sorted(tuple(sorted((p[i],p[(i+1)%5]))) for i in range(5))) for p in permutations(range(5))))]
Z=[]
for C in combinations_with_replacement(A,3):
 Z.append([[m(F(1,900)+sum(F(227,660) if i==j else -F(5,132) if tuple(sorted((i,j))) in cc else -F(61,660) for cc in C)) for j in range(5)] for i in range(5)])
T=[]
for i in range(5):
 T.append([[m(F(1,5)-int(i==a)) for a in els] for els in [(-1,-1),(-1,-1),(0,1),(0,2)]])
K=[[m(F(1,9)-F(1,2)+3*(i==j))-sum(bil(u,v) for u,v in zip(T[i],T[j])) for j in range(5)] for i in range(5)]
def calc(ls):
 cand=[]
 for placements in product(range(5),repeat=sum(ls)):
  R=[[0]*5 for _ in range(5)]
  T2=[]
  for i in range(5):
   s=0;t=[]
   for l in ls:t.append([m(F(1,5)-(a==i)) for a in placements[s:s+l]]);s+=l
   T2.append(t)
  for i in range(5):
   for j in range(5):R[i][j]=K[i][j]-sum(bil(u,v) for u,v in zip(T2[i],T2[j]))
  for ci,z in enumerate(Z):
   D=[[(R[i][j]-z[i][j])%7 for j in range(5)]for i in range(5)]
   if rank(D)<=1:cand.append((placements,ci,D))
 print(ls,len(cand),sorted({x[0] for x in cand})); return cand
assert not calc((1,1,1))
b=calc((1,2))
assert len(b)==4 and all(x[0][1]==x[0][2] for x in b)
assert not calc((3,))

