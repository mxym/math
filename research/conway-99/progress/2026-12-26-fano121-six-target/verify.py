# All integer principal minors of the relaxed four-vector Gram; Python 3, no dependencies.
from itertools import combinations, permutations
from math import comb
def det(M):
 n=len(M);v=0
 for p in permutations(range(n)):
  t=(-1)**sum(p[i]>p[j] for i in range(n)for j in range(i+1,n))
  for i in range(n):t*=M[i][p[i]]
  v+=t
 return v
def squarecost(v,k):
 q,r=divmod(v,k);return (k-r)*comb(q,2)+r*comb(q+1,2)
def go(n):
 out=[]
 for A in range(2*n,3*n+1):
  for m in range(comb(n,2)+1):
   if max(squarecost(A,6),squarecost(8*n-A,17))>comb(n,2)+m:continue
   Z=2*(n*(36-n)-18*m)
   G=[[63*(14*n+4*comb(n,2)+4*m),0,-504*n,-63*A],[0,Z,126*A-406*n,9*A-24*n],[-504*n,126*A-406*n,1372,420],[-63*A,9*A-24*n,420,198]]
   if all(det([[G[i][j]for j in v]for i in v])>=0 for k in range(1,5)for v in combinations(range(4),k)):out.append((A,m))
 return out
assert go(8)==[]
assert go(7)==[(21,6),(21,7)]
print('PASS no eight Fanos at a single angle-six target; seven requires (21,6) or (21,7).')

from itertools import product
from fractions import Fraction
from math import gcd
T=list(combinations(range(6),3)); T=[sum(1<<k for k in t)for t in T]
PP=list(combinations(range(7),2))
def perms():
 out=[]
 for p in permutations(range(6)):
  out.append(tuple(T.index(sum(1<<p[k]for k in range(6)if t>>k&1))for t in T))
 return out
def mothers():
 gs=perms(); seenT=set()
 for ii in combinations(range(20),7):
  if ii in seenT:continue
  mm=[tuple(sorted(g[x]for x in ii))for g in gs];seenT.update(mm)
  mat=[T[i]for i in ii];dt=[(mat[a]&mat[b]).bit_count()for a,b in PP];imp=dt.count(2)
  little=[tuple(ii.index(g[x])for x in ii)for g,m in zip(gs,mm)if m==ii]
  ar=[tuple(PP.index(tuple(sorted((p[a],p[b]))))for a,b in PP)for p in little]
  seen=set()
  for m in [6,7]:
   if m<imp or 21+m-sum(dt)>1:continue
   ca=[i for i,x in enumerate(dt)if x<2];tiny=[i for i,x in enumerate(dt)if x==0]
   for ex in combinations(ca,m-imp):
    for sg in product((-1,1),repeat=len(tiny)):
     h=[max(1,x)for x in dt]
     for i in ex:h[i]=2
     for i,a in zip(tiny,sg):h[i]*=a
     h=tuple(h)
     if h in seen:continue
     for p in ar:seen.add(tuple(h[j]for j in p))
     yield ii,h
