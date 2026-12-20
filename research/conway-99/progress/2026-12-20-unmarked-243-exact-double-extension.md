# Without first-wing labels: a 243-vertex control exterior has exactly two rooted attachments

Research progress, 2026-12-20. Zhang, Yongxian.

This is an example in the known (243,22,1,2) family, NOT a 99-vertex example. Fix the 180 exterior vertices and all their edges *pointwise*. Count completions by an unordered distinguished root triangle and its unlabelled 60 wing vertices, modulo relabeling the deleted 63 vertices only. Then there are **exactly two distinct completions** to the SRG parameters (243,22,1,2), with no overlap of their 60 wing-to-exterior contact sets. Neither proof nor claim that the complete graphs are nonisomorphic as abstract graphs. Behavior for (99,14,1,2) without the first-wing labeling remains unknown.

**Model.** Work in a 5-dimensional ternary vector space. Choose in lexicographic order the first monic quintic factor of Φ11 modulo 3 (coefficients in low-to-high order), let r be multiplication by X on the quotient, and use the eleven images of 1 under powers of r and their negatives as connection steps. Encode coordinates little-endian in base 3. The independent script first tests the full 243×243 integer matrix identity A²+A=20I+2J, symmetry, binary entries and diagonal. Root triangle (0,162,81). Remove the roots and their one-neighbors; on the remaining 180 labeled points let F be the 16-regular induced adjacency and let N=20I+2J−F−F². For the known triangle, N=CᵗC where the 60 different binary rows of C are the contact sets of the deleted wings. For *every* competing rooted completion on the same F this equation holds as well, by block multiplication. Each contact set has size 18; every pair in it has positive off-diagonal N. Between two distinct such rows the intersection is at most two (common-neighbor bound).

**Independent finite certificate.** Make the ordinary graph J on the 180 points with edge iff N>0 off-diagonal. It is 90-regular. I enumerated size-18 cliques twice via separately written recursion. Exact-size search with greedy-color upper bound visited 2,541 nodes. Bron–Kerbosch maximal cliques using a maximum-neighbor pivot and only the cardinality bound visited 70,476 nodes. Both returned exactly the same 120 cliques; the largest has size 18. Among them 60 are exactly the original rows. The other 60 are disjoint as a *collection of 18-subsets*: no row equals any original row. They are NOT disjoint at the level of individual exterior vertices. Write D for their incidence; DᵗD=N exactly on all 32,400 positions. Each exterior vertex is in six of these rows just as in C.

Construct the incompatibility graph on all 120 cliques, joining a pair of *distinct* rows iff they overlap on >2 exterior points. Direct literal count: this graph is connected, bipartite with the C/D shores, regular of degree 20. Every completion selects 60 distinct pairwise compatible rows, so its selected vertices form an independent set of exactly 60 here. Such a set already touches all 1,200 edges of the incompatibility graph (20×60). Its complement is independent, hence by connectedness the set must be exactly one of the two shores. This does not use automorphism assumptions or a group size.

**Actual extensions and uniqueness per shore.** For either 60-row shore, the graph on its rows with edges for intersection cardinality exactly one has exactly three components of size 20, each vertex having 18 such neighbors. In a true wing, each site singly intersects its 18 nonmate partners and is disjoint from its mate. This exhausts the 18 available one-intersections, forcing each component to be a complete wing and its missing internal edges to be the mate matching. Thus the partition into three wings, as an unordered partition, is forced by that shore. Choose a deterministic one of its components as P, ordering its rows by their distinctive 180-bit vectors. This fixes B and M0. The saturation reconstruction is unique for this fixed first wing in the family at n=20: every unsigned row graph has at least 34 sites (actually all 36 in this sample), misses ≤8 other sites, and rank is n−1. For each possible choice of first wing in D, the independent solver recovers the full 243×243 adjacency, verifies symmetry, degree, binary entries and every common-neighbor identity, and returns exactly those 60 D-rows. The original shore is realized by construction. Therefore precisely two attachments modulo permutations fixing every exterior vertex. The two are separated by even one specified true wing contact row in this example. Not a claim about all F in the 243 parameter set.

**Reproduce.** Python 3, NumPy and SymPy. No downloaded scripts executed. The script below was run in cloud memory, including both enumerators and all three alternate choices of wing. Its deprecated diagnostic numerical rank print is ancillary; neither exact count uses numerical rank. Compare the [fixed-wing uniqueness proof](2026-12-20-one-wing-sign-propagation.md).

