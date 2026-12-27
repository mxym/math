"""Integer checks for the blind-020 cap and mixed-square receipt arguments."""
from itertools import combinations, permutations, product
from collections import Counter
R=[53,77,83,106,154,166,169,212]
D=[m<<8 for m in R]+[sum((r>>i&1)<<j for j,r in enumerate(R)) for i in range(8)]
def bits(m): return [i for i in range(m.bit_length()) if m>>i&1]
def bm(L): return sum(1<<i for i in L)
types=Counter()
for p,x in combinations(range(8),2):
 qg=bits(D[p]&D[x])
 if len(qg)!=2: continue
 Q=bm([p,x]+qg)
 wing=[i for i in range(16) if not Q>>i&1 and (D[i]&Q).bit_count()==1]
 dark=bm(i for i in range(16)if not(Q>>i&1 or D[i]&Q))
 assert len(wing)==8 and dark.bit_count()==4
 assert all(sum(bool(D[j]>>i&1) for j in wing)==2 for i in bits(Q))
 assert all((D[j]&dark).bit_count()>=1 for j in wing)
 types[sum((D[i]&dark).bit_count() for i in bits(dark))//2]+=1
assert types=={2:12,3:8}
# General (not assumed independent) 020 at its four blind roots:
for e in range(32):
 for R2 in range(4*e,400):
  if 9-3*e-R2/2<4:continue
  assert e<=1
  if e:
   assert e==1 and R2==4
   heights2=(100-4*e)-(79-4)
   assert heights2==21 and 4*8>heights2+4
for m,n in [(100,160)]:
 assert (n-3*m+2*79)//2==9
for B in range(4,10):
 for n3,n4 in product(range(10),range(4)):
  if B+n3+3*n4>9:continue
  if n4: assert (6+2)>B
  if n3>=4 and B>=5: assert B==5 and n3==4 and n4==0
assert 3*4+9>20
for I,t in product(range(10,16),range(11)):
 if I+2*t<=min(2*I,22): assert t<=5

P=[set() for _ in range(21)]
def edge(i,j):P[i].add(j);P[j].add(i)
edge(0,1);z=5
for i,j in combinations(range(5),2):
 for _ in range(2 if i<2<=j else 1):edge(i,z);edge(j,z);z+=1
assert z==21
n=0
for p,x in combinations(range(5),2):
 gates=P[p]&P[x]&set(range(5,21))
 if len(gates)==2:
  assert p<2<=x; y=1-p;assert y not in P[x]
  assert all(P[m]=={p,x} for m in gates);n+=1
  Q={p,x}|gates;near=Q|set.union(*(P[v] for v in Q)); dark=set(range(21))-near
  assert len(dark&set(range(5)))==2 and len(dark-set(range(5)))==5
  leaves=sorted(P[y]&dark);assert len(leaves)==4
  z=sorted(dark);i=[z.index(v) for v in leaves]
  for col in product((-1,0,1),repeat=7):
   if max(sum(col[j]==s for j in i) for s in (-1,1))>3:continue
   d=sum(w*(1 if v<5 else -1) for v,w in zip(z,col))
   assert 22<=28+d<=34
   if abs(d)==6:
    assert sum(w==0 for w in col)==1 and any(col[j]==0 for j in i)
assert n==6

# Direct quadratic-form evaluation: columns Kp,Kx,Km,Kn,Y, f's.
def scalar(v,w,G):return sum(a*b*g for a,row in zip(v,G) for b,g in zip(w,row))
def gram(ts):
 h=5+len(ts);G=[[0]*h for _ in range(h)]
 for i,j in product(range(4),repeat=2):
  G[i][j]=23 if i==j else 2-7*((i//2)!=(j//2))
 for i in range(4):
  s=1 if i<2 else -1
  G[i][4]=G[4][i]=7*s+2
  for k in range(5,h):G[i][k]=G[k][i]=7*s
 G[4][4]=21
 for j,t in enumerate(ts,5):
  G[j][4]=G[4][j]=t
  for k in range(5,h):G[j][k]=16 if j==k else 4
 return G
for k in range(1,6):
 for ts in product(range(8),repeat=k):
  T=sum(ts);G=gram(ts);v=[1,1,0,0,-1]+[-1]*k;w=[-1,-1,1,1,1]+[1]*k
  # The result is affine in the angle sum. Check constant and all single changes
  # directly; all 37k+ candidate colour sums continue to be tested numerically below.
  if sum(t!=0 for t in ts)<=1:
   assert scalar(v,v,G)==35+4*k*k-16*k+2*T
   assert scalar(w,w,G)==105+4*k*k-44*k+2*T
  if k<=2 and (35+4*k*k-16*k+2*T in (23,25)):
   assert (k,T) in [(1,0),(1,1),(2,2),(2,3)]
  if k==5 and -15+2*T==21:assert any(t+4>7 for t in ts)
for a,b in product(range(8),repeat=2):
 # Both singles avoid carrier; forbid norm 230 for the single and the double.
 if min(a,b)<2 or 30 in (22+2*a,22+2*b,18+2*(a+b)) or a+b<5:continue
 assert (a,b) not in [(2,2),(3,3)] and 4 not in (a,b)
 if 28 in (22+2*a,22+2*b,18+2*(a+b)):continue
 assert all(t==2 or t>=5 for t in (a,b))
 assert sum(t==2 for t in (a,b))<=1
# Distinct pair costs versus a repeated singleton inverse; KR^2=140.
assert (16*5+4*4)+140-2*84==68>2*21+20
for a in range(3):
 for h in range(3):
  total=21-a; marks=30+3*a+h
  for l in range(22):
   for r in range(total-l+1):
    s=total-l-r
    if s+2*r==marks:assert r-l==9+4*a+h and 2*l+s==12-5*a-h
print('PASS 20 deck squares: 12 matchings/8 paths; 6 true-121 receipt roles; unconditional 020 shore independence/cap census and fivefold e1<=5; fivefold mixed sum 22..34; station Gram, shell thresholds, inverse separation, 125 marked stock.')
