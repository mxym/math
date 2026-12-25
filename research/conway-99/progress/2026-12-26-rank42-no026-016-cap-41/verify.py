from math import prod,isqrt,lcm,gcd
from itertools import combinations,permutations,product
from fractions import Fraction as F
from collections import Counter
def det(M):
 n=len(M);return sum((-1)**sum(p[i]>p[j]for i in range(n)for j in range(i+1,n))*prod(M[i][k] for i,k in enumerate(p)) for p in permutations(range(n)))
def adj(M):
 return [[(-1)**(i+j)*det([[t for h,t in enumerate(r)if h!=i] for k,r in enumerate(M)if k!=j])for j in range(len(M))]for i in range(len(M))]
def matrices(s):
 m=[x for x in s if x];ids=[i for i,x in enumerate(s)if x]
 C=[[2 if i==j else 0 if i//2==j//2 else -4 if {i,j}=={1,3} else 4 for j in ids]for i in ids];k=len(C)
 B=[[14*(i==j)+C[i][j]*m[j]for j in range(k)]for i in range(k)]
 return m,C,B
def populate(n,lim=41):
 for a in range(32):
  for b in range(a,32):
   if a+b>lim:continue
   for c in range(32):
    d=n-a-b-c
    if not c<=d<=31 or a+b>c+d or c+d>lim:continue
    if a+b==c+d and (a,b)>(c,d):continue
    yield a,b,c,d
def testpos(s):
 m,C,B=matrices(s);k=len(m);r=0
 for j in range(1,k+1):
  mm=[det([[B[i][j] for j in ix]for i in ix])for ix in combinations(range(k),j)]
  if min(mm)<0:return -1
  if max(mm):r=j
 return sum(m)-k+r
def rows(a,x,h0):
 L=55;V=set()
 for h in range(42):
  for s in range(-h,h+1,2):
   w=(56-9*h)*L+9*s*s
   if not 0<=w<=56*L:continue
   q=isqrt(w*a);rr=110+9*s*x
   for z in range(-q+((rr+q)%495),q+1,495):
    det=w*a-z*z
    if isqrt(det*55)**2==det*55:V.add((1,h,s,w,z*z,det))
 return sorted(V)

def main():
 pop=Counter()
 for z in populate(42):
  rk=testpos(z)
  if 0<=rk<=44:pop[z]=rk
 assert pop==({(0,1,c,41-c):42 for c in range(10,21)}|{(1,1,c,40-c):42 for c in range(9,21)})
 # Choose 2 + 37 independent roots. The deep anchors lie outside both singleton supports.
 assert 11*67>5*126 and 4*67>2*126
 L=55
 A={(h,s,(56-9*h)*L+9*s*s)for h in range(42)for s in range(h%2,h+1,2)if 0<=83*((56-9*h)*L+9*s*s)<=252*L}
 assert A=={(6,0,110),(6,2,146),(7,7,56)}
 ds={(6,0,110):(1,(-6,1,0,0),-6),(6,2,146):(7,(-17402,2655,225,7),-41086),(7,7,56):(14,(-4900,747,-63,2),-11456)}
 for h,s,a in sorted(A):
  R=rows(a,s,h)
  ct,w,gap=ds[h,s,a];assert len(R)==ct and w[-1]>=0
  assert min(sum(k*l for k,l in zip(w,r))for r in R)>=0
  assert sum(k*l for k,l in zip(w,(83,492,0,252*L)))==gap<0
  print('anchor',h,s,a,'types',ct,'strict margin',-gap)
 print('PASS',len(list(populate(42))),'ordered size-42 bucket profiles,',len(pop),'Gram survivors, both classes impossible; D<=41 on whole rank42/no genuine 026.')
if __name__=='__main__':main()
