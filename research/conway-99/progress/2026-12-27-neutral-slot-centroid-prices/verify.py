from itertools import combinations,product
from fractions import Fraction as F
from math import comb,isqrt
N=(6,12,24,6,24,12);z=(4,2,1,0,-1,-2)
assert F(7,4)*2+F(7,2)*F(6,7)+F(63,32)*F(8,7)==F(35,4)
assert sum(n*v*v for n,v in zip(N,z))==240 and sum(n*v for n,v in zip(N,z))==24
def cell(k,j,T):
 n,v=N[j],z[j]; q,r=divmod(T,n)
 return (n-r)*(8*q-k*v)**2+r*(8*q+8-k*v)**2
expected=(0,336,960,1104,768,1104,960,336) # 64 times the lower bound
for k in range(8):
 vals=[]
 for j in (0,1,3):
  s=k*z[j]*N[j];m=isqrt(22*64*N[j])
  vals.append([T for T in range((s-m)//8-1,(s+m)//8+2) if cell(k,j,T)<=64*22])
 best=64*22
 for a,b,d in product(*vals):
  ts=[a,b,12*k-2*a-b,d,-b-2*d,-9*k+a+b+d]
  cc=sum(cell(k,j,t) for j,t in enumerate(ts))
  if cc<best:best=cc
 assert best==expected[k],(k,best)
for k,t,d in [(3,138,48),(4,264,46),(5,414,42),(8,1104,40),(7,840,40)]:
 assert k*k*F(69,4)-F(expected[k%8],64)==t
 assert (t<comb(k,2)*d) if k!=7 else (t==comb(k,2)*d)
g=[[(26 if i==j else 6)%7 for j in range(7)] for i in range(7)]
for j in range(7):
 k=next(k for k in range(j,7) if g[k][j]%7);g[j],g[k]=g[k],g[j]
 c=pow(g[j][j],-1,7);g[j]=[v*c%7 for v in g[j]]
 for k in range(7):
  if j!=k:g[k]=[(u-g[k][j]*v)%7 for u,v in zip(g[k],g[j])]
assert g==[[int(i==j) for j in range(7)] for i in range(7)]
for c in range(45,86,2):
 w=F(2*(99-c),69)
 if c<=59:assert w>=F(80,69)
 if 59<=c<=69:
  t=1-w;assert 1-(30*t*t-1)/29>=F(139200,138069)>1
print('PASS: rational 35/4 sphere; eight integral marginal minima; four all-rank clique thresholds and rank-38 determinant; all middle tensor weights')