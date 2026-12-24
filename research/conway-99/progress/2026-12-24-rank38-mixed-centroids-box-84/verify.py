"""Exact mixed grade-two census and the 84-plane box surcharge (standard Python)."""
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from collections import Counter
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,i,w):
 x[i]=x.get(i,0)+w
 if not x[i]:del x[i]
def rem(x,basis,insert=False):
 x={k:F(v) for k,v in x.items() if v}
 while x:
  k=min(x);w=x[k]
  if k not in basis:
   if insert:basis[k]={i:v/w for i,v in x.items()}
   return False
  for i,v in basis[k].items():add(x,i,-w*v)
 return True
def anti(x):return min(x,tuple(-v%7 for v in x))
G=((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D=((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2))
O=[((i,j),(-sg*j%7,sg*i%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for sg in (1,-1)]
pts=[]
for g in product(range(-4,5),repeat=4):
 delta=28-dot(g,[dot(row,g)for row in D])
 if delta<0:continue
 for a in (0,3):
  n=delta+11*a*a//9
  if n<11*a or (n-11*a)%2 or a==0 and 0<n<14 or (a,n)in[(0,16),(0,26),(3,37)]:continue
  c=tuple((g[i]+5*g[i+1])%7 for i in (0,2))
  pts.append((a,n,g,c))
K={t:sorted({anti(tuple(dot(row,c)%7 for row in o))for a,n,g,c in pts for o in O if a==0 and n==t})for t in(18,20,22,24)}
assert list(map(len,K.values()))==[4]*4
L=[[-5,5,4,4,7,0,0,7,4,1,4,-1],[5,4,5,4,0,7,7,0,-4,1,-1,4],
   [4,5,-4,-5,0,-7,7,0,1,4,4,1],[-4,-4,5,-5,-7,0,0,7,-1,4,1,4]]
mixed={};scalar={}
for o in O:
 for j in range(4):
  r={}
  for a,n,g,c in pts:
   d=tuple(dot(u,c)%7 for u in o);v=anti(d)
   if v==(0,0):continue
   k=100*a+n,v;add(r,k,(1 if d==v else -1)*(2 if a else 1)*g[j])
  rem(r,mixed,True)
 for i,j in combinations_with_replacement(range(4),2):
  r={};harm=lambda g:2*g[i]*g[j]-G[i][j]*g[0]*g[0]
  for a,n,g,c in pts:
   v=anti(tuple(dot(u,c)%7 for u in o));t=n-11 if a==3 else n
   # Every nonzero projective field sign and its opposite are counted; for
   # positive charge, averaging O and -O before projectivizing cancels this 2.
   if v==(0,0):
    if (a,n)not in[(0,0),(0,14)]:assert harm(g)==0
    if(a,n)==(0,0):add(r,'C',harm(g))
    if(a,n)==(0,14):add(r,'F',2*harm(g))
   elif a==0: add(r,str(t)+'-'+str(K[t].index(v)),harm(g))
  add(r,'C',96*(harm(G[0])+harm(G[2])));rem(r,scalar,True)
assert len(mixed)==4 and len(scalar)==6
Bkeys=[(t,v)for t in(20,22,24)for v in K[t]]
for i in range(4):
 r={(18,K[18][i]):14}
 for j,(t,v) in enumerate(Bkeys):
  add(r,(t,v),L[i][j])
  if t in (22,24):add(r,(311+t,v),2*L[i][j])
 assert rem(r,mixed)
def scall(A,S,U,V,f=0,c=0):
 r={('18','20','22','24')[i]+'-'+str(j):y for i,L in enumerate([A,S,U,V])for j,y in enumerate(L)if y}
 add(r,'F',f);add(r,'C',c);return r
assert rem(scall([-3,3,-3,3],[0]*4,[-10,10,-10,10],[0,0,-8,8]),scalar)
Vrows=[[-3,-13,-13,-6,1,1,-6,-6],[-6,-13,-13,-3,-6,-6,1,1],[-13,-3,-6,-13,-6,1,-6,1],[-13,-6,-3,-13,1,-6,1,-6]]
for i,r in enumerate(Vrows):assert rem(scall([-20]*4,[-z for z in r[:4]],[-z for z in r[4:]],[5*(i==j)for j in range(4)],70,1645),scalar)
assert rem(scall([3,0,0,-3],[0]*4,[0,-10,10,0],[4,-4,4,-4]),scalar)
# A2+A3 (zero-indexed) formulation with sum(A) removed
assert rem(scall([-3,-3,3,3],[0]*4,[10,10,-10,-10],[-8,8,0,0]),scalar)
print('PASS: 64 unshifted mixed rows, rank 4; 160 scalar rows, rank 6; four vector identities and every-H parity.')
def comp(n):
 for a in range(n+1):
  for b in range(n-a+1):
   for c in range(n-a-b+1):yield(a,b,c,n-a-b-c)
NS=[i for i,v in Bkeys];VS=[v for i,v in Bkeys];Gram=[[sum(r[i]*r[j]for r in L)for j in range(12)]for i in range(12)]
W=[[max(Gram[i][j]*p for p in range(-28,29) if (p-3*dot(VS[i],VS[j]))%7==0 and min(NS[i]+NS[j]-2*p,NS[i]+NS[j]+2*p)>=18 and NS[i]+NS[j]-2*p!=26 and NS[i]+NS[j]+2*p!=26)for j in range(12)]for i in range(12)]
orth=[1,3,2,0];pairs=[(2,3),(3,1),(0,2),(1,0)]
assert all(dot(K[20][i],K[24][o])%7==0 for i,o in enumerate(orth))
assert all((3*dot(K[18][p],K[18][q]))%7 in (1,6) for p,q in pairs)
for i,(p,q) in enumerate(pairs):
 for t,j in [(20,i),(24,orth[i])]:
  poss=set()
  for e in range(4):
   for d in range(e):
    for u,ss in product((-1,1),repeat=2):
     c=anti(tuple((u*v+ss*w)%7 for v,w in zip(K[18][e],K[18][d])))
     if c==K[t][j]:poss.add(tuple(sorted((d,e))))
  assert poss=={tuple(sorted((p,q)))},(t,j,poss)
a=84;hist=Counter();best={};tot=0
for s in range(5):
 for u in range((28-7*s)//2+1):
  for S,U in product(comp(s),comp(u)):
   L0=[dot(row,(*S,*U))+20*a-1645 for row in Vrows]
   if any(v<0 or v%5 for v in L0):continue
   V=tuple(y//5 for y in L0)
   I,J,K1,L1=U;M,N,P,Q=V
   d=10*(J-K1)-4*(M-N+P-Q);b=5*(I-J+K1-L1)+4*(P-Q);c=-5*(I+J-K1-L1)+4*(M-N)
   if any(v%3 for v in (d,b,c)):continue
   d//=3;b=a//2+b//3;c=a//2+c//3
   if max(0,-d)>min(b,c):continue
   o=dot(S,[V[j]for j in orth]);hist[o]+=1
   n=(*S,*U,*V);up=sum(n[i]*(NS[i]*Gram[i][i]-W[i][i])for i in range(12))+sum(n[i]*n[j]*W[i][j]for i in range(12)for j in range(12))
   for h in range(max(0,-d),min(b,c)+1):
    A=(h+d,b-h,c-h,h);X=A[0]+A[3];Y=a-X
    e6=sum(min(7,A[p],A[q])*V[j]for (p,q),j in zip(pairs,orth))
    low=X*Y-7*e6
    if up<0 or low>0 and up*up<2*(196*low)**2:continue
    tot+=1;best[o]=min(best.get(o,1000),max(X,Y))
assert hist=={0:61,2:8,4:4} and best=={0:42,2:80,4:78} and tot==923,(hist,best,tot)
w=F(182255500,2160231);p0=F(2239139,2160231);p1=F(162274,2160231)
assert w*(3-F(99,70))*72**2/56 > 1075*p0*4
assert w*F(437,396)*36/14>239
print('PASS: 84-line 73 inventory arrays; 923 surviving angle assignments. O=2 / O=4 -> max block >=80 / 78. Actual 84-plane contribution never positive.')
