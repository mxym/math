
from itertools import product,combinations
from collections import Counter
V=[(a,b,c,d)for a,b,c,d in product(range(7),repeat=4)if (a*d-b*c)%7==0 and next((i for i in(a,b,c,d)if i),7)<=3]
def pol(x,y):return (x[0]*y[3]+x[3]*y[0]-x[1]*y[2]-x[2]*y[1])%7
def norm(x):
 a=next(i for i in x if i);k=pow(a,-1,7);return tuple(i*k%7 for i in x)
def uv(v):
 a,b,c,d=v
 return norm((a,c)if a or c else(b,d)),norm((a,b)if a or b else(c,d))
rc=[uv(v)for v in V];rows=sorted({r for r,c in rc});rs=[rows.index(u)for u,v in rc];cs=[rows.index(v)for u,v in rc]
assert len(V)==192 and len(rows)==8
W=[[pol(x,y)for y in V]for x in V]
# W is polarized determinant; arbitrary scaling of this form is isometric
# by left multiplication with suitable determinant. Thus choose the normalization below.
al=(0,2,5)
nb=[sum(1<<j for j,x in enumerate(R)if x in al and i!=j)for i,R in enumerate(W)]
def bits(P):
 while P:
  z=P&-P;P^=z;yield z.bit_length()-1
rowm=[sum(1<<k for k,i in enumerate(rs)if i==j)for j in range(8)]
colm=[sum(1<<k for k,i in enumerate(cs)if i==j)for j in range(8)]
# Exact PSD by fraction-free Schur steps; divisions by a positive common gcd preserve PSD.
def psd(A):
 for k in range(len(A)):
  g=A[k][k]
  if g<0:return False
  if not g:
   if any(A[k][j]for j in range(k+1,len(A))):return False
   continue
  for i in range(k+1,len(A)):
   for j in range(i,len(A)):
    A[j][i]=A[i][j]=g*A[i][j]-A[k][i]*A[k][j]
  if k>2:
   from math import gcd
   from functools import reduce
   d=reduce(gcd,[abs(A[i][j])for i in range(k+1,len(A))for j in range(i,len(A))],0)
   if d>1:
    for i in range(k+1,len(A)):
     for j in range(i,len(A)):A[j][i]=A[i][j]=A[i][j]//d
 return True

from functools import cache
from itertools import permutations
def normkey(M):
 n=len(M);sigma=[0]*n
 for i in range(n):
  if sigma[i]:continue
  sigma[i]=1;ls=[i]
  for j in ls:
   for k in range(n):
    if M[j][k] and not sigma[k]:sigma[k]=sigma[j]*M[j][k];ls.append(k)
 return tuple(sigma[i]*sigma[j]*M[i][j]for i in range(n) for j in range(i))
def gram(K):
 return tuple(1 if W[K[i]][K[j]]==2 else -1 if W[K[i]][K[j]]==5 else 0 for i in range(len(K))for j in range(i))
def mat(n,word):
 A=[[0]*n for _ in range(n)];k=0
 for i in range(n):
  for j in range(i):A[i][j]=A[j][i]=word[k];k+=1
 return A
@cache
def good(n,key):
 A=mat(n,key)

 B=[[22 if i==j else 8 if A[i][j]else -6 for j in range(n)]for i in range(n)]
 H=[[28 if i==j else 2*A[i][j]for j in range(n)]for i in range(n)]
 return psd(B)and psd(H)
poss=[set() for _ in range(20)];sizes=Counter()
def collect(K,P):
 n=len(K);A=gram(K);key=normkey(mat(n,A))
 if not good(n,key):return
 poss[n].add(key);sizes[n]+=1
 while P:
  z=P&-P;P^=z;i=z.bit_length()-1;KK=K+[i];C=P&nb[i]
  if sum(rs[i]==rs[j] for j in KK)>=3:C&=~rowm[rs[i]]
  if sum(cs[i]==cs[j] for j in KK)>=3:C&=~colm[cs[i]]
  collect(KK,C)
