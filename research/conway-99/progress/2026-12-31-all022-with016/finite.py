"""Unrestricted radical dimension, literal F7 pivot census and integral multiplicities."""
from itertools import combinations,product,permutations
from math import comb
from functools import lru_cache
from collections import Counter
def inv(m):
 n=len(m);a=[[x%7 for x in row]+[int(i==j)for j in range(n)]for i,row in enumerate(m)]
 for j in range(n):
  i=next((r for r in range(j,n)if a[r][j]),None)
  if i is None:return
  a[j],a[i]=a[i],a[j];f=pow(a[j][j],-1,7);a[j]=[z*f%7 for z in a[j]]
  for i in range(n):
   if i!=j:
    d=a[i][j];a[i]=[(x-d*y)%7 for x,y in zip(a[i],a[j])]
 return [v[n:]for v in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def covers():
 for r in range(1,6):
  ij=list(combinations(range(1,r),2))
  for bs in product((3,4),repeat=len(ij)):
   M=[[4]*r for i in range(r)]
   for (i,j),b in zip(ij,bs):M[i][j]=M[j][i]=b
   J=inv(M)
   if J is None:continue
   rows=[(4,)+t for t in product((3,4),repeat=r-1)]
   dual={t:tuple(dot(s,t)%7 for s in J)for t in rows}
   rows=[t for t in rows if dot(t,dual[t])%7==4]
   basis=[tuple(row)for row in M];other=[t for t in rows if t not in basis]
   def add(v,c):
    yield v
    for idx,u in enumerate(c):
     yield from add(v+[u],[t for t in c[idx+1:]if dot(t,dual[u])%7 in (3,4)])
   for v in add(basis,other):
    yield r,tuple(tuple((3 if dot(t,dual[u])%7==3 else -3)for u in v)for t in v)
# Test actual switching-isomorphism (not a coarse hash). A signed triangle product determines all pair signs once signs to one pivot are normalized.
def iso(A,B):
 n=len(A)
 if len(B)!=n:return False
 X=[(i,j,A[0][i]*A[i][j]*A[j][0])for i,j in combinations(range(1,n),2)]
 for p in permutations(range(n)):
  k=p[0]
  if all(s==B[k][p[i]]*B[p[i]][p[j]]*B[p[j]][k]for i,j,s in X):return True
 return False
@lru_cache(None)
def ledger():
 boards=[];counts=Counter()
 for r,M in covers():
  counts[r,len(M)]+=1
  if not any(a==r and iso(M,R)for a,R in boards):boards.append((r,M))
 assert counts=={(1,1):1,(3,3):1,(4,4):1,(5,5):28,(5,6):120,(5,7):120}
 pts={(0,0,0)};sizes=Counter()
 for rank,M in boards:
  h=len(M);neg=[]
  for k in range(1,h+1):
   for I in combinations(range(h),k):
    if all(M[x][y]*M[y][z]*M[z][x]<0 for x,y,z in combinations(I,3)):neg.append(I)
  rep=[]
  def go(i):
   if i==h:
    n=sum(rep);d=sum(comb(m,2)for m in rep) if rank>=4 else 0;c=comb(n,2)
    pts.add((n,d,c));pts.add((n,c,c));return
   for a in range(1,8):
    rep.append(a)
    if not all(sum(rep[x]for x in I)<=7 for I in neg if I[-1]==i):
     rep.pop();break
    go(i+1);rep.pop()
  go(0);sizes[rank,h]+=1
 assert len(boards)==8 and max(n for n,d,c in pts)==16
 return pts
if __name__=='__main__':
 p=ledger();print('PASS: all 271 literal pivot/extension boards, eight signed types; max physical population',max(n for n,d,c in p),'ledger endpoints',len(p))

