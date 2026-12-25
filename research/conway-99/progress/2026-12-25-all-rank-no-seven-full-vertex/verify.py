"""Seven full lines at a graph vertex: binary four-tile algebra, exact enumeration."""
from itertools import product, combinations
from collections import Counter
I=9
def mul(a,b):
 c=0
 for i,j in product(range(2),repeat=2):
  bit=sum(((a>>(2*i+k))&1)*((b>>(2*k+j))&1) for k in range(2))%2
  c|=bit<<(2*i+j)
 return c
M=[[mul(a,b) for b in range(16)]for a in range(16)]
G=tuple(a for a in range(16) if I in M[a]); inv={a:next(b for b in G if M[a][b]==I) for a in G}
H=tuple(a for a in G if a==inv[a])
assert len(G)==6 and len(H)==4
E=range(4)
def angles(P,Q,U):
 return tuple((I,M[P][U if a in (1,2) else I],M[Q][U if a in (1,3) else I])for a in E)
first=tuple(angles(I,I,U) for U in H); rest=tuple(angles(P,Q,U)for P,Q,U in product(G,G,H))
def cross(A,B):
 for a,b in product(E,repeat=2):
  if a==b:continue
  n,k=(i for i in range(3) if i!=(a^b)-1)
  g=M[inv[A[a][n]]][B[b][n]]^M[inv[A[a][k]]][B[b][k]]
  if g not in G:return False
 return True
bases=list(combinations(E,2))
comp=[bases.index(tuple(i for i in E if i not in ij))for ij in bases]
def gram(a,b):
 g=0
 for k,v in enumerate(a):
  if v and b[comp[k]]: g^=M[inv[v]][b[comp[k]]]
 return g
def extend(k,c,d):
 for t,u in d.items():
  g=gram(c,u)
  if set(t)&set(k):
   if g:return False
  else:
   if g not in G:return False
 return True
def holset(d):
 return {M[M[gram(d[a],d[b])][gram(d[b],d[c])]][gram(d[c],d[a])]for a,b,c in combinations(d,3) if len(set(a+b+c))==6}
edges={(a,b)for a,b in product(rest,repeat=2) if cross(a,b)}
sol=[(a,b,c)for a in first for b in rest if (a,b)in edges for c in rest if (a,c)in edges and (b,c)in edges]
assert len(edges)==72 and len(sol)==2
st=Counter()
for ABC in sol:
 bb={e:tuple(I if e==f else 0 for f in bases) for e in bases}
 for x,A in enumerate(ABC,4):
  for a in E:bb[a,x]=tuple(A[a][(e[0]^e[1])-1] if a in e else 0 for e in bases)
 def rec(bb,ks):
  if not ks:
   assert len(bb)==21 and holset(bb)=={I}
   # count pairwise-disjoint triples explicitly
   assert sum(len(set(a+b+c))==6 for a,b,c in combinations(bb,3))==105
   st['full']+=1;return
  k=ks[0]
  for t in product(G,repeat=5):
   col=(I,)+t
   if not extend(k,col,bb):continue
   st['gram'+str(k)]+=1
   rec({**bb,k:col},ks[1:])
 rec(bb,list(combinations(range(4,7),2)))
assert st['full']==2
print('two full 12-dimensional templates, both have 105 identity triangle holonomies;',dict(st))
# Finish independently with exact one-factor intersection test.
def pm(V):
 if not V:yield ();return
 for i in range(1,len(V)):
  for t in pm(V[1:i]+V[i+1:]):yield ((V[0],V[i]),)+t
U=list(range(7));choices=[]
for k in U:
 p=list(pm([i for i in U if i!=k]));F=[]
 for S in combinations(range(15),5):
  if len(set(sum((p[i]for i in S),())))<15:continue
  L=frozenset(tuple(sorted(y)) for i in S for y in combinations(p[i],2))
  assert len(L)==15
  F.append(L)
 assert len(F)==6;choices.append(F)
levels=[frozenset()]
sizes=[1]
for F in choices:
 levels=[old|one for old in levels for one in F if not old&one]
 sizes.append(len(levels))
assert not levels
print('compatible prefixes of 7 actual local K6 factorizations:',sizes)
print('PASS: no all-seven-full vertex; every vertex lies on at least one triangle with at most three actual grids.')
