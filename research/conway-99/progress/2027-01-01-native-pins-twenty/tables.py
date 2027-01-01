from itertools import product,combinations
from collections import defaultdict
def rk(a):
 a=[row[:] for row in a];r=0;d=1
 for j in range(len(a[0])):
  i=next((k for k in range(r,len(a)) if a[k][j]%7),None)
  if i is None:continue
  if i!=r:a[r],a[i]=a[i],a[r];d=-d
  v=a[r][j]%7;d=d*v%7
  for k in range(r+1,len(a)):
   c=a[k][j]*pow(v,-1,7)%7
   a[k]=[(x-c*y)%7 for x,y in zip(a[k],a[r])]
  r+=1
  if r==len(a):break
 return r,d%7
vals=[(a*b,tuple(int((a,b)==(u,v))for u,v in product((1,-1),repeat=2)))for a,b in product((1,-1),repeat=2)]+[(2,(2,1,1,2)),(-2,(1,2,2,1)),(4,(0,1,1,0)),(-4,(1,0,0,1))]
def stages(n,s):
 G=[[0]*n for i in range(n)]
 for (j,i),v in zip(((j,i) for j in range(n)for i in range(j)),s):G[i][j]=G[j][i]=vals[int(v)][0]%7
 return G
def states(n,s):
 G=stages(n,s);r=rk(G)[0];I=next(J for J in combinations(range(n),r) if rk([[G[i][j]for i in J]for j in J])[0]==r)
 det=rk([[G[i][j]for i in I]for j in I])[1];rd=6-r
 assert det in [1,2,4] and rd<=2
 B=[tuple(G[i][j]for j in I) for i in range(n)]
 maxstrong=[3-sum(G[i][j]in(3,4)for j in range(n)) for i in range(n)]
 byval=defaultdict(list)
 for v,t in vals:byval[v%7].append(t)
 # Generate residual F7 x; diagonal(I_r Gram, 1's complement), base anchor radical zero in anisotropic complement.
 # map a six-dimensional vector to its six covariant dimensions
 AR=[[]for _ in range(7)]
 for u in product(range(7),repeat=rd):AR[-sum(x*x for x in u)%7].append(u)
 out=set();rows=0
 for c in product(range(7),repeat=r):
  if not any(c):continue
  row=tuple(sum(x*y for x,y in zip(c,g))%7 for g in B)
  if 0 in row:continue
  cov=tuple(row[i]for i in I);zz=AR[sum(x*y for x,y in zip(cov,c))%7]
  if not zz:continue
  M=sum(1<<i for i,val in enumerate(row)if val in(3,4))
  if M.bit_count()>1 or any((M>>i)&1 and not maxstrong[i] for i in range(n)):continue
  rows+=1
  for tt in product(*(byval[y]for y in row)):
   b=sum((tt[i][0]-tt[i-1][2])%3*3**i for i in range(n))
   e=sum((tt[i][1]-tt[i-1][3]+2)%3*3**i for i in range(n))
   for u in zz:out.add((b,e,M,*(cov+u),*(c+u)))
 return rows,sorted(out)