collect([0],nb[0]);print('all',sizes, list(map(len,poss)),flush=True)
def orbrep(n,S):
 # Canonical under all permutations and independent interchange of each pair, using an invariant partition.
 reps=set()
 for w in S:
  A=mat(n,w);groups={}
  sig=[sum(x!=0 for x in row)for row in A]
  for rnd in range(n):
   z=[(sig[i],tuple(sorted((abs(A[i][j]),sig[j])for j in range(n)if i!=j)))for i in range(n)]
   t=[sorted(set(z)).index(x)for x in z]
   if t==sig:break
   sig=t
  for i,s in enumerate(sig):groups.setdefault(s,[]).append(i)
  # In highly symmetric instances pad one incident vertex by colors to avoid n! repeated sign canonicalization.
  best=None
  g0=min(groups);starts=groups[g0]
  for x in starts:
   sigx=[(sig[i],int(i!=x),abs(A[i][x]))for i in range(n)]
   for rnd in range(n):
    z=[(sigx[i],tuple(sorted((abs(A[i][j]),sigx[j])for j in range(n)if i!=j)))for i in range(n)]
    t=[sorted(set(z)).index(u)for u in z]
    if t==sigx:break
    sigx=t
   pieces=[[i for i in range(n)if s==sigx[i]]for s in sorted(set(sigx))]
   for pp in product(*(permutations(k)for k in pieces)):
    g=sum(pp,());key=normkey([[A[u][v]for v in g]for u in g])
    if best is None or key<best:best=key
  reps.add(best)
 return sorted(reps)
reps=[orbrep(n,a)for n,a in enumerate(poss)];print('Orbit counts',list(map(len,reps)),flush=True)

def GramOK(G,ws):
 return psd([[w*(28-3*w) if i==j else w*v*G[i][j] for j,v in enumerate(ws)]for i,w in enumerate(ws)])
bestby={j:j*(j-1)//2 for j in range(8)};hist=Counter()
from fractions import Fraction as FF
trade={t:FF(0)for t in range(9,17)}
for n in range(1,len(poss)):
 if not reps[n]:continue
 for word in reps[n]:
  M=mat(n,word)
  clique0={i:[]for i in range(n)}
  for S0 in range(1,1<<n):
   L0=[i for i in range(n)if S0>>i&1]
   if all(M[i][j]==0 for i,j in combinations(L0,2)):
    for i in L0:clique0[i].append(L0)
  for central in range(6):
   labs=[(i,t)for i in range(n)for t in(-1,1)]+([(-1,0)]if central else[])
   G=[]
   for a,sa in labs:
    row=[]
    for b,sb in labs:
     c=0 if min(a,b)<0 or a==b else M[a][b]*sa*sb
     row.append((-3,5,3)[{0:0,1:1,-1:2}[c]])
    G.append(row)
   ws=[1]*(2*n)+([central]if central else[])
   if any(central+2*len(I)>7 for J in clique0.values()for I in J)or not GramOK(G,ws):continue
   def add(j):
    hist[n,central]+=1
    score=central*(central-1)//2+sum(ws[2*i]*ws[2*i+1]for i in range(n));bestby[central]=max(bestby[central],score)
    non=score-central*(central-1)//2
    uu=sum(FF(w*(w-1)*ws[i^1],16*(7-w))for i,w in enumerate(ws[:2*n]))
    for t in trade:
     if non>t:
      assert uu>0
      trade[t]=max(trade[t],FF(non-t)/uu)
    for i in range(j,2*n):
     if ws[i]+ws[i^1]>=7-central:continue
     bad=False
     for I in clique0[i//2]:
      if central+sum(ws[2*j]+ws[2*j+1]for j in I)>=7:bad=True;break
     if bad:continue
     ws[i]+=1
     if GramOK(G,ws):add(i)
     ws[i]-=1
   add(0)
 print('MASS',n,bestby,flush=True)
print('HIST',sorted(hist.items()),flush=True)


assert [sizes[n] for n in range(1,10)] == [1,93,2122,13181,18375,8820,4116,1176,147]
assert sum(sizes.values()) == 48031
assert [len(r) for r in reps[1:10]] == [1,2,5,12,9,7,3,1,1]
assert not any(reps[10:])
assert list(bestby.values()) == [16,16,17,19,14,14,15,21]
assert max(bestby[m]-m*(m-1)//2 for m in range(8))==16
assert all(trade[t]==FF(5*(16-t),2)for t in trade)
print('PASS true 022 fibers; nonnative affine price',trade)
