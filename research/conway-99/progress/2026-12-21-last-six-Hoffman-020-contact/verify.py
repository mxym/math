"""Exact Fourier cut for a fixed Hoffman-coclique residual; stdlib Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

N = 70
DIVS = [1,3,7,21]
ONE = [1]+[0]*N
MON = [(1, j, k) for j in (7,6,5,4) for k in (11,10,9,8)]
MON += [(1,3,3,j,k) for j,k in ((7,7),(6,7),(6,6),(5,7),(5,6),
                                   (5,5),(4,7),(4,6),(4,5))]
MON += [(1,3,3,3,3,10),(0,5,11),(0,5,9)]

def theta(k,s):
    out = [0]*(N+1)
    limit = 2*isqrt(N)+2
    for x,y in product(range(-limit,limit+1),repeat=2):
        n=s*(x*x+x*y+k*y*y)
        if n<=N: out[n]+=1
    return out

def eis(w,d):
    out=ONE.copy()
    for h in range(1,1+N//d):
        val={4:240,6:-504}[w]*h**(w-1)
        for n in range(h*d,N+1,h*d): out[n]+=val
    return out

def conv(x,y):
    return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(N+1)]

series=[theta(1,1),theta(1,7),theta(2,1),theta(2,3)]
series += [eis(w,d) for w in (4,6) for d in DIVS]
sw = [1,0,3,2,7,6,5,4,11,10,9,8]
det = [3,147,7,63]+[d**(2*w) for w in (4,6) for d in DIVS]
weights=[1]*4+[4]*4+[6]*4
FF=[];DD=[]
for mon in MON:
    assert sum(weights[i] for i in mon)==11
    assert sum(i<2 for i in mon)%2 and sum(2<=i<4 for i in mon)%2==0
    f=g=ONE; delta=1
    for i in mon:
        f=conv(f,series[i]);g=conv(g,series[sw[i]])
        delta*=det[i]
    ratio=Q(7,isqrt(delta//3))
    assert ratio**2*delta==147
    if sum(i>=8 for i in mon)%2: ratio=-ratio
    FF.append(f);DD.append([ratio*v for v in g])
F=list(zip(*FF)); D=list(zip(*DD))

def subtract(u,v):
    return tuple(a-b for a,b in zip(u,v))

def lin(terms):
    return tuple(sum(c*r[j] for c,r in terms) for j in range(len(terms[0][1])))

def basis(rows):
    piv={}
    for row in rows:
        z=list(map(Q,row))
        for j,b in sorted(piv.items()):
            if z[j]:
                c=z[j]; z=[a-c*v for a,v in zip(z,b)]
        if any(z):
            j=next(j for j,v in enumerate(z) if v)
            piv[j]=[u/z[j] for u in z]
    return piv

assert len(basis(F[:28]))==28
# Normalize neither side: the common constant count is D_0 = F_0.
rows=[subtract(F[0],D[0])]
rows+=[D[j] for j in range(1,N+1) if j<=8 or j%3==2 or j in (9,12,13)]
rows+=[subtract(F[j],D[21*j]) for j in range(1,1+N//21)]

assert len(basis(rows))==24
assert len(basis(rows+[D[j]for j in (0,10,15,16)]))==28
for v in [
 [(-93574,D[0]), (2012,D[10]),(23,D[24]),(25,D[28]),(3,D[36])],
 [(-392,D[0]),(15,D[10]),(6,D[15]),(-2,D[16]),(1,D[24])],
 [(-486,D[0]),(17,D[10]),(-6,D[15]),(1,D[16]),(1,D[28])],
 [(8,D[0]),(-3,D[10]),(-1,D[15]),(-1,D[16]),(1,F[1])]]:
 assert len(basis(rows+[lin(v)]))==24
print('Verified four theta relations on 28 Fourier coordinates; residual dimension four.')
# The half-population n is witnessed by unit 020s with pair Gram divided by 21.
# For q>=34 all admissible counted populations are even, 34..46. The root rank orthogonal to them is at most 22-(n-1). In Weyl chambers any A_j contributing nonzero restricts their orbit size j+1<=n.
types=[(r,r*(r+1),r+1)for r in range(1,23)]+[(r,2*r*(r-1),0)for r in range(4,23)]+[(6,72,0),(7,126,0),(8,240,0)]
from functools import lru_cache
for d in range(34,47,2):
 n=d//2
 @lru_cache(None)
 def cap(rank,unused):
  incl=[0]
  for r,v,order in types:
   loss=0 if 0<order<=n else r
   if r<=rank and loss<=unused:incl.append(v+cap(rank-r,unused-loss))
  return max(incl)
 maxroots=cap(22,23-n)
 # F1 >= (259*d-6680)/6 from D24,D28>=0, F1 substitution.
 assert 6*maxroots<259*d-6680,(d,maxroots)
 print(d,'=> root count at most',maxroots,'versus at least',Q(259*d-6680,6))
# d=32 root count and determinant filters.
typesdet=[(r,r*(r+1),r+1,'A'+str(r))for r in range(1,7)]
typesdet += [(r,2*r*(r-1),4,'D'+str(r))for r in range(4,7)]+[(6,72,3,'E6')]
def ade(rem,start=0):
 yield (0,0,1,())
 for i in range(start,len(typesdet)):
  r,v,det,n=typesdet[i]
  if r>rem:continue
  for r1,v1,d1,n1 in ade(rem-r,i):yield (r+r1,v+v1,det*d1,(n,)+n1)
surv=set()
for v in range(9):
 u=16-v
 for c in ((0,)if not v else (2,5)):
  G=Q(5,21)if not v else Q((21-u)*(21-v)-c*c*u*v,441)
  assert G!=0
  if G<0:continue
  for rk,roots,det,tname in ade(6):
   if rk==6:
    ratio=147*G*det
    if ratio.denominator!=1 or isqrt(ratio.numerator)**2!=ratio.numerator:continue
   F1=u*(u-1)+v*(v-1)+roots
   if 6*F1<259*32-6680:continue
   for a in range(0,max(0,F1-88)+1,2):
    b=F1-88-a
    h=392-15*32-6*a+2*b
    k=486-17*32+6*a-b
    if b%2 or min(b,h,k)<0:continue
    surv.add((u,v,c,tname,F1,a,b,h,k))
assert surv=={(16,0,0,('D5',),280,36,156,8,2)},surv
assert (96-30)**2 < 2*48**2
print('d=32 unique preliminary root/shell row:',surv)
print('D24=8 impossible in the residual circle by the norm-30 three-zero gap.')
print('D10<=30. Graphwide blind-020 upper (ternary nullities 0,1,2):',*[30*43*(3**k+1)//2 for k in (0,1,2)])
