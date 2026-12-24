from collections import Counter
from itertools import product
V=[z for z in product(range(7), repeat=4) if any(z) and (z[0]*z[3]-z[1]*z[2])%7==0]
def dp(x,y):return (x[0]*y[3]+x[3]*y[0]-x[1]*y[2]-x[2]*y[1])%7
def norm(k):
 a=next(n for n in k if n);return tuple(z*pow(a,-1,7)%7 for z in k)
def rc(z):
 a,b,c,d=z
 return (norm((a,c)if a or c else (b,d)),norm((a,b)if a or b else(c,d)))
RC=list(map(rc,V));adj=[];rows=[];cols=[]
for i,x in enumerate(V):
 adj.append(sum(1<<j for j,y in enumerate(V)if i!=j and dp(x,y) in (0,5,6)))
 rows.append(sum(1<<j for j,t in enumerate(RC)if t[0]==RC[i][0]));cols.append(sum(1<<j for j,t in enumerate(RC)if t[1]==RC[i][1]))
def bit(p):return p&-p
def colors(P):
 O=[];c=0
 while P:
  c+=1;rem=P
  while rem:
   b=bit(rem);i=b.bit_length()-1;P^=b;rem^=b;rem&=~adj[i];O.append((i,c))
 return O

Z=[z for z in product(range(7),repeat=4)if dp(z,z)==1 and next(u for u in z if u)<=3]
assert len(Z)==168
za=[sum(1<<j for j,w in enumerate(Z)if i!=j and dp(v,w)in(0,1,6))for i,v in enumerate(Z)]
fz=[sum(1<<j for j,w in enumerate(Z)if dp(v,w)in(0,1,6))for v in V]
def chrom(P,A):
 if not P:return 0
 c=0
 while P:
  c+=1;R=P
  while R:
   z=R&-R;j=z.bit_length()-1;P^=z;R^=z;R&=~A[j]
 return c
def omega(P,base=0):
 b=base
 def go(n,p):
  nonlocal b
  b=max(b,n)
  if n+p.bit_count()<=b:return
  O=[];c=0;rem=p
  while rem:
   c+=1;Q=rem
   while Q:
    z=Q&-Q;Q^=z;rem^=z;j=z.bit_length()-1;Q&=~za[j];O.append((j,c))
  for j,c in reversed(O):
   if n+c<=b:return
   go(n+1,p&za[j]);p^=1<<j
 go(0,P);return b

from itertools import combinations
from functools import lru_cache
def bits(P):
 while P:
  b=P&-P;P^=b;yield b.bit_length()-1
# Within Z, remove any switchable-positive triangle of 3 heavy lines
bad=[[0]*len(Z)for i in Z]
for i in range(len(Z)):
 for j in bits(za[i]):
  ij=dp(Z[i],Z[j])
  if ij:
   bad[i][j]=sum(1<<k for k in bits(za[i]&za[j])if ij*dp(Z[i],Z[k])*dp(Z[j],Z[k])%7==1)
# fixed tangent i vs two orth candidates signed-product1
vbad=[]
for x,m in zip(V,fz):
 L=[0]*len(Z);h=[dp(z,x)for z in Z]
 for j in bits(m):
  if h[j]:L[j]=sum(1<<k for k in bits(m&za[j])if h[j]*h[k]*dp(Z[j],Z[k])%7==1)
 vbad.append(L)
def orthgo(P,A,L,N):
 global best
 best=max(best,N)
 if N+P.bit_count()<=best:return
 O=[];c=0;rem=P
 while rem:
  c+=1;R=rem
  while R:
   b=R&-R;i=b.bit_length()-1;rem^=b;R^=b;R&=~za[i];O.append((i,c))
 for i,c in reversed(O):
  if N+c<=best:return
  Q=P&za[i]
  for j in A:Q&=~bad[i][j]
  for j in L:Q&=~vbad[j][i]
  orthgo(Q,A+[i],L,N+1);P^=1<<i
def go(S,P,ZP):
 t=len(S);num[t]+=1
 if t+1+ZP.bit_count()>best:orthgo(ZP,[],S,t+1)
 while P:
  b=P&-P;P^=b;i=b.bit_length()-1;Q=P&adj[i]&~rows[i]&~cols[i];Y=ZP&fz[i]
  for j in S:
   h=(1+dp(V[i],V[j]))%7
   if h:
    Q=sum(1<<k for k in bits(Q)if h*(1+dp(V[i],V[k]))*(1+dp(V[j],V[k]))%7!=1)
    Y=sum(1<<k for k in bits(Y)if h*dp(V[i],Z[k])*dp(V[j],Z[k])%7!=1)
  go(S+[i],Q,Y)
best=1;num=Counter();orthgo((1<<len(Z))-1,[],[],1)
assert best==5;print("orth only heavy",best,flush=True)
go([0],adj[0]&~rows[0]&~cols[0],fz[0]);assert best==9 and [num[i]for i in range(1,7)]==[1,98,1176,2597,735,147];print("max heavy",best,"stars",num,flush=True)

 # relative to root
