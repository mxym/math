from fractions import Fraction as F
from math import comb
from itertools import product,combinations
from functools import cache
def C(n,k):
 if k<0 or n<k:return 0
 return comb(n,k)
@cache
def poly(d,s,k): # remove s−1 first polys from inclusion kernel C(k-d,s); zonal Gram in J(7-d,4-d)
 n=7-d;m=4-d
 if s==0:return F(1)
 v=F(C(k-d,s))
 # inclusion kernel decomposes into lower orthogonal idempotents; subtract diagonal-normalised lower polys
 for j in range(s):
  den=sum(C(m,l)*C(n-m,m-l)*poly(d,j,l+d)**2 for l in range(m+1))
  num=sum(C(m,l)*C(n-m,m-l)*poly(d,j,l+d)*C(l,s) for l in range(m+1))
  v-=F(num,den)*poly(d,j,k)
 return v
@cache
def ker(d,s,k,u):
 return sum((-1)**h*C(k-u,h)*C(u,d-h) for h in range(d+1))*poly(d,s,k)
@cache
def gh(h,x):
 d=30;R=F(31,2)
 if h==0:return F(1)
 if h==1:return x/R
 return ((2*h+d-4)*x/R*gh(h-1,x)-(h-1)*gh(h-2,x))/(h+d-3)
# gh normalized diagonal recurrence
from fractions import Fraction as F
from itertools import combinations

from functools import cache
def dotn(a,b):return F((20 if a==b else -8 if a^1==b else -1),49)
def dotnf(a,z):return F(-6 if a in z else 1,49)
d=F(87,196);adv=F(-25,196);non=F(3,196)
def dots(a,z):return sum(dotn(a,w)for w in z)
def ss(x,z):return sum(dotn(u,w)for u in x for w in z)
LL=list(range(14));FF=[z for z in combinations(LL,2) if z[0]^1!=z[1]]
def egrp():
 # S_N=sum_N e_u^3, S_F=sum_F e_z^3, C=sum_F sym(e_z,e_z,s_z) with s_z=sum_N(z) e_u.
 z=(0,2)
 cN=sum(dotnf(x,z)**2*dots(x,z) for x in LL)*84
 cF=(d*d*sum(dotnf(a,z)for a in z)
    +sum(non**2*sum(dotnf(a,x) for a in z)for x in FF if x!=z)
    +(adv**2-non**2)*(2*F(-5,49)+10*F(2,49)))*84
 # ss for adjacency sums=(21|x cap z|−7mate(x,z)−4)/49
 as2=F(21*2-7*2-4*12,49)
 c2=(sum((d if x==z else non)**2*ss(z,x)+2*(d if x==z else non)*sum(dotnf(a,x) for a in z)**2 for x in FF)
     +(adv**2-non**2)*as2+2*(adv-non)*(2*F(-5,49)**2+10*F(2,49)**2))*28
 G=[[F(2136,2401),F(-720,2401),cN],[F(-720,2401),F(25335,4802),cF],[cN,cF,c2]]
 v=[F(60,49),F(-276,49),F(160,49)]
 return G,v
def solve(G,v):
 A=[row[:]+[v[i]]for i,row in enumerate(G)]
 for i in range(len(A)):
  a=A[i][i]
  assert a>0
  A[i]=[z/a for z in A[i]]
  for j in range(len(A)):
   if i==j:continue
   coeff=A[j][i];A[j]=[x-coeff*y for x,y in zip(A[j],A[i])]
 return sum(x*row[-1]for x,row in zip(v,A))

def augment():
 G,v=egrp()
 def aab(aa,ab,ba,bb):return F(aa*aa*bb+2*aa*ab*ba,3)
 lower=[sum(dotn(a,x)**2*dotn(a^1,x) for a in LL for x in LL),sum(dotnf(a,z)**2*dotnf(a^1,z) for a in LL for z in FF),sum(aab(dotnf(a,z),dots(a,z),dotnf(a^1,z),dots(a^1,z)) for a in LL for z in FF)]
 for i,x in enumerate(lower):G[i].append(x)
 G.append(lower+[sum(aab(dotn(a,x),dotn(a,x^1),dotn(a^1,x),dotn(a^1,x^1))for a in LL for x in LL)])
 v.append(F(-24,49));return G,v

@cache
def ho(n,a,b,x,d=43):
 if n==0:return F(1)
 if n==1:return x
 return F(2*n+d-4,n+d-3)*x*ho(n-1,a,b,x,d)-F(n-1,n+d-3)*a*b*ho(n-2,a,b,x,d)
N,FAR=14,84
diag=[F(20,49), F(87,196)]
inside=[[ (1,F(20,49)),(1,F(-8,49)),(12,F(-1,49))],[(1,F(87,196)),(12,F(-25,196)),(71,F(3,196))]]
cross=[(12,F(-6,49)),(72,F(1,49))]
vals=[[(4,F(5,7)),(10,F(-2,7))],[(1,F(9,7)),(25,F(-5,7)),(58,F(2,7))]]
def gain(h):
 G=[[sum((N,FAR)[i]*n*ho(h,diag[i],diag[j],x) for n,x in (inside[i] if i==j else cross)) for j in range(2)]for i in range(2)];G[1][0]=G[0][1]
 v=[sum(n*ho(h,F(22),diag[i],x) for n,x in vals[i]) for i in range(2)]
 det=G[0][0]*G[1][1]-G[0][1]**2
 if det==0:
  if G[0][0]:return v[0]**2/G[0][0]
  return F(0)
 return (G[1][1]*v[0]**2+G[0][0]*v[1]**2-2*G[0][1]*v[0]*v[1])/det

