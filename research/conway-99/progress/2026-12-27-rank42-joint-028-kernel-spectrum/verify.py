from math import comb,isqrt
from fractions import Fraction as Rat
import numpy as np
from collections import Counter
S=Rat(105,4);M=33614;Dlo=221352767
Dhi=49**5*457**2//(4*M)
def cub(n,j,s):
 a=comb(n,j)**2*s**j/Rat(n)**j
 z=isqrt(a.numerator//a.denominator)
 return z+int(z*z<a)
LA=[cub(2,j,Rat(555)) for j in range(3)]
SA=[cub(4,j,S) for j in range(5)]
bd=[sum(LA[i]*SA[j-i] for i in range(3) if 0<=j-i<5)for j in range(7)]
def hs(x):
 n=len(x)-1
 pow=[n]
 for k in range(1,2*n-1):
  pow.append(-sum(x[j]*pow[k-j] for j in range(1,min(k-1,n)+1))-(k*x[k] if k<=n else 0))
 G=[[pow[i+j]for j in range(n)]for i in range(n)]
 for j in range(n):
  a=G[j][j]
  if a<0:return False
  if a==0:
   if any(G[j][j+1:]):return False
   continue
  # scale by exact previous pivot to keep entries short if needed; degree <=6 so unscaled fine.
  for i in range(j+1,n):
   for k in range(j+1,n):G[i][k]=a*G[i][k]-G[i][j]*G[j][k]
 return True
def shift(cs,u):
 n=len(cs)-1
 return [sum(cs[i]*comb(n-i,j-i)*u**(j-i)for i in range(j+1)) for j in range(n+1)]
def var(c):
 c=[v for v in c if v];return sum(a*b<0 for a,b in zip(c,c[1:]))
def run(h):
 p=(h*h-555)//2;out=Counter();cases=[]
 for c in range(-(bd[3]//7)*7,bd[3]+1,7):
  if (c-p)%2 or (1+h+p-c)%49:continue
  for t in (0,-9604,9604):
   ev=[j for j in range(-(bd[5]//343)*343,bd[5]+1,343) if t or abs(j) in (0,5145,5488)]
   dv=list(range(-(bd[4]//49)*49,bd[4]+1,49))
   d,e=np.meshgrid(np.array(dv,'int64'),np.array(ev,'int64'));d=d.ravel();e=e.ravel()
   A=49+p+d//49+t//2401;B=-7*h+c//7+e//343;X=A+B;Y=A-B
   Z=X*Y
   s3=h**3-3*h*p-3*c;s4=h*s3-555*p-c*h-4*d
   ok=(d%2==e%2)&(Z*16807>=2*Dlo)&(Z*16807<=2*Dhi)&(Z%4==0)&(32*s4>=(4*555-105)**2)
   ok &= (6*555-h*h)*(6*s4-555**2)>=(6*s3-555*h)**2
   d=d[ok];e=e[ok];out['det+moment']+=len(d)
   # Newton inequalities at every indicated integer shift. All products are bounded in the verifier.
   for u in [0,-1,1,-3,3,-5,5,-8,8]:
    if not len(d):break
    a=shift([1,-h,p,c,d,e,t],u);ok=np.ones(len(d),dtype=bool)
    for j in range(1,6):
     k1=comb(6,j-1)*comb(6,j+1);k2=comb(6,j)**2
     assert max(int(np.max(np.abs(x))) for x in a)**2*max(k1,k2)<2**63
     ok &= k1*a[j]**2>=k2*a[j-1]*a[j+1]
    d=d[ok];e=e[ok]
   out['newton']+=len(d)
   for dd,ee in zip(d,e):
    f=[1,-h,p,c,int(dd),int(ee),t]
    if var(shift(f,7))+var([a*(-1)**j for j,a in enumerate(shift(f,-7))])!=2:continue
    if not hs(f):continue
    X=sum(a*7**(6-j)for j,a in enumerate(f))//2401;Y=sum(a*(-7)**(6-j)for j,a in enumerate(f))//2401
    r=1
    for a in f[::-1]:
     if a:break
     r+=1
    cases.append((f,X,Y,r));out['r'+str(r)]+=1
 print(h,bd,dict(out),'drange',min((x*y for f,x,y,r in cases),default=0)*16807//2,max((x*y for f,x,y,r in cases),default=0)*16807//2,flush=True)
 return cases
from itertools import combinations,permutations,product
from fractions import Fraction
def det(A):
 n=len(A)
 return sum((-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])*prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
from math import prod
def geom(r,N):
 num=Counter();GSET=set()
 for prod0 in product(range(-1,2),repeat=(r-1)*(r-2)//2):
  a=[[4*int(i==j) for j in range(r)]for i in range(r)]
  for (i,j),v in zip(combinations(range(r-1),2),prod0):a[i][j]=a[j][i]=v
  for ps in product(range(-2,3),repeat=r-1):
   for i,v in enumerate(ps):a[i][-1]=a[-1][i]=v
   for b in (4,6):
    a[-1][-1]=b;D=det(a)
    if not (32 if r==3 else 64)<=D<=N:continue
    tv=np.array([v for v in product(range(-1,2),repeat=r) if v>(0,)*r],int);G=np.array(a)
    norms=np.sum((tv@G)*tv,axis=1);ss=tv[norms==4]
    if min(norms)<4 or np.max(abs(ss@G@ss.T-4*np.eye(len(ss),dtype=int)))>1:continue
    indep=any(det(rows)!=0 for rows in combinations(ss.tolist(),r));assert indep
    num[D]+=1;GSET.add(D)
 return GSET,num
if __name__=='__main__':
 dg={2:{15,16}}
 for r,N,tar in [(3,60,{50,54,56,60}),(4,173,{125,160,165})]:
  dg[r],ct=geom(r,N);assert dg[r]==tar
  print('kernel dimension',r,'grid forms by determinant',sorted(ct.items()))
 out=[]
 for h in [-37,-23,-9,5]:
  p=run(h);keep=[]; why=Counter()
  for f,X,Y,r in p:
   assert r in dg
   dc=abs(f[7-r])//7**(5-r);assert abs(f[7-r])==dc*7**(5-r)
   if r>2:assert dc<=({3:60,4:173}[r])
   for d in sorted(dg[r]):
    if dc%d:continue
    keep.append((f,X,Y,r,d));why[r,d]+=1
  print('REAL NECESSARY rows h=',h,'pairs',sorted(why.items()),'total',len(keep))
  out+=keep
 assert len(out)==39
 for row in out:print('SPECTRUM',*row)
 print('PASS at least two independent signed 028 transfer axes; 39 necessary arithmetic spectra.')
