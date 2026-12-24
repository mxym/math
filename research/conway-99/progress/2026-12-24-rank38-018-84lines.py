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

R=full({(0,16),(0,26),(3,37)})
# Positive-charge variable X(c) equals one half of the actual count of its whole sign pair.
for r in R:
 for (a,n,c),v in r.items():
  if v and (a,n) not in {(0,0),(0,14),(0,18),(0,20),(0,22),(0,24),(3,33),(3,35)}:raise AssertionError('missing shell')
  if (a,n) in [(3,33),(3,35)]:assert r[0,n-11,c]*2==v
K=[sorted({k for r in R for k in r if k[:2]==sp})for sp in [(0,18),(0,20),(0,22),(0,24)]]
assert list(map(len,K))==[4]*4
M=[[r.get(k,0)//4 for fam in K for k in fam]for r in R];cs=[r.get(Z,0)//4 for r in R]
assert all(r.get(k,0)%4==0 for r in R for fam in K for k in fam)
J=(4,6,7,9,64,69)
assert M[6][:4]==[1,-1,1,-1] and M[7][:4]==[-2,-2,2,2]
assert all(dot(M[j][:4],(1,-1,-1,1))==0 for j in J)
def comp(n):
 for a in range(n+1):
  for b in range(n-a+1):
   for c in range(n-a-b+1):yield(a,b,c,n-a-b-c)
clock=[0,0,0]
for s in range(2):
 for u in range((12-7*s)//2+1):
  v=12-7*s-2*u
  for S,U,V in product(comp(s),comp(u),comp(v)):
   clock[0]+=1
   def rhs(j):return -cs[j]-dot(M[j][4:],S+U+V)
   a=83;I=2*a-rhs(7);Jj=a+rhs(6)
   if I%4 or Jj%2:continue
   i,j=I//4,Jj//2
   if not(0<=i<=a and 0<=j<=a):continue
   k=max(0,i+j-a);A=(k,i-k,j-k,a-i-j+k)
   clock[1]+=1
   if all(dot(M[l][:4],A)==rhs(l)for l in J):clock[2]+=1
assert clock==[7502,3736,0],clock
# An integer witness only to these four-space projection rows, not to a candidate graph.
A=(42,0,0,42); S=(0,0,0,0);U=(7,0,0,7);V=(0,0,0,0)
assert all(cs[j]+dot(M[j],A+S+U+V)==0 for j in range(len(R)))
# Witt index 2: two hyperbolic planes plus an anisotropic two-plane over F7.
def form(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[3]+x[3]*y[2]+2*x[4]*y[4]+2*x[5]*y[5])%7
Q=[v for v in product(range(7),repeat=6)if next((z for z in v if z),0)==1 and form(v,v)==0]
K0=(1,0,0,0,0,0)
assert len(Q)==2752 and sum(form(K0,u)==0 for u in Q)==351 # 1+7*50.
for nu in range(1,7):
 x=next(v for v in product(range(7),repeat=6)if form(v,v)==nu and form(v,K0)==0)
 assert sum(form(x,u)==0 for u in Q)==400
 assert sum(form(x,u)==0 and form(K0,u)==0 for u in Q)==57 # 1+7*8.
assert 2752*50//8==17200 and Fraction(17200,400)==43
print('PASS: exact global row; 7502 allocations -> 3736 integer marginals -> 0; 84-line relaxation witness; all six nonzero norms in the polar incidences')
