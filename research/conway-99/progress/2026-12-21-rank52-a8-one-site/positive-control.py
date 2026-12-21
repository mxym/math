from math import comb,gcd
from collections import defaultdict
from functools import reduce
N=17
def conv(P,Q):
 R=[0]*(N+1)
 for i,x in enumerate(P):
  if x:
   for j,y in enumerate(Q[:N+1-i]):
    if y:R[i+j]+=x*y
 return R
def bc(e,k):
 if e>=0:return (-1)**k*comb(e,k) if e>=k else 0
 return comb(-e+k-1,k)
def sigma(n):return sum(d for d in range(1,n+1) if n%d==0)
E=[1]+[4*sigma(n)-(28*sigma(n//7)if n%7==0 else 0)for n in range(1,N+1)]
def ete(j):
 R=[1]+[0]*N
 for n in range(1,N+1):
  e=30+4*j+(30-4*j if n%7==0 else 0)
  Q=[0]*(N+1)
  for k in range(N//n+1): Q[n*k]=bc(e,k)
  R=conv(R,Q)
 return [0]*(10-j)+R[:N+1-(10-j)]

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
@lru_cache(None)
def AC(k):
 z={(0,0):(1,0)}
 for _ in range(9):
  zz=defaultdict(lambda:[0,0])
  for (m,l),(num,w) in z.items():
   for n in range(-N,N+2):
    l2=l+n*(n-1)//2
    if l2>N:continue
    ts=zz[m+n,l2];ts[0]+=num;ts[1]+=w+num*(9*n-k)**3
  z=zz
 return [z[k,l][1]for l in range(N+1)]
phi=[sum(i*i+i*j+2*j*j==n for i in range(-N-3,N+4)for j in range(-N-3,N+4))for n in range(N+1)]
E8=[1]+[240*sum(x**3 for x in range(1,n+1)if n%x==0)for n in range(1,N+1)]
res={}
for c in (0,1):
 r=7 if c else 1
 ea=E8 if c else [E8[n//7] if n%7==0 else 0 for n in range(N+1)]
 rt=[1]
 for fac in [ea]*4+[phi]*5: rt=conv(rt,fac)
 oo=[F(0)for _ in range(N+1)]
 for a in range(1,5):
  k=(7*a if c else 4*a)%9
  ac=AC(k)
  # core Q7 with its 9-primary vector in the second coordinate
  box=2*isqrt(14*N)+4
  core=defaultdict(lambda:[F(0),F(0)]) # linear moment and cubic trace-free at rest energy 0
  for u0 in range(-box,box+1):
   for v0 in range(-box,box+1):
    if (u0+v0)%3:continue
    U,W=3*u0,3*v0+7*a
    if c and ((2*U+W)%7 or (U+4*W)%7):continue
    n2=2*(U*U+U*W+2*W*W)
    num=n2+r*r*k*(9-k)
    assert num%(18*r)==0
    n=num//(18*r)
    if n>N: continue
    l=F(7*(U+W),3)
    core[n][0]+=l
    core[n][1]+=l
  for n,(l,hh) in core.items():
   for j,acw in enumerate(ac):
    z=n+r*j
    if z>N: break
    if not acw: continue
    for m,rc in enumerate(rt[:N-z+1]):
     if rc: oo[z+m]+=rc*acw*hh
 res[c]=oo
basis=[ete(10-j) for j in range(N+1)]
cc={}
for c,oo in res.items():
 out=[]
 for i in range(N+1):
  out.append(oo[i]-sum(basis[j][i]*out[j] for j in range(i)))
 cc[c]=out
for i in range(N+1):
 j=20-i
 if 0<=j<=N:
  assert cc[0][i]==+F(7)**(2*i-25)*cc[1][j],(i,cc[0][i],cc[1][j])
assert any(cc[0])
print('Nontrivial odd×odd rank52 positive control: all',2*N-19,'shared inverse coefficients agree.',cc[0][12])