def psd(H):
 # Positive-pivot Schur complements, rescaled by a common positive integer.
 H=[r[:]for r in H]
 while H:
  p=H[0][0]
  if p<0 or (not p and any(H[0])):return False
  n=len(H);G=[row[1:] for row in H[1:]]
  if p:
   G=[[p*G[i-1][j-1]-H[i][0]*H[0][j]for j in range(1,n)]for i in range(1,n)]
   z=0
   for row in G:
    for v in row:z=gcd(z,v)
   if z>1:G=[[x//z for x in row]for row in G]
  H=G
 return True
def gmat(t,sp,edge):
 # Gram of the seven signed Fanos, seven projected support indicators,
 # Y+1/9 and the six projected station indicators. All entries times 63.
 z=[[0]*21 for _ in range(21)]
 def v(i,j,a):z[i][j]=z[j][i]=a
 for i,T0 in enumerate(t):
  v(i,i,882);v(7+i,7+i,70);v(i,14,-504);v(7+i,14,-28)
  for a in range(6):v(i,15+a,-63*((T0>>a)&1));v(7+i,15+a,9*((T0>>a)&1)-4)
 for (i,j),h in zip(PP,sp):
  v(i,j,126*h);v(i+7,j+7,-2 if abs(h)==1 else -20)
 v(14,14,1372)
 for i in range(6):
  v(14,15+i,70);v(15+i,15+i,28)
  for j in range(i):v(15+i,15+j,-8 if (j,i)==edge else 1)
 return z
def full():
 k=0;rs=[]
 for ii,sp in mothers():
  k+=1;t=[T[i]for i in ii]
  for edge in [None]+[q for q in combinations(range(6),2)if not any((p>>q[0]&1)and(p>>q[1]&1)for p in t)]:
   if psd(gmat(t,sp,edge)):rs.append((ii,sp,edge))
 assert k==24 and len(rs)==4 and all(e is None for i,s,e in rs)
 return rs

def site_table(ii,sig):
 ts=[T[i]for i in ii];G=[[0]*7 for _ in range(7)]
 for (i,j),h in zip(PP,sig):G[i][j]=G[j][i]=h
 xset=[]
 for a0 in [2,3]:
  for parent in combinations(range(6),a0):
   a=sum(1<<p for p in parent);d=[(a&t).bit_count()for t in ts]
   for b0 in range(128):
    b=tuple(b0>>i&1 for i in range(7))
    if any(bi==0 and di>=2 for bi,di in zip(b,d)):continue
    w=tuple(int(bi==0 and di==0)for bi,di in zip(b,d))
    if any((abs(G[i][j])==2 and (w[i]*w[j]or w[i]*b[j]or w[j]*b[i]))or (G[i][j]<0 and b[i]*b[j])for i,j in PP):continue
    xset.append((a,b,w))
 U=[];ub=[];E=[];ev=[]
 def le(fn,k):U.append([int(fn(*z))for z in xset]);ub.append(k)
 def eq(fn,k):E.append([int(fn(*z))for z in xset]);ev.append(k)
 eq(lambda a,b,w:a.bit_count()==3,2);eq(lambda a,b,w:a.bit_count()==2,15)
 for p in range(6):eq(lambda a,b,w:a>>p&1,6)
 for p,q in combinations(range(6),2):le(lambda a,b,w:(a>>p&1)*(a>>q&1),2)
 for i in range(7):
  eq(lambda a,b,w:b[i],5);eq(lambda a,b,w:w[i],3)
  eq(lambda a,b,w:(a.bit_count()==3)*b[i],1)
  le(lambda a,b,w:b[i]*int((a&ts[i])==0),1)
  for j in range(i):
   h=G[i][j];le(lambda a,b,w:b[i]*b[j],max(h,0))
   le(lambda a,b,w:w[i]*w[j],2 if abs(h)==1 else 0)
   le(lambda a,b,w:w[i]*b[j],1 if abs(h)==1 else 0);le(lambda a,b,w:w[j]*b[i],1 if abs(h)==1 else 0)
 return U,ub,E,ev

CERT=[[[34,1],[115,-1]],[[34,1],[115,-1]],[[34,1],[115,-1]],[[64,1],[115,-1]]]
def main():
 for (ii,sp,edge),cert in zip(full(),CERT,strict=True):
  U,ub,E,ev=site_table(ii,sp);rows=U+E;rhs=ub+ev
  q=[0]*len(rows)
  for j,v in cert:
   assert not q[j] and (j>=len(U) or v>=0)
   q[j]=v
  c=[sum(v*rows[j][t]for j,v in cert)for t in range(len(rows[0]))]
  upper=sum(v*rhs[j]for j,v in cert)
  print("mother",ii,"columns",len(c),"site lower",17*min(c),"combination upper",upper)
  assert upper<17*min(c)
 print("PASS: 24 signed mothers, four feasible 21-vector Gram matrices, no seven-site ledger. At most six Fano lines per nonnative 123.")
if __name__=="__main__":main()
