from itertools import product
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def rel(x,y):
 if x==y:return 4
 c=dot(x,y);return min(c,-c%7)
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
X=[x for x in product(range(7),repeat=5)if dot(x,x)==1 and next(i for i in x if i)<=3]
assert len(X)==1225
R=[rel(X[0],z)for z in X]
for sign in (-1,1):
 K=[(-2,2*sign),(-1,0),(2,sign),(0,-2*sign),(48,0)]
 for i in range(5):
  y=X[R.index(i)]
  tmp=[mul(K[a],K[rel(z,y)])for a,z in zip(R,X)]
  assert tuple(map(sum,zip(*tmp)))==tuple(196*n for n in K[i])
def abs7(t):return min(t%7,-t%7)
assert {t:abs7(t*pow(12,-1,7))for t in (0,1,2,4)}=={0:0,1:3,2:1,4:2}
assert {t:abs7(t*pow(25,-1,7))for t in (1,3,5,9)}=={1:2,3:1,5:3,9:3}
print("PASS both rank-300 projector rows; all physical types")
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
best=[0]*10;num=Counter();cans=[0]*10
def go(S,P,ZP):
 t=S.bit_count();num[t]+=1
 if t>=2:
  cans[t]=max(cans[t],ZP.bit_count())
  if chrom(ZP,za)>best[t]:best[t]=omega(ZP,best[t])
 while P:
  z=P&-P;P^=z;i=z.bit_length()-1;T=S|z;Q=P&adj[i]
  if (T&rows[i]).bit_count()==3:Q&=~rows[i]
  if (T&cols[i]).bit_count()==3:Q&=~cols[i]
  go(T,Q,ZP&fz[i])
assert omega((1<<len(Z))-1)==omega(fz[0])==7
go(1,adj[0],fz[0])
assert sorted(num.items())==list(enumerate((1,187,8767,116473,535570,836577,388962,64092),1))
assert best[2:9]==[7,7,7,7,7,4,4]
assert cans[2:9]==[70,28,16,11,8,4,4]
print('PASS full eight tangent stars and orthogonal caps',sorted(num.items()),flush=True)

from itertools import combinations
def bits(p):
 while p:
  b=p&-p;p^=b;yield b.bit_length()-1
def chk(V14):
 n=len(V14);G=[[((t*s+dp(e,v))%7)for s,v in V14]for t,e in V14];census['13 tested']+=1
 assert all(x in (0,1,6)for y in G for x in y)
 deg=[sum(h!=0 for h in row)-1 for row in G]
 if any(x not in (5,6,8)for x in deg)or max(deg)!=goal:return
 census['suitable-degree']+=1
 for i,R in enumerate(G):
  A=[j for j,h in enumerate(R)if j!=i and h]
  for L in combinations(A,4):
   if all(R[a]*R[b]*G[a][b]%7==1 for a,b in combinations(L,2)):return
 census['no coherent5']+=1
 if census['no coherent5']<=1:print("SAMPLE",V14,G,flush=True)
def go(S,P,ZP):
 k=S.bit_count()
 if ZP.bit_count()<12-goal:return
 if k==goal:
  census['enough-Z']+=1
  for z in combinations(bits(ZP),12-goal):
   if all((za[a]>>b)&1 for a,b in combinations(z,2)):
    chk([(1,(0,0,0,0))]+[(1,V[i])for i in bits(S)]+[(0,Z[i])for i in z])
  return
 while P:
  b=P&-P;P^=b;i=b.bit_length()-1;T=S|b;Q=P&adj[i]
  if (T&rows[i]).bit_count()==3:Q&=~rows[i]
  if (T&cols[i]).bit_count()==3:Q&=~cols[i]
  go(T,Q,ZP&fz[i])
for goal in(6,8):
 census=Counter();go(1,adj[0],fz[0]);print(goal,census,flush=True)
 assert census['13 tested']=={6:51450,8:1176}[goal]
 assert census['suitable-degree']==0
