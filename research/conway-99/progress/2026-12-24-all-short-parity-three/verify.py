from itertools import combinations_with_replacement as cwr,product,combinations
from collections import Counter
# L_i are squared norms. Store P=A_i.A_j.
K={14:{1,2,4},16:{0,1,2,3,4,5,6,8}}
cross={0,1,2,3,4,6}
def options(a,b):
 return [p for p in range(-6,7) if all((a+b+s*2*p)%8==0 and (a+b+s*2*p)//4>=14 for s in (-1,1))]
def low(a,b,p):
 return [(s,(a+b+2*s*p)//4) for s in (-1,1) if (a+b+2*s*p)//4 in (14,16)]
def tri(L,P,ban18=False):
 G=[[0]*3 for _ in range(3)]
 for i in range(3):G[i][i]=L[i]
 for (i,j),p in zip(combinations(range(3),2),P):
  G[i][j]=G[j][i]=p
  if ban18 and any((L[i]+L[j]+2*t*p)//4==18 for t in (-1,1)):return False
 for i in range(3):
  j,k=[a for a in range(3) if a!=i]
  for (s,t),(v,u) in product(low(L[i],L[j],G[i][j]),low(L[i],L[k],G[i][k])):
   num=L[i]+s*G[i][j]+v*G[i][k]+s*v*G[j][k]
   assert num%4==0
   b=abs(num)//4
   if b not in (K[t] if t==u else cross):return False
 # all 3 midpoints orthogonal equal32: an actual axis has four angle8 partners
 if all(l==32 for l in L) and not any(P):return False 
 return True
assert all(any(s[i]*s[j]*s[k]*s[l]==1 for i,j,k,l in ((0,3,5,2),(0,4,5,1),(1,3,4,2))) for s in product((-1,1),repeat=6))
for mode in (False,True):
 out=Counter()
 for L in cwr(range(22,35,2),3):
  for P in product(*(options(L[i],L[j]) for i,j in combinations(range(3),2))):
   if tri(L,P,mode):out[(L,tuple(sorted(abs(p) for p in P)),(P[0]*P[1]*P[2]>0)-(P[0]*P[1]*P[2]<0))]+=1
 expected={((34,34,34),(6,6,6),-1):4}
 if not mode:expected.update({((34,34,34),(2,2,6),-1):12,((34,34,34),(2,2,2),1):4})
 assert dict(out)==expected
 print('no18',mode,'real local candidates',len(out))
 for row,t in out.items():print(row,t)
