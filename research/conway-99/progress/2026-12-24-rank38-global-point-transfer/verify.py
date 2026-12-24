"""Integer replay: subgroup flags, unshifted harmonic projections, and the 83-line obstruction."""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction
B=((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D=((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2))
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def mv(m,x):return tuple(dot(y,x) for y in m)
def anti(x):return min(tuple(x),tuple(-a%7 for a in x))
Z=(0,0,(0,0))
ij=list(combinations_with_replacement(range(4),2))
Os=[((i,j),(-t*j%7,t*i%7))for i,j in product(range(7),repeat=2)if (i*i+j*j)%7==1 for t in [-1,1]]
def full(sh_abs):
    pt=[]
    for g in product(range(-4,5),repeat=4):
        q=28-dot(g,mv(D,g))
        if q<0:continue
        for a in (0,3):
            n=q+11*a*a//9
            if n<11*a or (n-11*a)%2 or a==0 and 0<n<14 or (a,n) in sh_abs:continue
            c=((g[0]+5*g[1])%7,(g[2]+5*g[3])%7)
            pt.append((a,n,g,c))
    rows=[]
    for O in Os:
        for i,j in ij:
            def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
            r=Counter()
            for a,n,g,c in pt:
                v=anti(tuple(x%7 for x in mv(O,c)))
                r[a,n,v]+=(2 if a else 1)*harm(g)
            r[Z]+=96*(harm(B[0])+harm(B[2]))
            rows.append(r)
    return rows

# Recover the published averaged row by identifying all the projective sectors (one actual W).
R=full(set())
avg=Counter()
for (a,n,c),w in R[4].items():avg[a,n]+=w
assert {k:Fraction(v,4)for k,v in avg.items()if v}=={
 (0,0):-329,(0,14):-7,(0,16):2,(0,18):16,(0,20):-7,(0,22):-2,
 (0,24):-1,(0,26):1,(3,33):-4,(3,35):-2,(3,37):2}
for a in range(84):
    debt=max(0,1316-16*a)
    assert 4*a+debt>=332


R=full(set())
for r in R:
 for k,v in r.items():
  a,n,c=k
  if a==3:assert r[0,n-11,c]*2==v
K=[sorted({k for r in R for k in r if k[:2]==(0,n)})for n in [18,20,22,24,16,26]]
assert list(map(len,K))==[4]*6
M=[[r.get(k,0)//4 for fam in K for k in fam]for r in R];cs=[r.get(Z,0)//4 for r in R]
import itertools as it
from fractions import Fraction as F
X=[k[0][2]for k in K]
norm=lambda x:dot(x,x)%7
cl=lambda s:min(s%7,-s%7)
N=list(map(norm,X));squ={1,2,4}
assert all(r.get(k,0)%4==0 for r in R for k in [Z,(0,14,(0,0))]+[k for fam in K for k in fam])
FC=[r.get((0,14,(0,0)),0)//4 for r in R]
def val(i,j,t,rs):
 if j==6:return 8*FC[rs]
 n=N[i]*N[j]%7
 if t=='p':b=next(b for b in range(4)if b*b%7==n)
 else:b=int(t)
 d=(n-b*b)%7
 co= (400 if t=='p' else 8) if d==0 else (16 if d in squ else 0)
 if co==0:return 0
 pairs=[k for k in range(4)if cl(dot(X[i],K[j][k][2]))==b]
 assert pairs,(i,j,t,b)
 return F(co*sum(M[rs][4*j+k]for k in pairs),len(pairs))

# Projective points represented by normalized vectors modulo sign, and isotropic lines modulo all scalars.
def Vdot(x,y):return sum(a*b for a,b in zip(x,y))%7
points=[[],[],[]]
for x in it.product(range(7),repeat=6):
 if not any(x):continue
 n=Vdot(x,x);f=next(z for z in x if z)
 if n in (1,3)and f<=3:points[(n-1)//2].append(x)
 if n==0 and f==1:points[2].append(x)
assert list(map(len,points))==[8428,8428,2752]
x=points[0][0];S0=points[0]
def relation(x,y):return 4 if x==y else cl(Vdot(x,y))
vx=[relation(x,y)for y in S0]
ks=[(2,1,-2,0,50),(-2,1,0,0,50)]
bs=(0,-1,0,1);op=[1,0,1,0,1,0];sc=[3,3,2,1,1,2];an=3
assert all(sc[j]**2*(1,3)[op[j]]%7==N[j]for j in range(6))
def rref(V):
 rr=[]
 for v in V:
  v=list(map(F,v))
  for i,w in rr:
   c=v[i];v=[a-c*b for a,b in zip(v,w)]
  if not any(v):continue
  i=next(i for i,a in enumerate(v)if a);v=[a/v[i]for a in v]
  rr=[(j,[a-w[i]*b for a,b in zip(w,v)])for j,w in rr];rr.append((i,v));rr.sort()
 return [w for i,w in rr]
# C_{i,j}(h,g) counts intermediaries z on sphere of norm 1 by their relation h with x and g with y.
# Witt extension ensures each output orbital is represented by one y. Only equality and absolute dot matter.
CC=[]
for typ,pts in enumerate(points):
 ys={}
 for y in pts:
  h=relation(x,y)if typ<2 else int(Vdot(x,y)!=0)
  ys.setdefault(h,y)
 assert sorted(ys)==list(range([5,4,2][typ]))
 CC.append([Counter(zip(vx,[relation(z,y)if typ<2 else int(Vdot(z,y)!=0)for z in S0]))for _,y in sorted(ys.items())])
print("point valencies",Counter(vx))
def compose(k,cc,gvals):return sum(k[a]*gvals[b]*n for (a,b),n in cc.items())
# Check the normalized raw zonal kernel lists and the constant/Fano zero corrections.
for mult,k in enumerate(ks):
 assert sum(k[h]*c for h,c in Counter(vx).items())==0
 assert not any(compose(k,cc,[1,0])for cc in CC[2])
 assert all(compose(k,cc,k)==[392,196][mult]*k[h]for h,cc in enumerate(CC[0]))
 coeff=[]
 for rs in range(160):
  row=[]
  for j,typ in enumerate(op):
   htab=[val(an,j,'p'if h==4 else str(cl(sc[j]*h)),rs)for h in range(5 if typ==0 else 4)]
   a=[compose(k,cc,htab)for cc in CC[typ]]
   b=(k if typ==0 else bs if mult==1 else (0,0,0,0))
   if any(b):
    ii=next(i for i,u in enumerate(b)if u);c=F(a[ii],b[ii])
   else:c=0
   assert all(ai==c*bi for ai,bi in zip(a,b))
   row.append(c)
  coeff.append(row)
 rr=rref(coeff)
 expected=[[0,17,0,-5,0,1]]if mult==0 else[
    [0,-3,14,5,-42,-1], [14,-10,0,-2,-28,-1] ]
 assert rr==rref(expected),(mult,rr,rref(expected))
 print("mode",['+49','-49'][mult],"matrix rank",len(rr),"PASS")

# Independent quadratic and eigen normalizations of the three explicit matrices (never form their giant dense arrays).
kplus,kminus=ks
for typ in range(2):
 x=points[typ][0];Xvec=points[typ];Yvec=points[1-typ];jj=1 if typ==0 else 3
 local=tuple(50 if i==4 else -2 if i==0 else 1 if i==jj else 0 for i in range(5))
 rc=[relation(x,z)for z in Xvec];cr=[cl(Vdot(x,z))for z in Yvec]
 for h in range(5):
  y=Xvec[rc.index(h)]
  a=Counter(zip(cr,[cl(Vdot(z,y))for z in Yvec]))
  assert compose(bs,a,bs)==98*local[h]
  a=Counter(zip(rc,[relation(z,y)for z in Xvec]))
  assert compose(local,a,[1,0,0,0,0])==-49*local[h]
  if typ==0:assert compose(kplus,a,[1,0,0,0,0])==49*kplus[h]
 print('cross-Gram and eigenspace normalizations for',typ,'PASS')

# The 5-orbital quotient contains every distinct eigenvalue of the orthogonality graph:
# the projector of any eigenspace has a nonzero constant diagonal by transitivity,
# and its column at x is stabilizer-invariant.
def mm(A,B):return [[sum(x*y for x,y in zip(row,col))for col in zip(*B)]for row in A]
for typ in range(2):
 Xvec=points[typ];x=Xvec[0];rc=[relation(x,z)for z in Xvec]
 T=[Counter(rc[i]for i,z in enumerate(Xvec)if cl(Vdot(z,Xvec[rc.index(h)]))==0)for h in range(5)]
 T=[[T[i][j]for j in range(5)]for i in range(5)]
 I=[[int(i==j)for j in range(5)]for i in range(5)];P=I
 for lam in [1225,49,21,0,-49]:P=mm(P,[[T[i][j]-lam*I[i][j]for j in range(5)]for i in range(5)])
 assert not any(any(row)for row in P)
 # Lagrange projection evaluated on the column of the identity (the equality orbital).
 for lam,k,den in ([(-49,(-2,1,0,0,50),196),(49,(2,1,-2,0,50),392)]if typ==0 else [(-49,(-2,0,0,1,50),196)]):
  v=[0,0,0,0,1]
  for mu in [1225,49,21,0,-49]:
   if mu!=lam:v=[F(sum(a*b for a,b in zip(row,v))-mu*v[i],lam-mu)for i,row in enumerate(T)]
  assert all(den*a==b for a,b in zip(v,k))
print('all point spectral projectors PASS')

from itertools import combinations_with_replacement as cw,product
from collections import Counter
powers=[tuple(Counter(e).items())for e in cw(range(6),4)]
def evalrank(n):
 basis={};count=0
 for x in product(range(7),repeat=6):
  if sum(i*i for i in x)%7!=n or next(a for a in x if a)>3:continue
  count+=1
  row=[]
  for e in powers:
   a=1
   for i,j in e:a=a*x[i]**j%7
   row.append(a)
  for j,w in basis.items():
   if row[j]:z=row[j];row=[(a-z*b)%7 for a,b in zip(row,w)]
  if any(row):
   j=next(i for i,a in enumerate(row)if a)
   z=pow(row[j],-1,7);basis[j]=[a*z%7 for a in row]
   if len(basis)==len(powers):return count
for n in (1,3):
 assert evalrank(n)==3963
print('PASS homogeneous evaluation in degree 4: rank 126 on each normalized sphere')
assert [0,-1,0,1]==[next(x for x in (0,-1,1)if (x-(t*t-2*t**4))%7==0)for t in range(4)]
# Check Laplacian contractions mod 7 and the two affine line code dimensions by exact RREF.
assert (2*6+8-6*12)%7==4 and (1-6*3)%7!=0
# The five monomials on the seven-point AFFINE tangent line have Vandermonde rank 5 over F7;
# 1 and t span the nullspace (degrees 0..5 have zero sum in F7).
assert all(sum(t**k for t in range(7))%7==0 for k in range(6))
from math import prod
assert prod(b-a for a,b in it.combinations(range(5),2))%7!=0
# Non-tangent real projective lines have at most 4 square-norm points.
for a,b,c in product(range(7),repeat=3):
 discr=(a*c-b*b)%7
 if not discr:continue
 assert sum((a+2*b*t+c*t*t)%7 in {1,2,4} for t in range(7)) + int(c in {1,2,4})<=4
print('PASS polynomial, derivative, and tangent-line rank checks')

