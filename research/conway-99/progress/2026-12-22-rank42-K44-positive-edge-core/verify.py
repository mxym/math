from itertools import combinations,combinations_with_replacement,product,permutations
from collections import Counter
from math import comb
P=range(6);t=tuple(combinations(P,3));u=tuple(combinations(P,4))
A=(0,1,2);B=(3,4,5);cross=list(product(A,B))
W=tuple(combinations(A,2))+tuple(combinations(B,2))
U=tuple(combinations(P,2));Bip={(i,j):(1 if (i,j)==(0,3)else 2)for i,j in cross}
deg=[7,6,6,7,6,6]
C=[]
def near(z,edges):
 n=len(z)+6
 adj=[0]*n
 def e(i,j):
  adj[i]|=1<<j;adj[j]|=1<<i
 e(0,3)
 for i,j in edges:e(i+6,j+6)
 for k,q in enumerate(z,6):
  for i in q:e(i,k)
 for i,j in combinations(range(n),2):
  d=(adj[i]&adj[j]).bit_count()
  if d>2-(adj[i]>>j&1):return False
 return True
def enum(J,edges):
 q=Counter(x for U0 in J for x in U0)
 G=Counter(x for U0 in J for x in combinations(U0,2))
 if any(G[p]>d for p,d in Bip.items())or any(G[p]>2 for p in W):return
 ordinary=Counter({p:d-G[p]for p,d in Bip.items()})
 r=deg[:]
 for i in P:r[i]-=q[i]
 for p,n in ordinary.items():
  for i in p:r[i]-=n
 if min(r)<0:return
 for i,j,k in (A,B):
  for a,b,c in [(i,j,k),(i,k,j),(j,k,i)]:
   x=r[a]+r[b]-r[c]
   if x%2 or x<0:return
   x//=2
   if x+G[a,b]>2:return
   ordinary[a,b]=x
 O=tuple(sorted(ordinary.elements()))
 if len(J)+len(O)!=17:return
 if near(J+O,edges):return O

can1=lambda J:min(J,(J[1],J[0],J[2],J[3]),(J[0],J[1],J[3],J[2]),(J[1],J[0],J[3],J[2]),(J[2],J[3],J[0],J[1]),(J[2],J[3],J[1],J[0]),(J[3],J[2],J[0],J[1]),(J[3],J[2],J[1],J[0]))
can2=lambda J:min(J,(J[2],J[1],J[0]))
rels=[]
for k,JJ,E,can in [(1,product(t,repeat=4),[(0,1),(2,3)],can1),(2,product(t,u,t),[(0,1),(1,2)],can2)]:
 seen=set();n=0
 for J in JJ:
  J=can(J)
  if J in seen:continue
  seen.add(J)
  O=enum(J,E)
  if O is not None:rels.append((k,J,O));n+=1
 assert (len(seen),n)==({1:(22155,114),2:(3150,0)}[k])
 print(k,'special',len(seen),'surviving',n,flush=True)
def relabel(J,p):return tuple(tuple(sorted(p[i]for i in v))for v in J)
P0=[]
for s in (0,1):
 for a in ((1,2),(2,1)):
  for b in ((4,5),(5,4)):
   v=(0,*a,3,*b);P0.append(tuple((i+3*s)%6 for i in v))
out={}
for k,J,O in rels:
 can=can1 if k==1 else can2
 rep=min((can(relabel(J,p)),tuple(sorted(relabel(O,p))))for p in P0)
 out[k,rep]=out.get((k,rep),0)+1
assert Counter(k for k,_ in out)=={1:21}
assert sum(out.values())==114
print("PASS: 21 matching-edge cores, no negative P3")
