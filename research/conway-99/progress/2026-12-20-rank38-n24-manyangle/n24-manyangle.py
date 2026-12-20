"""Exact integer lower bound for a fixed Conway graph local star's summed fields. Standard library."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from math import comb
def lowsq(n,k):a,b=divmod(k,n);return (n-b)*a*a+b*(a+1)**2
def fieldbound(m,weak,theta=7):
 p=F(553,68)if weak else F(35,4);mx=24*m+theta*m*(m-1);B=mx-p*m*m
 if B<0:return mx+1,mx
 sizes=[4,6,6,12,24,6,24,12]
 av=[F(3,17),F(-2,17),F(31,68),F(11,68),F(11,68),F(-9,68),F(-9,68),F(-9,68)]if weak else [F(0),F(0),F(1,2),F(1,4),F(1,8),F(0),F(-1,8),F(-1,4)]
 dom=[{k for k in range(-n*m,n*m+1)if (k-n*m*x)**2<=n*B}for n,x in zip(sizes,av)]
 if not weak:dom[0]={0}
 best=mx+1
 for M,a,b,d in product(dom[0],dom[2],dom[3],dom[5]):
  c=12*m-M-2*a-b;e=-4*M-b-2*d;r=5*M-6*m-c-e
  if r%2 or -M not in dom[1]or c not in dom[4]or e not in dom[6]or r//2 not in dom[7]:continue
  v=5*m*m+sum(lowsq(n,k)for n,k in zip(sizes,[M,-M,a,b,c,d,e,r//2]));best=min(best,v)
 return best,mx
def minrank(m,b):
 # Every deficient off-diagonal is a positive integral weight; up to b weight and up to2b nonisolated vertices.
 # Generate all graphs up to relabeling in a 2b-vertex container, add diagonal3, subtract weights mod 7.
 from itertools import combinations_with_replacement
 n=min(m,2*b)
 if not n:return m
 def rank(M):
  a=[r.copy()for r in M];p=0
  for j in range(n):
   u=next((u for u in range(p,n)if a[u][j]%7),None)
   if u is None:continue
   a[p],a[u]=a[u],a[p];k=pow(a[p][j],-1,7)
   for t in range(p+1,n):
    r=a[t][j]*k%7
    for z in range(j,n):a[t][z]=(a[t][z]-r*a[p][z])%7
   p+=1
  return p+m-n
 small=m
 for c in range(b+1):
  for ed in combinations_with_replacement(combinations(range(n),2),c):
   A=[[3*int(i==j)for j in range(n)]for i in range(n)]
   for i,j in ed:A[i][j]-=1;A[j][i]-=1
   small=min(small,rank(A))
 return small
if __name__=='__main__':
 for m,w in [(14,True),(9,False)]:
  mn,mx=fieldbound(m,w);b=(mx-mn)//2
  print('m,weak,min,max,dot-deficit,least residue rank:',m,w,mn,mx,b,minrank(m,b))
def maxflags():
 best=0
 for p in range(1,13):
  for q in range(4,13):
   if p+q>17:continue
   for j,k,l in product(range(p+1),range(p+1),range(2)):
    h=j+k+l
    if h>p or k+2*l>6 or (l and(k>2 or q<6))or(k and q<5):continue
    if (k>=2 and q<8)or(l and k and q<9)or(l and j and q<8)or(q==8 and k>=3):continue
    n=4*j+5*k+6*l;x,r=divmod(n,q)
    if n>4*q+6 or (q-r)*comb(x,2)+r*comb(x+1,2)>2*comb(h,2)or 6*j+10*k+15*l>q*(q-1):continue
    best=max(best,j+5*k+15*l)
 return best
if __name__=='__main__':assert maxflags()==31;print('cap per unordered pair of signed fields:',maxflags(),'; distinct pairs:',(98994+30)//31)
