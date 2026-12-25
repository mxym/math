from fractions import Fraction as F
from functools import lru_cache
from itertools import product,combinations_with_replacement as multisets
from math import comb
def least(n,s):
 a,b=divmod(s,n);return n*a*a+(2*a+1)*b
def radius(j):
 s=220-4*j;q=880-18*j-least(44,4*j)
 return 15-F(121,55)-F((55*(2*j-44)+11*s)**2,55*(55*q-s*s))
V=[z for z in product(range(7),repeat=4)if sum(a*a for a in z)%7==4]
def rel(x,y):
 if x==y:return 7
 if all((a+b)%7==0 for a,b in zip(x,y)):return 8
 return sum(a*b for a,b in zip(x,y))%7
K=[0,10,0,7,-7,0,-10,42,-42]
W=[0,140,0,99,-99,0,-140,594,-594]
def kernel():
 assert len(V)==336
 p=(2,0,0,0);k=[K[rel(p,x)]for x in V]
 for y in V:assert sum(u*K[rel(x,y)]for x,u in zip(V,k))==28*W[rel(p,y)]
certs=[
 (12,33,4,[(0,1,140),(1,61,35),(2,7,1),(5,449,70),(6,461,70),(13,1,2)],F(49124,8435)),
 (12,32,0,[(0,1,140),(1,61,35),(2,7,1),(6,13,1),(13,1,2)],F(18104,8435)),
 (13,17,3,[(0,1,140),(1,279,140),(2,13,2),(5,207,35),(6,461,70),(11,3,4)],F(5562169,249620)),
 (13,16,0,[(0,1,140),(1,279,140),(2,13,2),(6,25,2),(11,3,4)],F(893114,62405))]
def receipt(j,n,f,dual,delta):
 q=comb(n,2);R=radius(j);du= int(14/(14-R));J=[1]*9+[0]*4
 A=[[-2*v for v in W]+[0]*4];B=[n*W[7]]
 def row(d,b):
  r=[0]*13
  for i,val in d.items():r[i]=val
  A.append(r);B.append(b)
 row({7:2},n*(du-1));row({12:1,0:-1},0)
 for i,k in [(9,6),(10,2),(11,4)]:row({i:1,k:-1},0)
 row({11:1},f)
 H=[1,1,0,1,1,1,0,1,1,1,1,-1,-1]
 for t in range(n):
  r=[-2*v for v in H];r[12]+=2*t;A.append(r);B.append(q+n*comb(t+1,2))
 C=[30,26,22,32,28,38,20,28,32,14,14,-14,-14]
 D=[(i,F(a,b))for i,a,b in dual];assert all(v>0 for i,v in D)
 assert all(C[k]+sum(v*A[i][k]for i,v in D)>=22*J[k]for k in range(13))
 assert 22*q-sum(v*B[i]for i,v in D)-R*n*n==delta>0
@lru_cache(None)
def wc(j,z,have):
 if j==12:return 32 if have else 31
 if j==13:return 16 if have else 15
 if j>=14:return {14:8,15:4,16:1}[j]
 return 55-j+z//4
@lru_cache(None)
def tri(a,b,c):
 if 2*max(a,b,c)>=a+b+c:return F(max(a,b,c),4)
 return F(a*b*c,2*(a*b+b*c+a*c)-a*a-b*b-c*c)
def search(have):
 bound=F(51 if have else 48,4);visited=set()
 for J in multisets(range(7,17),3):
  s=sum(J)
  if s<33:continue
  profiles=[(0,0,0)]
  if have:
   profiles.extend([(14,0,0),(0,14,0),(0,0,14)])
   if s>=36:profiles.extend((14-a,14-b,a+b) for a in range(15)for b in range(15-a))
  for z in profiles:
   w=tuple(wc(j,v,have)for j,v in zip(J,z))
   if (w,s)in visited:continue
   visited.add((w,s));b=7*(s-33)
   for u in range(min(b,max(0,w[0]-33))+1):
    for v in range(min(b-u,max(0,w[1]-33))+1):
     Wt=(min(w[0],33+u),min(w[1],33+v),min(w[2],33+b-u-v))
     bound=max(bound,tri(*Wt))
 return bound
def main():
 kernel()
 for data in certs:receipt(*data)
 # A fully paid four-clique has all j >=12, at most two edges of j<=14.
 assert 92-5*16==12 and 3*14+3*16<92
 assert F(4*3,8)+F(32-4,4)<12
 values=[search(i)for i in (0,1)]
 assert values==[F(961,80),F(51,4)],values
 out=[[int(c*n*n)for n in (334,223)]for c in values]
 assert out==[[1340066,597369],[1422339,634044]],out
 print("PASS 336-point integer Gram square; four strict finite-price receipts; real low-root deletion and three-axis budget; global rectangle coefficients",*values,"bounds",out)
if __name__=='__main__':main()