LV=[(1,(0,0,0,0))]+[(1,e)for e in V]+[(0,z)for z in Z]
def pd(x,y):return(x[0]*y[0]+dp(x[1],y[1]))%7
A=[[pd(p,q)for q in LV]for p in LV]
C=[sum(1<<j for j,c in enumerate(row)if i!=j and c in(0,1,6))for i,row in enumerate(A)]
from functools import lru_cache
@lru_cache(None)
def compat2(i,j):
 h=A[i][j]
 if not h:return C[i]&C[j]
 return sum(1<<k for k in bits(C[i]&C[j])if h*A[i][k]*A[j][k]%7!=1)
def chk(L):
 P=C[0];deg=[sum(bool(A[a][b])for b in L)-1 for a in L]
 if max(deg)!=len([x for x in L if 0<x<385]):return
 for x in L:P&=C[x]
 for a,b in combinations(L,2):P&=compat2(a,b)
 num['H9']+=1;num['maxlight']=max(num['maxlight'],P.bit_count())
 if P.bit_count()>=3:
  for a,b,c in combinations(bits(P),3):
   if all((C[x]>>y)&1 for x,y in ((a,b),(a,c),(b,c))):
    num['L3']+=1;return
def orthgo(P,A,L,N):
 if N+P.bit_count()<9:return
 if N==9:chk([0]+[1+i for i in L]+[385+i for i in A]);return
 while P:
  z=P&-P;P^=z;i=z.bit_length()-1;Q=P&za[i]
  for j in A:Q&=~bad[i][j]
  for j in L:Q&=~vbad[j][i]
  orthgo(Q,A+[i],L,N+1)
def go(S,P,ZP):
 if len(S)>=2:orthgo(ZP,[],S,1+len(S))
 while P:
  b=P&-P;P^=b;i=b.bit_length()-1;Q=P&adj[i]&~rows[i]&~cols[i];Y=ZP&fz[i]
  for j in S:
   h=(1+dp(V[i],V[j]))%7
   if h:
    Q=sum(1<<k for k in bits(Q)if h*(1+dp(V[i],V[k]))*(1+dp(V[j],V[k]))%7!=1)
    Y=sum(1<<k for k in bits(Y)if h*dp(V[i],Z[k])*dp(V[j],Z[k])%7!=1)
  go(S+[i],Q,Y)
num=Counter();go([0],adj[0]&~rows[0]&~cols[0],fz[0]);assert num['H9']==294 and num['maxlight']==0;print(num,flush=True)
from itertools import product
# four-space nonsquare normalized by 36 or 9; determinant class unaffected in dimension 4
def dot(x,y):return (sum(a*b for a,b in zip(x[:3],y[:3]))+3*x[3]*y[3])%7
# physical norm36 mod7=1, Gram h_i h_j=±4→relation 3. Model normalized unit after scaling by 36
X=[x for x in product(range(7),repeat=4)if dot(x,x)==1 and next(a for a in x if a)<=3]
A=[sum(1<<j for j,y in enumerate(X)if dot(x,y)in(3,4))for x in X]
best=1;nodes=0
def go(n,P):
 global best,nodes
 nodes+=1;best=max(best,n)
 rem=P;O=[];c=0
 while rem:
  c+=1;R=rem
  while R:
   b=R&-R;rem^=b;R^=b;i=b.bit_length()-1;R&=~A[i];O.append((i,c))
 for i,c in reversed(O):
  if n+c<=best:return
  go(n+1,P&A[i]);P^=1<<i
go(1,A[0]);assert (len(X),best,nodes)==(175,4,39);print("16/20 common axes",len(X),best,nodes)

from itertools import product
# four-space nonsquare normalized by 36 or 9; determinant class unaffected in dimension 4
def dot(x,y):return (sum(a*b for a,b in zip(x[:3],y[:3]))+x[3]*y[3])%7
# physical norm36 mod7=1, Gram h_i h_j=±4→relation 3. Model normalized unit after scaling by 36
X=[x for x in product(range(7),repeat=4)if dot(x,x)==1 and next(a for a in x if a)<=3]
A=[sum(1<<j for j,y in enumerate(X)if dot(x,y)in(0,3,4))for x in X]
best=1;nodes=0
def go(n,P):
 global best,nodes
 nodes+=1;best=max(best,n)
 rem=P;O=[];c=0
 while rem:
  c+=1;R=rem
  while R:
   b=R&-R;rem^=b;R^=b;i=b.bit_length()-1;R&=~A[i];O.append((i,c))
 for i,c in reversed(O):
  if n+c<=best:return
  go(n+1,P&A[i]);P^=1<<i
go(1,A[0]);assert (len(X),best,nodes)==(168,12,24);print("16/16 common axes",len(X),best,nodes)
