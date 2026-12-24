import itertools as I
from collections import Counter
def canon(g):
 n=len(g);col=[a.bit_count()for a in g]
 while 1:
  sh=[(col[i],tuple(sorted(col[j]for j in range(n)if g[i]>>j&1))) for i in range(n)]
  key={s:i for i,s in enumerate(sorted(set(sh)))};new=[key[s]for s in sh]
  if new==col:break
  col=new
 groups=[[i for i in range(n)if col[i]==c]for c in sorted(set(col))]
 # Within a refinement class, permutations of pairwise twins change no adjacency.
 opts=[]
 for G in groups:
  if all((g[i]|(1<<i))==(g[G[0]]|(1<<G[0]))for i in G) or all(g[i]==g[G[0]] for i in G):opts.append([G])
  else:opts.append(I.permutations(G))
 return min(tuple(sum((1<<l)for l,j in enumerate(order)if g[i]>>j&1)for i in order)for q in I.product(*opts)for order in [sum((list(s)for s in q),[])])
def nextgs(gs):
 ns=set()
 for g in gs:
  n=len(g)
  for m in range(1<<n):
   if any(g[i]&m for i in range(n)if m>>i&1):continue
   h=tuple(a+((m>>i&1)<<n) for i,a in enumerate(g))+(m,)
   ns.add(canon(h))
 return ns
def grank(B,p=7):
 A=[r[:]for r in B];n=len(A);d=1;ra=0
 for j in range(n):
  k=next((k for k in range(ra,n)if A[k][j]%p),None)
  if k is None:continue
  if k!=ra:A[k],A[ra]=A[ra],A[k];d=-d
  z=A[ra][j]%p;d=d*z%p
  for k in range(ra+1,n):
   t=A[k][j]*pow(z,-1,p)%p
   A[k]=[(a-t*b)%p for a,b in zip(A[k],A[ra])]
  ra+=1
 return ra,d if ra==n else 0
def okr(g):
 n=len(g);M=[[0 if i==j else 2 if g[i]>>j&1 else 4 for j in range(n)]for i in range(n)]
 r,_=grank(M)
 if r==6:
  det=next((q for x in I.combinations(range(n),6) if (q:=grank([[M[i][j]for j in x]for i in x])[1])),None)
  assert det;return det in (1,2,4)
 return r<6
G={()}; counts=[]
for i in range(1,9):G=nextgs(G);counts.append(len(G))
valid=[g for g in G if min(x.bit_count()for x in g)>=1 and okr(g)]
print('rank38 preliminary',len(valid),Counter(sum(x.bit_count() for x in g)//2 for g in valid),flush=True)
assert counts==[1,2,3,7,14,38,107,410]
assert valid==[(6,9,9,6,96,144,144,96)]
print(counts,valid,"PASS: two disjoint four-cycles")
