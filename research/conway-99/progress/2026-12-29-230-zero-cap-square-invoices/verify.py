from itertools import combinations, product
from math import comb
def C(n,s):
 q,r=divmod(s,n);return (n-r)*q*q+r*(q+1)**2
def rob(m,c,u,v):
 return 2*m*m+c*c+u*u+v*v+C(11,8*m-c-u)+C(11,8*m-c-v)+C(10,6*m-u-v)+C(61,2*m+c+u+v)
for m,d,mincost,ex in ((6,19,510,0),(10,18,1370,5)):
 assert min(rob(m,*x)for x in product(range(m+1),repeat=3))==mincost
 assert (30-d)*m*m+d*m-mincost==2*ex
def rank(a):
 z=[r[:] for r in a];p=0;n=len(z)
 for j in range(n):
  i=next((i for i in range(p,n)if z[i][j]%7),None)
  if i is None:continue
  z[i],z[p]=z[p],z[i];row=z[p];h=pow(row[j],-1,7)
  for i in range(p+1,n):
   t=z[i][j]*h%7
   if t:z[i]=[(u-t*v)%7 for u,v in zip(z[i],row)]
  p+=1
 return p
m=10;w=[[0]*m for _ in range(m)];seen=set();counts=[0]*6
def gen(k,n):
 es=tuple((i,j,w[i][j])for i in range(n)for j in range(i)if w[i][j])
 if es in seen:return
 seen.add(es);counts[k]+=1
 assert rank([[1 if i==j else 4-w[i][j]for i in range(m)]for j in range(m)])>6
 if k==5:return
 for i in range(min(m,n+1)):
  for j in range(i+1,min(m,n+2 if i==n else n+1)):
   w[i][j]+=1;w[j][i]+=1;gen(k+1,max(n,j+1));w[i][j]-=1;w[j][i]-=1
gen(0,0);assert counts==[1,1,4,23,168,1483]
assert (-2)**5*16%7==6 and 6 not in {i*i%7 for i in range(7)}
assert (4,40,51)==(4,4*(14-2-2),99-4-4-40)
assert 2*(18-4)*3>2*40
assert max(sum(a[i]!=a[j]for i,j in combinations(range(3),2))for a in product((0,1),repeat=3))==2
assert all(x in (20,22,24)for x in range(20,25,2))
assert (99*(comb(14,2)-7),99*84//4)==(8316,2079)
assert (8316*9,8316*5,2079*4)==(74844,41580,8316)
assert sum(counts)==1680
print('PASS: square involution 4/40/51; 84>80; single-cap integer costs 510,1370; finite defect graphs',counts,'; marked thresholds 8316,74844,41580.')