```python
import numpy as np, sympy as sp
from itertools import combinations,product
from collections import deque,Counter
from random import Random
def add(a,b):
 z=0;p=1
 for i in range(5):z+=((a//p+b//p)%3)*p;p*=3
 return z
def lev(f,q):
 p=f[:]
 for i in range(len(f)-1,4,-1):
  k=p[i]
  for j,a in enumerate(q):p[i-5+j]=(p[i-5+j]-k*a)%3
 return not any(p)
q=next(list(c)+( [1] )for c in product(range(3),repeat=5)if lev([1]*11,list(c)+[1]))
def xp(y):
 v=[(y//3**i)%3 for i in range(5)]
 return sum(3**i*(((-q[i]*v[4])+(v[i-1] if i else 0))%3) for i in range(5))
r=1; steps=set()
for _ in range(11):
 steps.add(r);steps.add(add(r,r));r=xp(r)
assert len(steps)==22 and r==1
A=np.zeros((243,243),np.int64)
for r in range(243):
 A[r,[add(r,s) for s in steps]]=1
def correct(B):
 return (B.T==B).all() and not np.diag(B).any() and ((B==0)|(B==1)).all() and (B.sum(0)==B.sum(0)[0]).all() and np.array_equal(B@B+B,(int(B.sum(0)[0])-2)*np.eye(len(B),dtype=np.int64)+2)
assert correct(A)
def a(P,Q):return A[np.ix_(P,Q)]
class Rej(Exception):pass
def ck(v,s):
 if not v:raise Rej(s)
def solve(B,M,F):
 n,l=B.shape;I=np.eye(n,dtype=np.int64);IY=np.eye(l,dtype=np.int64)
 D=2-(I+M)@B-B@F
 ck(((D>=0)&(D<=2)).all()and (D.sum(0)==4).all()and ((D==2).sum(1)<=1).all(),'D')
 K=2*(n*IY+2-F-F@F-B.T@B)-D.T@D
 H=(D==1).astype(np.int64);C=H.T@H
 ck(np.array_equal(np.diag(C),np.diag(K))and(np.abs(K)<=C).all()and((C-K)%2==0).all(),'Gram')
 T=np.zeros((n,l),np.int64);summary=Counter()
 for i,h in enumerate(H):
  S=np.flatnonzero(h);Z=(abs(K[np.ix_(S,S)])==C[np.ix_(S,S)])
  deg=Z.sum(1)-1;summary[(len(S),int(min(deg)),int(max(deg)))]+=1
  ck(min(deg)>=len(S)-9,'degree')
  t={0:1};q=deque([0])
  while q:
   x=q.popleft()
   for y in np.flatnonzero(Z[x]):
    s=int(np.sign(K[S[x],S[y]]))*t[x]
    if y not in t:t[y]=s;q.append(y)
    else:ck(t[y]==s,'cycle')
  ck(len(t)==len(S),'connect')
  T[i,S]=[t[z]for z in range(len(S))]
 ck(np.array_equal(T.T@T,K),'decomp')
 rel=sp.Matrix(T@T.T).nullspace();ck(len(rel)==1,'rank');v=np.array(list(map(int,rel[0])),dtype=np.int64);ck((np.abs(v)==1).all() and not(v@T).any(),'relative')
 T=v[:,None]*T; C1=(D+T)//2;C2=(D-T)//2
 M1=(C1@C1.T==0).astype(np.int64);M2=(C2@C2.T==0).astype(np.int64)
 U=(2-B@C1.T-I-M-M1).T;ck(((U==0)|(U==1)).all() and(U.sum(1)==1).all()and (U.sum(0)==1).all(),'U')
 triangle=np.ones((3,3),np.int64)-np.eye(3,dtype=np.int64);R=np.zeros((3,3*n),np.int64)
 for i in range(3):R[i,i*n:(i+1)*n]=1
 S=np.block([[M,I,I],[I,M1,U],[I,U.T,M2]]);Y=np.vstack([B,C1,C2]);C0=np.zeros((3,l),np.int64)
 G=np.block([[triangle,R,C0],[R.T,S,Y],[C0.T,Y.T,F]])
 ck(correct(G),'final')
 return T,G,summary
rng=Random(883733)
def wings(r):
 troot,qroot,rroot=r
 W=[set(np.flatnonzero(A[u]))-set(r) for u in r];n=len(W[0]);assert n==20
 P=sorted(W[0]);rng.shuffle(P)
 Q=[int(next(v for v in W[1]if A[u,v]))for u in P]
 S=[int(next(v for v in W[2]if A[u,v]))for u in P]
 Y=sorted(set(range(len(A)))-set(P+Q+S)-set(r));rng.shuffle(Y)
 B=a(P,Y);M=a(P,P);F=a(Y,Y)
 T,G,summary=solve(B,M,F);t0=a(Q,Y)-a(S,Y)
 ck(np.array_equal(T,t0)or np.array_equal(T,-t0),'relativeorientation')
 Z=list(r)+P+Q+S+Y if np.array_equal(T,t0) else [r[0],r[2],r[1]]+P+S+Q+Y
 ck(np.array_equal(G,a(Z,Z)),'entire_243')
 bad=Counter()
 for rep in range(8):
  while True:
   u,v,w,x=rng.sample(range(len(Y)),4)
   if F[u,v]and F[w,x]and not F[u,w]and not F[v,x]:break
  F2=F.copy()
  for z,y in ((u,v),(w,x),(u,w),(v,x)):F2[z,y]=F2[y,z]=1-F[z,y]
  try:solve(B,M,F2);bad['unexpected pass']+=1
  except Rej as e:bad[str(e)]+=1
 return summary,bad

t,q,r=0,162,81
ring={t,q,r}
ws=[sorted(set(np.flatnonzero(A[i]))-ring) for i in ring];Y=sorted(set(range(243))-ring-set.union(*map(set,ws)))
F=a(Y,Y);C=a(sum(ws,[]),Y);N=20*np.eye(len(Y),dtype=np.int64)+2-F-F@F
assert np.array_equal(N,C.T@C)
g=[sum(1<<int(j)for j in np.flatnonzero(N[i]>0)if j!=i) for i in range(len(F))]
print('U degree',Counter(e.bit_count()for e in g))

import time
now=time.monotonic
target=18;ans=set();nodes=0;beg=now()
def mc(P,cl,h):
 global nodes
 nodes+=1
 if h==target:
  ans.add(cl);return
 need=target-h
 if P.bit_count()<need:return
 seq=[];bounds=[];left=P;k=0
 while left:
  avail=left;k+=1
  while avail:
   bit=avail&-avail;i=bit.bit_length()-1
   seq.append((bit,i));bounds.append(k)
   left^=bit;avail &=~(g[i]|bit)
 for t,b in zip(reversed(seq),reversed(bounds)):
  if b<need:return
  x,i=t;P^=x
  mc(P&g[i],cl|x,h+1)
mc((1<<len(F))-1,0,0)
true={sum(1<<int(j)for j in np.flatnonzero(r))for r in C}
print('cliques of at least target',target,len(ans),'true',len(true),len(ans&true),'nodes',nodes,'elapsed',now()-beg)

fake=ans-true;D=np.array([[int(m>>j&1) for j in range(len(F))]for m in sorted(fake)],dtype=np.int64)
def mstat(x):return Counter(map(int,x.ravel()))
print('fake column degrees',mstat(D.sum(0)),'Gram discrepancy',mstat(D.T@D-N),'fake-vs-true',mstat(D@C.T))
print('true/fake | F matching/private gate',[(nm,Counter(tuple(sorted(Counter(map(int,(F+np.eye(len(Y),dtype=np.int64))@r)).items()))for r in R))for nm,R in [('true',C),('fake',D)]])
H=D@D.T;print('fake inters distinct',mstat(H[np.triu_indices_from(H,1)]))
assert np.array_equal(D.T @ D, N)

hg=D@D.T;todo=set(range(60));wings=[]
while todo:
 st={todo.pop()}
 while True:
  nx=set(np.flatnonzero((hg[sorted(st)]==1).any(0)))&todo
  if not nx:break
  st|=nx;todo-=nx
 wings.append(sorted(st))
for w in wings:
 b=D[w,:];m=((b@b.T)==0).astype(np.int64)
 try:
  tt,gg,summ=solve(b,m,F); print('fake completion PASS', len(w),gg.shape,correct(gg),summ)
  cc=gg[3:63,63:]; rows={sum(1<<int(j)for j in np.flatnonzero(row)) for row in cc};print('identical fake 60 rows?',rows==fake, 'overlap true',len(rows&true))
 except Rej as e: print('fake rejected',e)

allrows=C.tolist()+D.tolist(); H=np.array(allrows)@np.array(allrows).T; bad=H>2;np.fill_diagonal(bad,False);degree=bad.sum(1)
seen={0};front=seen.copy()
while front:
 front=set(np.flatnonzero(bad[list(front)].any(axis=0)))-seen;seen|=front
print('incompatible graph visited',len(seen),'Bipartite',not bad[:60,:60].any() and not bad[60:,60:].any(),'degreehist',Counter(map(int,degree)))
from itertools import combinations
maximal=[];bk_nodes=0
def bk(cl,p,x):
 global bk_nodes
 bk_nodes+=1
 if cl.bit_count()+p.bit_count()<18:return
 if not p and not x:
  maximal.append(cl);return
 bs=p|x
 if not bs:return
 b=max((a for a in range(len(F)) if ((bs>>a)&1)),key=lambda v:(p&g[v]).bit_count())
 a=p&~g[b]
 while a:
  bit=a&-a;v=bit.bit_length()-1
  bk(cl|bit,p&g[v],x&g[v])
  a^=bit;p^=bit;x|=bit
bk(0,(1<<len(F))-1,0)
assert len(maximal)==len(set(maximal))
S={sum(c) for m in maximal for c in combinations([1<<i for i in range(len(F)) if m>>i&1],18)}
print('second',len(S),max(m.bit_count()for m in maximal),S==ans,bk_nodes)

```
