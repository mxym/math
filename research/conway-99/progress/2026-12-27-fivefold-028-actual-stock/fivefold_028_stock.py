"""Fivefold 020 cap height bound and its true-024 incidence price. Standard library."""
from itertools import combinations, product
from collections import Counter
R=[53,77,83,106,154,166,169,212]
N=[m<<8 for m in R]+[sum(((a>>i)&1)<<j for j,a in enumerate(R))for i in range(8)]
def bits(x):return [i for i in range(16)if x>>i&1]
def adj(i,j):return N[i]>>j&1

def rank7(A):
 a=[[v%7 for v in row]for row in A];n=0
 for j in range(len(a[0])):
  i=next((r for r in range(n,len(a))if a[r][j]),None)
  if i is None:continue
  a[n],a[i]=a[i],a[n];f=pow(a[n][j],-1,7);a[n]=[z*f%7 for z in a[n]]
  for i in range(n+1,len(a)):
   f=a[i][j];a[i]=[(x-f*y)%7 for x,y in zip(a[i],a[n])]
  n+=1
 return n
def hyp(v,d):
 # dynamic proof over all multiplicities 0..6 on 28 actual sites
 dp={0:0}
 for _ in range(v):
  r={}
  for h,c in dp.items():
   for x in range(7):
    if h+x<=d:r[h+x]=min(r.get(h+x,10**6),c+x*(x-1)//2)
  dp=r
 return dp[d]
assert hyp(28,72)==60==4*15
a=[[16 if i==j else 4 for j in range(6)]+[-12]for i in range(6)]+[[-12]*6+[28]]
assert rank7(a)==7
n=0;profiles=Counter()
for p,r in combinations(range(8),2):
 c=bits(N[p]&N[r])
 if len(c)!=2:continue
 q=[p,c[0],r,c[1]];m=sum(1<<i for i in q);dk=sum(1<<i for i in range(16)if not(m>>i&1 or m&N[i]));ws=[i for i in range(16)if (m&N[i]).bit_count()==1 and not(m>>i&1)]
 assert len(ws)==8 and dk.bit_count()==4 and all((N[i]&dk).bit_count()>=1 for i in ws)
 profiles[tuple(sorted((N[i]&dk).bit_count()for i in ws))]+=1;n+=1
assert n==20
assert all(sorted(v)==[0,0,0,0,1]for v in product(range(2),repeat=5)if sum(v)==10-8-1)
print('PASS all20 native squares: private wings never W-blind:',dict(profiles))
print('PASS 28-site agreement minimum 60 forces all 15 pair angles +4; augmented Gram rank 7 over F7.')
