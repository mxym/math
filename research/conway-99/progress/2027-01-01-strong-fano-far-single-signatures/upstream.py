from itertools import combinations,permutations,product
from collections import Counter

# indices 0,1,2,3 central positive1,2 negative3,7. 10 sites per arm ordered by sign, private at index4 each.
A,B=[4,7,5,6,3],[1,5,2,6,4]
C=[1,2,3,7]
def hit(x,y):return (x&y).bit_count()%2
def base(n):
 G=[0]*(4+10*n)
 def edge(i,j):
  G[i]|=1<<j;G[j]|=1<<i
 for i,j in product(range(2),range(2,4)):edge(i,j)
 for z in range(n):
  i0=4+10*z
  for i in range(5):
   for j in range(2):
    if hit(A[i],C[j+2]):edge(i+i0,j+2)
    if hit(B[i],C[j]):edge(i+5+i0,j)
   for j in range(5):
    if hit(A[i],B[j]):edge(i+i0,j+5+i0)
 return G
def ruled(G):
 for i in range(len(G)):
  for j in range(i):
   if (G[i]&G[j]).bit_count()+(G[i]>>j&1)>2:return True
 return False
def edge(G,i,j):G[i]|=1<<j;G[j]|=1<<i
def arms(G,i,j,a,b,t):
 G=G.copy();p=4+i*10;q=4+j*10
 for h,k in enumerate(a):edge(G,p+h,q+k)
 for h,k in enumerate(b):edge(G,p+5+h,q+5+k)
 if not t:
  edge(G,p+4,q+9);edge(G,p+9,q+4)
 return G
def pairs(t):
 G=base(2);out=[]
 for a,b in product(permutations(range(4 if t else 5)), repeat=2):
  g=arms(G,0,1,a,b,t)
  if ruled(g):continue
  out.append((a,b))
 return out
from itertools import product,permutations,combinations
from collections import defaultdict,Counter
from functools import lru_cache
def amap():
 A0=[1,2]+A;B0=[3,7]+B;em=(0,1,4,5,6,7,8);en=(2,3,9,10,11,12,13)
 L=[];groups=defaultdict(list)
 for flip in (0,1):
  tarA,tarB=(en,em) if flip else (em,en)
  a,b=(B0,A0)if flip else(A0,B0)
  for c in permutations(range(1,8),3):
   if c[0]^c[1]==c[2]:continue
   cv=[(c[0] if t&1 else 0)^(c[1] if t&2 else 0)^(c[2] if t&4 else 0)for t in range(8)]
   invd=[next(y for y in range(8) if all(hit(z,x)==hit(cv[z],y)for z in (1,2,4)))for x in range(8)]
   p=[-1]*14
   for j,x in zip(em,A0):p[j]=tarA[a.index(cv[x])]
   for j,x in zip(en,B0):p[j]=tarB[b.index(invd[x])]
   if max(p[:4])>3:continue
   groups[tuple(p[:4])].append(p)
 for perm in (u for group in groups.values() for u in group):
  bg=base(1);assert sorted(perm)==list(range(14)) and set(perm[:4])==set(range(4))
  assert all(((bg[i]>>j)&1)==((bg[perm[i]]>>perm[j])&1)for i in range(14)for j in range(14))
 return groups
def canon(t):
 P=pairs(t);maps=amap();S=set(P);O=[]
 for a,b in P:
  if (a,b)not in S:continue
  O.append((a,b));e=[(i,j)for i,j in enumerate(a)]+[(i+5,j+5)for i,j in enumerate(b)]
  for gs in maps.values():
   for m,n in product(gs,repeat=2):
    for sw in (0,1):
     ee=[(m[i+4]-4,n[j+4]-4)for i,j in e]
     if sw:ee=[(j,i)for i,j in ee]
     ee.sort();s0=tuple(j for i,j in ee if i<5);s1=tuple(j-5 for i,j in ee if i>=5)
     S.discard((s0,s1))
 assert not S
 return O
def board(t,pair):
 a,b=pair;G=arms(base(2),0,1,a,b,t)
 return G
def cols(t,G):
 def mask(*args):return sum(1<<j for j in args)
 Plus=[mask(0,1,*range(4+i*10,9+i*10))for i in range(2)]
 Min=[mask(2,3,*range(9+i*10,14+i*10))for i in range(2)]
 z=defaultdict(set);H={}
 for i in range(2):
  for m in [0]+[(1<<a)|(1<<b) for a,b in product(range(24),repeat=2)if (Plus[i]>>a&1)and(Min[i]>>b&1)]:
   z[i,m&15].add(m)
 bad=[sum(1<<j for j in range(24)if i!=j and (G[i]&G[j]).bit_count()+(G[i]>>j&1)==2)for i in range(24)]
 for h in range(16):
  for m,n in product(z[0,h],z[1,h]):
   x=m|n
   if not any((bad[i]&x) or (G[i]&x).bit_count()>1 for i in range(24) if x>>i&1) and all((g&x).bit_count()<=2 for g in G):
    H[x]=(int(not m),int(not n))
 return H
def subset(x):
 while x:
  a=x&-x;x^=a;yield a.bit_length()-1
def mk(s):return sum(1<<i for i in s)
def squares(G,A,B):
 return [(p,tuple(subset(G[p[0]]&G[p[1]]&B)))for p in combinations(A,2)if (G[p[0]]&G[p[1]]&B).bit_count()==2]
G=base(1);Q=squares(G,range(4,9),mk(range(9,14)));assert len(Q)==8
def code(G,a,b,c,d):
 return sum(((G[i]>>j)&1)<<(4*r+s)for r,i in enumerate(a+b)for s,j in enumerate(c+d))
tpl={code(G,i,j,u,v)for a,b in Q for i,j,u,v in product(permutations((0,1)),permutations((2,3)),permutations(a),permutations(b))}
def frame(G):
 qs=squares(G,range(4,9),mk(range(9,14)));assert len(qs)==8
 rm=squares(G,range(14,19),mk(range(19,24)));assert len(rm)==8
 out=[]
 for (b,a),(c,d) in product(qs,rm):
  if code(G,a,b,c,d)not in tpl:continue
  A=mk(a+c);B=mk(b+d);M=A|B
  if any((row&A).bit_count()>1 or (row&B).bit_count()>1 for i,row in enumerate(G)if not M>>i&1):continue
  out.append((A,B))
 return out
def compatible(f,g,G):
 a,b=f;c,d=g;x=a&c;y=b&d
 if max(x.bit_count(),y.bit_count())>2:return False
 if any(y&~G[i]for i in subset(x)):return False
 # repeat old square on any single board means three Fanos contain it
 for shifts in (4,14):
  if ((x|y)&(1023<<shifts)).bit_count()==4:return False
 return True
def hist(out,G):
 E=[mk(j for j,v in enumerate(out) if j!=i and compatible(u,v,G))for i,u in enumerate(out)];H=Counter()
 def visit(A,l):
  H[l]+=1
  if l==5:return
  while A:
   z=A&-A;A^=z;visit(A&E[z.bit_length()-1],l+1)
 visit((1<<len(out))-1,0);return H

