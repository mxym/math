from itertools import product
from collections import Counter
# affine rank-1 matrices with determinant quadratic; normalized bilinear dot a*d'+d*a'-b*c'-c*b'.
G=[x for x in product(range(7),repeat=4)if any(x)and (x[0]*x[3]-x[1]*x[2])%7==0]
def dot(x,y):return (x[0]*y[3]+x[3]*y[0]-x[1]*y[2]-x[2]*y[1])%7
A={x:{y for y in G if dot(x,y) in (2,4)}for x in G};H=Counter()
def bk(c,p,e):
 if not(p or e):H[len(c)]+=1;return
 w=max(p|e,key=lambda x:len(A[x]&p))
 for x in sorted(p-A[w]):bk(c+(x,),p&A[x],e&A[x]);p.remove(x);e.add(x)
bk((G[0],),set(A[G[0]]),set())
print(len(G),len(A[G[0]]),H)
assert H=={4:1274,6:147}
from itertools import product
from collections import Counter
def sphere(k):
 v=[x for x in product(range(7),repeat=k)if x<tuple(-a%7 for a in x) and sum(a*a for a in x)%7==1]
 dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
 a={x:{y for y in v if x!=y and dot(x,y) in (0,1,6)}for x in v}
 return v,a,dot
def graph(k):
 v,a,dot=sphere(k);u=v[0];H=Counter();C=[]
 def bk(l,p,e):
  if not(p or e):H[len(l)]+=1;C.append(l);return
  w=max(p|e,key=lambda z:len(a[z]&p))
  for z in sorted(p-a[w]):bk(l+(z,),p&a[z],e&a[z]);p.remove(z);e.add(z)
 bk((u,),set(a[u]),set())
 return C,H,dot
for k,H0 in [(2,{2:1}),(3,{3:2}),(4,{4:1358,7:8})]:assert graph(k)[1]==H0
from fractions import Fraction as F
from math import ceil
u=F(2239139,2160231);v=F(162274,2160231);w=F(11867800,213862869);b=F(843941271446,71287623)
M=0;opts=[]
for h in __import__('itertools').product(range(39),range(20),range(14),range(6)):
 n=sum((i+1)*c for i,c in enumerate(h))
 if n<1 or n>38:continue
 c1,c2,c3,c4=h
 if c4>=2 and (sum(h)>5):continue
 if c4==1 and sum(h)>8:continue
 if c3+c4>5 or (c3+c4>=2 and c2+c3+c4>5) or (c3+c4==1 and c2>7):continue
 d=c2+3*c3+6*c4
 # small different-fiber pairs: degree in real occurrences; LP-relaxation only for valid upper bound
 D=[min(6*(4-i),sum(j*(h[j-1]-(j==i)) for j in range(1,5-i))) for i in (1,2,3,4)]
 # negative accidental capacity for i=4? no terms return0
 z=min(sum((i+1)*h[i]*D[i] for i in range(4))//2,9*n-6*d)
 z=min(z,c1*D[0]+2*c2*D[1],c1*D[0]+min(2*c2*(c2-1),c2*D[1]))
 if z<0 or n*n*F(63,10)>144*n+8*(d+z):continue
 opts.append((u*d+v*z,n,h,d,z))
 if u*d+v*z>M:M=u*d+v*z;opt=(n,h,d,z)
print(M,opt,float(M),ceil((b+w*1772)/M))
assert M==30*u and all(i[2]==(0,0,0,5)for i in opts if i[0]==M)
H=max(u/8,v);E8=ceil(b/(52*H-w));E6=ceil((b+w*E8)/(12*H));assert (E8,E6)==(1772,7678)
assert ceil((b+w*E8)/M)==384
M2=max(i[0]for i in opts if i[3]==0);assert ceil((b+w*E8)/M2)==520
assert max(i[0] for i in opts if i[2][3]<5)==F(21418957,720077)
print("PASS E8>=1772, E6>=7678, L024>=384; no native mixed-box => L024>=520.")
