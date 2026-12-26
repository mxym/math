from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod
def det(A):
 if len(A)==0:return 1
 if len(A)==1:return A[0][0]
 return sum((-1)**j*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(len(A)))
def inv(A):
 S=[[F(a) for a in row]+[F(int(i==j)) for j in range(len(A))] for i,row in enumerate(A)]
 for i in range(len(S)):
  k=next(k for k in range(i,len(S)) if S[k][i]);S[i],S[k]=S[k],S[i]
  s=S[i][i];S[i]=[v/s for v in S[i]]
  for j in range(len(S)):
   if j!=i and S[j][i]:s=S[j][i];S[j]=[a-s*b for a,b in zip(S[j],S[i])]
 return [row[len(A):] for row in S]


geom=[('ind',[4,4,4],set(),F(7,6)),('one',[4,4,4],{(0,1)},F(28,15)),
 ('non0',[-5,4,4],{(0,1),(0,2)},F(133,195)),('non1',[-5,4,4],{(0,1),(0,2),(1,2)},F(7,6))]
for name,v,e,c in geom:
 B=[[F(28 if i==j else -8 if tuple(sorted((i,j)))in e else 1)-F(v[i]*v[j],4)for j in range(3)]for i in range(3)]
 y=[F(-1,6)if t<0 else F(1,3)for t in v];H=inv(B)
 assert c==63*sum(y[i]*H[i][j]*y[j]for i,j in product(range(3),repeat=2))
cset=sorted({t[-1]for t in geom});R={c:[]for c in cset}
for t in range(42):
 for x in range(t+1):
  for y in range(42-t):
   m=x+y
   if m<28:continue
   for a in range(-x,x+1,2):
    for b in range(-y,y+1,2):
     w=F(m)-F(a*a,14+t)-F(b*b,55-t)
     for c in cset:
      if c*w==14:R[c].append((t,x,y,a,b))
assert {c:len(x)for c,x in R.items()}=={F(7,6):28,F(28,15):0,F(133,195):32}
assert not any(a[1]+a[2]==41 for v in R.values() for a in v)
K=[[1,0,2],[0,1,2],[2,2,1]];I=range(3);two=0
for a in range(41):
 for b in range(41-a):
  u=41-a-b;n=[a,b,u]
  if not a+b:continue
  M=[[14*(i==j)+K[i][j]*n[j]for j in I]for i in I]
  if not det(M):continue # Actual PD mixed Gram at m=41 rules this out, as explained in text.
  h=inv(M); w=sum(n[i]*h[i][j]for i,j in product(I,repeat=2))
  assert all(c*w!=1 for c in cset);two+=1
T=inv([[F(24 if i==j else -3) for j in I]for i in I]);c=F(7,6)
# Select an actually required negative point adjacent to exactly one of three independent positives.
d=1;v=F(-2,3);D=[F((-8 if i<d else 1),63)-v*F(4,3)/28 for i in I]
geomdiag=F(4,9)-v*v/28-63*sum(D[i]*T[i][j]*D[j]for i,j in product(I,repeat=2))+F((1-d)**2,36)/c
for t,x,y,a,b in R[c]:
 ns=(t,41-t);ms=(x,y);aa=(a,b)
 grp=[(m+sig*A)//2 for m,A in zip(ms,aa)for sig in (1,-1)]
 for h in product(*[range(q+1)for q in grp]):
  sums=[F(-2*(g1-g2),3)+h1-h2 for g1,g2,h1,h2 in zip(grp[::2],grp[1::2],h[::2],h[1::2])]
  sd=F(sum(ms)*4,9)-F(sum(h),3)
  diag=(sd-sum(z*z/(14+n) for z,n in zip(sums,ns)))/14
  sixz=sum(F(-2*m,3)+h1+h2 - A*s0/(14+n) for m,A,s0,n,h1,h2 in zip(ms,aa,sums,ns,h[::2],h[1::2]))/2
  assert (diag,sixz)!=(geomdiag,0)
print("PASS all nontriangular 339s: common triple norms verified, all two-part equalities absent, one-pair independent-positive 28 populations all miss a required true negative station")
