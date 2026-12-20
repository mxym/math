# Rooted 27-chart: four additional prism components are impossible

Research progress, 2026-12-20. Zhang, Yongxian.

**Relation to prior work.** The [existing rook-array theorem](../rook-array-exclusion/README.md) already excludes the entire 27-site chart without rank or symmetry assumptions. Therefore the corner tests below are alternative partial checks, not stronger chart exclusions. The further structural implication here is that a three-edge auxiliary path forces that previously excluded chart. The missing-corner, two-edge case is not settled by the old 27-site theorem.

Let the nine disjoint triangles C_ab (0≤a,b≤2) be an **induced** 27-site 3×3 chart in a hypothetical SRG(99,14,1,2): every union of three cells from one row, and every such column, induces a 3×3 rook grid; there are no other intercell edges. The relative permutations used in the two grid directions may be twisted. Mark any corner cell Q=C_00 (after choosing coordinates). Its own row and its own column already give two disjoint prism components of its 36-site first shell. It cannot have four further complete prism components. This result does not assume saturation, prior symmetry exclusions, a global count h, or a particular gluing.

## Dictionary and finite consequence

The [established 27-chart marginal replay](2026-12-20-27-chart-margins.md) enumerates the 59 root-marked gauge orbits of 1,296 standardized charts, retains 16, and emits exactly 1,380 outside-contact banks (a sum over those representatives; may include equivalent banks, no actual full graphs are asserted). A physical point outside the chart sees one physical site in each row and in each column. Its three core contacts therefore form a permutation word. All six word classes contain 12 distinct words. The two transversals through Q give 24 wing sites U, 12 in each class; these are the only unaccounted first-shell sites of Q. The other four classes are 48 outside sites V not contacting Q.

Consider one additional complete prism P at Q. The 9 points of Q and P would form a rook grid. Each site of each of the four corner cells C_ab, a,b>0, sees exactly one of the six P sites: it has no neighbor in Q and is outside that grid. As the three sites of each corner triangle have distinct P contacts (an edge already has its triangle mate as common neighbor), P has exactly three members in each U word class. The three P words in either class use each of the three labels of each of their two non-Q cells exactly once. Over both classes the root labels have multiplicities 2,2,2, as each Q vertex sees one matched pair of P. After choosing the six words satisfying these conditions, choose one vertex from each root-labeled pair to form one face of P; complement is the other. Fixing the first pair's choice up to interchanging faces leaves four possibilities. Internal adjacency is 'same face or same root label', omitting the diagonal. Every x∈P has precisely three neighbors in U, namely those three in P: the induced 36-site wing graph of a root triangle is cubic. Indeed if x neighbors root vertex c, x has one other neighbor in c's wing through the triangle of their edge, plus one in each of the other two wings because each of the corresponding two nonadjacent root vertices shares precisely c and one new neighbor with x.

Every x∈P has 3 neighbors in the 27-site chart; after its 3 known U neighbors, exactly 8 must belong to V. Let s_x be its 3-element core word and D the adjacency of the 27-chart. For every core vertex z the required count among those eight is the exact integer
    t(x,z)=2−[z∈s_x]−|N_D(z)∩s_x|−∑_{w∈N_P(x)}[z∈s_w].
If any is negative reject. Choose eight distinct V words whose membership-column sums equal t. No two of these words may overlap in two core sites: together with their common neighbor x that would give at least three common neighbors for a pair. Finally the six x-rows of P must partition V: every V site sees one P point in the grid Q∪P. Do **not** drop this partition check: simple per-row feasibility is weaker. Different candidate P components must be disjoint as subsets of U.

Standard-library Python replays: the bitset replay selects words by physical coordinate with the tightest remaining small quota, caching row sets by x and its three labeled neighbors, then tests exact covers and the packing of admissible six-sets. The sector replay instead splits V into its four j-face/k-face sectors, each with twelve words and three corner labels of multiplicity four. It chooses all subsets independently for each corner-label quota and tests within-sector pair conflicts; words in different sectors share at most one of j-face/k-face/corner. It glues the four two-margin vectors to the desired face totals and checks a six-way exact partition by repeated minimum-bucket choices. It enumerates individual six-sets and their four oriented face assignments without presupposing the other eighteen U sites split into prisms.

Bitset run: maximum candidate packing 0 on 55 contact banks, 1 on 930, 2 on 394, 3 on 1, and **4 on none**. Thus Q is not a six-prism root. The sole bound-three bank belongs to normalized gluing (0,1,3,4); these are still necessary projections, not real charts or graph completions. The separate sector-margin replay was run to completion and reproduced the counts in every class. As a necessity-of-filter control, dropping the six-row partition while keeping each row feasible leaves 310 banks that still admit four candidate prisms.

## Auxiliary-path consequence

Now assume a root Q has six complete prisms and a particular axis i on which all twenty outside triangles are monochromatic. (This holds when its opposite faces are saturated.) As in the [ten-face degree estimate](2026-12-20-six-prism-other-face-grid-budget.md), the graph E on the 20 far triangles has an edge of color j≠i when two of them form an additional full grid with a j wing face. E has degree ≤2 since every far triangle is monochromatic on at most three axes including i. Along a j edge, the two triples of physical wing sites agree on j and complement on all other axes. The degree-two colors are distinct; the available monochromatic axes are unchanged on crossing an edge. Thus a path of length three alternates distinct colors j,k,j. Each j and k take their two opposite signs along the path. Together with Q and the two faces of each of j,k, this gives the 3×3 chart with exactly one matching not yet required. Place Q at (0,0), the respective wings on its row and column, and each of the four exterior triples in the cell with its j,k signs. All three columns are full grids (using the repeated color and the root column); two of three rows are full, and the last comprises its wing face matched to both exterior triples.

There are no compensating diagonal edges: opposite far triangles have identical three-site footprints in the four coordinates outside j,k, giving twelve two-step paths between them through W. One intermediate path triangle gives another three via its two complete matchings. If e edges joined the two opposite far triangles, there would also be 4e paths inside those two triangles, from each cross edge and the two remaining points at either end. The available 18−e therefore gives 18−e≥12+3+4e, forcing e=0. Other off-row/column pairs have no edges by the six-prism decomposition and the j,k signs of the far cells. The three full column grids force all 72 exterior vertices to see exactly three sites of the 27, giving exactly 216 crossing edges. By 14-regularity the chart must have (27·14−216)/2=81 internal edges. That is the fully matched chart count, so all three missing edges are present: the remaining two triangles in the deficient row are perfectly matched (at most one edge per vertex between disjoint triangles) and the three intervening common wing sites identify the matching. Hence every three-edge path closes a four-cycle. The finite result above excludes that cycle at any six-prism Q. Thus E has only isolated points, isolated edges and three-site paths; |E|≤13, and the sum of grid degrees on the ten non-home wing faces is at most 10+13=23. Neither this theorem nor the finite test requires h=21, and neither settles existence of a general 99-graph.

## A two-edge path need not be silently closed

For a two-edge path, the partial chart has only eight triangles. The six points of its last incomplete row (and similarly column) form a prism. Every outside point sees two points among the full rows and two among the full columns, hence its counts in the two incomplete prisms are equal. In any single such prism, the only outside points seeing two of its sites are its three caps on transversal matched edges. Their endpoints are forced: a nonmatching cross pair already has two common neighbors internally; an intratriangle pair already has one. Therefore the incomplete row and column have the *same* three caps. This does not assert these caps make a ninth triangle, so two-edge paths have not been excluded here.


## Reproduce

Save the two Python files below. Run `python3 bitset_replay.py` for the reported full run; `python3 sector_replay.py` uses the alternate row calculation. Neither calls a numerical solver. The result here retains the exact six-row partition constraint in every candidate prism.

### `bitset_replay.py`

```python
from itertools import permutations,product,combinations
from collections import Counter
P=list(permutations(range(3)));I=P.index((0,1,2));cp=[[P.index(tuple(p[q[k]] for k in range(3))) for q in P] for p in P];inv=[r.index(0) for r in cp]
def mult(*a):
 z=0
 for t in a:z=cp[z][t]
 return z
def orbit(pp,root=False):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];gs=[g,[[inv[g[j][i]] for j in range(3)] for i in range(3)]];o=set()
 for a,b,h,t in product(P,P,range(6),gs):
  if root and (a[0] or b[0]):continue
  o.add(tuple(mult(h,inv[t[a[0]][b[j]]],t[a[i]][b[j]],inv[t[a[i]][b[0]]],t[a[0]][b[0]],inv[h]) for i in (1,2) for j in (1,2)))
 return o
def reps(root=False):
 seen=set();out=[]
 for pp in product(range(6),repeat=4):
  if pp in seen:continue
  o=orbit(pp,root);seen|=o;out.append((pp,len(o)))
 return out
def Wg(pp):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];W=[set() for _ in range(27)];key=lambda i,j,t:9*i+3*j+t
 for i,j,t in product(range(3),repeat=3):
  a=key(i,j,t)
  for l in range(3):
   if l!=t:W[a].add(key(i,j,l))
   if l!=j:W[a].add(key(i,l,t))
   if l!=i:W[a].add(key(l,j,P[g[l][j]].index(P[g[i][j]][t])))
 return W
def subs(W,cols):
 F=[[9*i+3*j+t for t in range(3)] for i,j in enumerate(cols)]
 L=[[[2-len(W[x]&W[y]) for y in b] for x in a] for a,b in combinations(F,2)]
 t12,t13,t23=L;third=sum(t23,[]);out=[]
 def dfs(i,rem,old):
  if i==3:
   if not any(rem):out.append(tuple(old))
   return
  rr=[[p for p in combinations(range(3),t12[i][j]) if all(rem[3*j+k] for k in p)] for j in range(3)]
  for s in product(*rr):
   if any(sum(k in t for t in s)!=t13[i][k] for k in range(3)):continue
   v=rem[:];n=[]
   for j,ss in enumerate(s):
    for k in ss:v[3*j+k]-=1;n.append((F[0][i],F[1][j],F[2][k]))
   dfs(i+1,v,old+n)
 dfs(0,third,[]);return out
def recs(root=False):
 out=[]
 for pp,n in reps(root):
  W=Wg(pp);arr=[subs(W,c) for c in P]
  if all(arr):out.append((pp,n,arr))
 return out

from functools import lru_cache
from math import prod
import time
def allcomps(parts,U):
 cc=[]
 for A,B in parts:
  v=A+B; pairs=[[u for u in v if U[u][0]==i] for i in range(3)]
  o=[]
  for low in product([pairs[0][0]],pairs[1],pairs[2]):
   plus=frozenset(low); minus=frozenset(v)-plus
   mono=plus==frozenset(A) or plus==frozenset(B)
   h=tuple(sorted(plus));k=tuple(sorted(minus));o.append((mono,tuple(sorted((h,k)))))
  cc.append(o)
 return cc
def preparow(W,U,words):
 seen=[0]*27;conf=[]
 S=[frozenset(w) for w in words];M=[sum(1<<x for x in w) for w in words]
 for k,w in enumerate(words):
  for j in w:seen[j]|=1<<k
 for w in M:conf.append(sum(1<<j for j,b in enumerate(M) if (w&b).bit_count()>=2))
 return seen,conf,[next(i for i in w if i//9 and (i//3)%3) for w in words], [[2-int(i in u)-len(W[i]&set(u)) for i in range(27)] for u in U]
def row2(t,free,V,dc):
 seen,conf,_,_=dc; rr=[i for i in range(27) if t[i]];avail=free
 for i,v in enumerate(t):
  if v<0:return ()
  if not v:avail&=~seen[i]
 def dfs(t,free,sz,chosen):
  if sz==8:
   if not any(t): yield chosen
   return
  sc=99;j=-1
  for i in rr:
   if not t[i]: continue
   d=(free&seen[i]).bit_count()-t[i]
   if d<0:return
   if d<sc:sc=d;j=i
  if j<0:return
  c=free&seen[j];br=free
  while c:
   m=c&-c;c-=m;br-=m;p=m.bit_length()-1;rt=t.copy();nf=br&~conf[p]
   for i in V[p]:
    rt[i]-=1
    if not rt[i]:nf&=~seen[i]
   yield from dfs(rt,nf,sz+1,chosen|m)
 return tuple(dfs(t,avail,0,0))
def feasible(W,U,V,fs,mono,D,memo,solutions=False):
 same={u:tuple(sorted((set(f)-{u})|{v for d in fs for v in d if v!=u and U[u][0]==U[v][0]})) for f in fs for u in f}
 rows=[]
 for x,nb in same.items():
  f=next(f for f in fs if x in f)
  key=(x,nb,f if mono else ())
  if key not in memo:
   t=D[3][x].copy()
   for j in nb:
    for p in U[j]:t[p]-=1
   all48=(1<<48)-1
   if mono:
    blocked={i for j in f if j!=x for i in U[j][1:]}
    for v,z in enumerate(D[2]):
     if z in blocked:all48^=1<<v
   memo[key]=row2(t,all48,V,D)
  al=memo[key]
  if not al:return False
  rows.append((x,al))
 rows.sort(key=lambda p:len(p[1]))
 if solutions:return rows
 def cover(k,used):
  if k==6:return True
  return any(cover(k+1,used|m) for m in rows[k][1] if not used&m)
 return cover(0,0)


def sing(A,B):
 def ways(V,ofs):
  return [tuple(i+ofs for i in s) for s in combinations(range(12),3) if all(len({V[i][j] for i in s})==3 for j in (1,2))]
 U=A+B
 for a,b in product(ways(A,0),ways(B,12)):
  if any(sum(U[x][0]==c for x in a+b)!=2 for c in range(3)):continue
  for mo,fs in allcomps([(a,b)],U)[0]:yield (sum(1<<x for x in a+b),fs)
def pack(xs,i=0,m=0):
 if i==len(xs):return 0
 n=xs[i];return max(pack(xs,i+1,m),1+pack(xs,i+1,m|n) if not m&n else 0)
def packing(xs):
 best=0
 def dfs(xs,r):
  nonlocal best
  if r>best:best=r
  if r+len(xs)<=best or best==4:return
  for i,m in enumerate(xs):
   dfs([n for n in xs[i+1:] if not m&n],r+1)
 dfs(xs,0);return best
def main():
 t0=time.time();total=Counter();att=Counter();masks=[]
 for pp,orb,ar in recs(True):
  E=Counter();attempt=Counter();W=Wg(pp)
  for A,B in product(*ar[:2]):
   U=A+B;lst=list(sing(A,B))
   for ss in product(*ar[2:]):
    V=sum(ss,());D=preparow(W,U,V); memo={};ok=set()
    for m,fs in lst:
     if m in ok:continue
     if feasible(W,U,V,fs,False,D,memo):ok.add(m)
    E[packing(list(ok))]+=1;attempt[len(ok)]+=1
  total.update(E);att.update(attempt);print(pp,E,attempt,'sec',round(time.time()-t0,1),flush=True)
 print('TOTAL',total,att,flush=True)
main()
```

### `sector_replay.py`

```python
from itertools import permutations,product,combinations
from collections import Counter
P=list(permutations(range(3)));I=P.index((0,1,2));cp=[[P.index(tuple(p[q[k]] for k in range(3))) for q in P] for p in P];inv=[r.index(0) for r in cp]
def mult(*a):
 z=0
 for t in a:z=cp[z][t]
 return z
def orbit(pp,root=False):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];gs=[g,[[inv[g[j][i]] for j in range(3)] for i in range(3)]];o=set()
 for a,b,h,t in product(P,P,range(6),gs):
  if root and (a[0] or b[0]):continue
  o.add(tuple(mult(h,inv[t[a[0]][b[j]]],t[a[i]][b[j]],inv[t[a[i]][b[0]]],t[a[0]][b[0]],inv[h]) for i in (1,2) for j in (1,2)))
 return o
def reps(root=False):
 seen=set();out=[]
 for pp in product(range(6),repeat=4):
  if pp in seen:continue
  o=orbit(pp,root);seen|=o;out.append((pp,len(o)))
 return out
def Wg(pp):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];W=[set() for _ in range(27)];key=lambda i,j,t:9*i+3*j+t
 for i,j,t in product(range(3),repeat=3):
  a=key(i,j,t)
  for l in range(3):
   if l!=t:W[a].add(key(i,j,l))
   if l!=j:W[a].add(key(i,l,t))
   if l!=i:W[a].add(key(l,j,P[g[l][j]].index(P[g[i][j]][t])))
 return W
def subs(W,cols):
 F=[[9*i+3*j+t for t in range(3)] for i,j in enumerate(cols)]
 L=[[[2-len(W[x]&W[y]) for y in b] for x in a] for a,b in combinations(F,2)]
 t12,t13,t23=L;third=sum(t23,[]);out=[]
 def dfs(i,rem,old):
  if i==3:
   if not any(rem):out.append(tuple(old))
   return
  rr=[[p for p in combinations(range(3),t12[i][j]) if all(rem[3*j+k] for k in p)] for j in range(3)]
  for s in product(*rr):
   if any(sum(k in t for t in s)!=t13[i][k] for k in range(3)):continue
   v=rem[:];n=[]
   for j,ss in enumerate(s):
    for k in ss:v[3*j+k]-=1;n.append((F[0][i],F[1][j],F[2][k]))
   dfs(i+1,v,old+n)
 dfs(0,third,[]);return out
def recs(root=False):
 out=[]
 for pp,n in reps(root):
  W=Wg(pp);arr=[subs(W,c) for c in P]
  if all(arr):out.append((pp,n,arr))
 return out

from functools import lru_cache
from time import monotonic
def vertex(p):return divmod(p,3) # cell index and label
def groupV(v):
 j=next(x for x in v if x//9==0)
 k=next(x for x in v if x%9<3)
 t=next(x for x in v if x!=j and x!=k)
 return j//3-1,k//9-1,(j%3,k%3,t%3)
def potential(U):
 G=[]
 for a in combinations(range(12),3):
  if any(len({U[v][d] for v in a})<3 for d in (1,2)):continue
  for b in combinations(range(12,24),3):
   if any(len({U[v][d] for v in b})<3 for d in (1,2)):continue
   six=a+b;matches=[tuple(x for x in six if U[x][0]==c) for c in range(3)]
   if any(len(z)!=2 for z in matches):continue
   vv=sum(1<<x for x in six)
   for side in product([matches[0][0]],matches[1],matches[2]):
    s=set(side);rs=[]
    for x in six:
     ns=tuple(sorted(y for y in six if x!=y and ((x in s)==(y in s) or U[x][0]==U[y][0])))
     rs.append((x,ns))
    G.append((vv,tuple(rs)))
 return G
def basis(W,U,V,nopair=False):
 groups={(a,b):[] for a in (0,1) for b in (0,1)}; IDs={}
 for idx,v in enumerate(V):
  a,b,w=groupV(v);groups[a,b].append(w); IDs[a,b,w]=1<<idx
 assert all(len(group)==12 for group in groups.values())
 for group in groups.values():
  assert all(sum(w[2]==c for w in group)==4 for c in range(3))
 def sub(a,b):return tuple(x-y for x,y in zip(a,b))
 @lru_cache(None)
 def sectors(a,b,r):
  g=groups[a,b]; options=[tuple(combinations([w for w in g if w[2]==c],r[c])) for c in range(3)]
  out={}
  for z in product(*options):
   val=sum(z,())
   if not nopair and any(sum(a==b for a,b in zip(s,t))>=2 for s,t in combinations(val,2)):continue
   signature=(tuple(sum(v[0]==j for v in val) for j in range(3)),tuple(sum(v[1]==j for v in val) for j in range(3)))
   out.setdefault(signature,[]).append(sum(IDs[a,b,w] for w in val))
  return out
 @lru_cache(None)
 def rows(x,ns):
  word=U[x]
  t=tuple(2-int(i in word)-len(W[i].intersection(word))-sum(i in U[y] for y in ns) for i in range(27))
  if min(t)<0 or t[:3]!=(0,0,0) or sum(t)!=24:return False
  j=[t[3:6],t[6:9]];k=[t[9:12],t[18:21]];d={}
  for a,b in groups:
   c=(2-b)*9+(2-a)*3
   d[a,b]=sectors(a,b,t[c:c+3])
   if not d[a,b]:return False
  found=[]
  for u,v in d[0,0]:
   for u1,v1 in d[0,1]:
    if sub(j[0],u)!=u1:continue
    for u2,v2 in d[1,0]:
     if sub(k[0],v)!=v2:continue
     fs=(sub(j[1],u2),sub(k[1],v1))
     if fs in d[1,1]:found.extend(x|y|z|w for x,y,z,w in product(d[0,0][u,v],d[0,1][u1,v1],d[1,0][u2,v2],d[1,1][fs]))
  return tuple(found)
 return rows
def assign(R,pairs):
 choices=[]
 for x,ns in pairs:
  mm=R(x,ns)
  if not mm:return False
  choices.append(mm)
 def search(choices):
  if not choices:return True
  choices.sort(key=len)
  for m in choices[0]:
   t=[tuple(v for v in r if not v&m) for r in choices[1:]]
   if all(t) and search(t):return True
  return False
 return search(choices)
def pack(s):
 best=0
 def rec(t,n):
  nonlocal best
  best=max(best,n)
  if len(t)+n<=best:return
  for i,k in enumerate(t):rec([l for l in t[i+1:] if not k&l],n+1)
 rec(list(s),0);return best
def main(nopair=False,which=None):
 T=Counter();tm=monotonic()
 for ip,(pp,sz,ar) in enumerate(recs(True)):
  if which is not None and ip not in which:continue
  hist=Counter();W=Wg(pp)
  for A,B in product(*ar[:2]):
   U=A+B; pr=potential(U)
   for rem in product(*ar[2:]):
    R=basis(W,U,sum(rem,()),nopair);good=set()
    for group,pairs in pr:
     if group not in good and assign(R,pairs):good.add(group)
    hist[pack(good)]+=1
  T.update(hist);print(pp,dict(sorted(hist.items())),round(monotonic()-tm,2),flush=True)
 print('aggregate',dict(sorted(T.items())),flush=True)
if __name__=='__main__':
 import sys;main('--loose' in sys.argv)
```

## Cross-prism compatibility strengthens the generic corner bound from five grids to three

Keep each feasible single-prism six-way disjoint cover, not just whether one exists. Write H_x⊂V for the eight sites assigned to a prism site x. If x and y lie in disjoint complete candidate prism components, they are nonadjacent and share no U neighbor. Hence the compulsory identity is
    |H_x∩H_y| = 2 − |s_x∩s_y|.
Apply this identity to all 36 cross pairs of the two six-site components, allowing all four orientations and all their six-row exact covers. Exactly 395 of the 1,380 banks had a disjoint pair of independently admissible six-site sets at the preceding stage (394 with packing two and one with packing three). Not one has a cross-compatible pair of covers. The 55 banks with no single admissible extra component remain; 1,325 have an independently admissible single component (not a full graph). Therefore, **each cell triangle of every induced twisted 27-site chart in a 99-graph is in at most THREE complete grids**, its row and column and at most one other. No global h or saturation assumption. The chart row and column contribute two separate components to the first shell; every other complete grid through the cell contributes one further component. The script ending in cross-prisms.py runs exact integer membership tests, and its final histogram is {0:55,1:1325}. A control dropping six-row partitions but keeping all individual integer rows permits four independently admissible extras in 310 marked banks; it does not prove these fulfill the required partitions. Separately, both the sector exact-cover replay and a bitset backtracking replay agreed on the complete pre-cross histogram 55/930/394/1/0 and every one of the 16 representative-level histograms.

### `cross_prisms.py`

```python
from itertools import permutations,product,combinations
from collections import Counter
P=list(permutations(range(3)));I=P.index((0,1,2));cp=[[P.index(tuple(p[q[k]] for k in range(3))) for q in P] for p in P];inv=[r.index(0) for r in cp]
def mult(*a):
 z=0
 for t in a:z=cp[z][t]
 return z
def orbit(pp,root=False):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];gs=[g,[[inv[g[j][i]] for j in range(3)] for i in range(3)]];o=set()
 for a,b,h,t in product(P,P,range(6),gs):
  if root and (a[0] or b[0]):continue
  o.add(tuple(mult(h,inv[t[a[0]][b[j]]],t[a[i]][b[j]],inv[t[a[i]][b[0]]],t[a[0]][b[0]],inv[h]) for i in (1,2) for j in (1,2)))
 return o
def reps(root=False):
 seen=set();out=[]
 for pp in product(range(6),repeat=4):
  if pp in seen:continue
  o=orbit(pp,root);seen|=o;out.append((pp,len(o)))
 return out
def Wg(pp):
 g=[[0,0,0],[0,pp[0],pp[1]],[0,pp[2],pp[3]]];W=[set() for _ in range(27)];key=lambda i,j,t:9*i+3*j+t
 for i,j,t in product(range(3),repeat=3):
  a=key(i,j,t)
  for l in range(3):
   if l!=t:W[a].add(key(i,j,l))
   if l!=j:W[a].add(key(i,l,t))
   if l!=i:W[a].add(key(l,j,P[g[l][j]].index(P[g[i][j]][t])))
 return W
def subs(W,cols):
 F=[[9*i+3*j+t for t in range(3)] for i,j in enumerate(cols)]
 L=[[[2-len(W[x]&W[y]) for y in b] for x in a] for a,b in combinations(F,2)]
 t12,t13,t23=L;third=sum(t23,[]);out=[]
 def dfs(i,rem,old):
  if i==3:
   if not any(rem):out.append(tuple(old))
   return
  rr=[[p for p in combinations(range(3),t12[i][j]) if all(rem[3*j+k] for k in p)] for j in range(3)]
  for s in product(*rr):
   if any(sum(k in t for t in s)!=t13[i][k] for k in range(3)):continue
   v=rem[:];n=[]
   for j,ss in enumerate(s):
    for k in ss:v[3*j+k]-=1;n.append((F[0][i],F[1][j],F[2][k]))
   dfs(i+1,v,old+n)
 dfs(0,third,[]);return out
def recs(root=False):
 out=[]
 for pp,n in reps(root):
  W=Wg(pp);arr=[subs(W,c) for c in P]
  if all(arr):out.append((pp,n,arr))
 return out

from functools import lru_cache
from time import monotonic
def vertex(p):return divmod(p,3) # cell index and label
def groupV(v):
 j=next(x for x in v if x//9==0)
 k=next(x for x in v if x%9<3)
 t=next(x for x in v if x!=j and x!=k)
 return j//3-1,k//9-1,(j%3,k%3,t%3)
def potential(U):
 G=[]
 for a in combinations(range(12),3):
  if any(len({U[v][d] for v in a})<3 for d in (1,2)):continue
  for b in combinations(range(12,24),3):
   if any(len({U[v][d] for v in b})<3 for d in (1,2)):continue
   six=a+b;matches=[tuple(x for x in six if U[x][0]==c) for c in range(3)]
   if any(len(z)!=2 for z in matches):continue
   vv=sum(1<<x for x in six)
   for side in product([matches[0][0]],matches[1],matches[2]):
    s=set(side);rs=[]
    for x in six:
     ns=tuple(sorted(y for y in six if x!=y and ((x in s)==(y in s) or U[x][0]==U[y][0])))
     rs.append((x,ns))
    G.append((vv,tuple(rs)))
 return G
def basis(W,U,V,nopair=False):
 groups={(a,b):[] for a in (0,1) for b in (0,1)}; IDs={}
 for idx,v in enumerate(V):
  a,b,w=groupV(v);groups[a,b].append(w); IDs[a,b,w]=1<<idx
 assert all(len(group)==12 for group in groups.values())
 for group in groups.values():
  assert all(sum(w[2]==c for w in group)==4 for c in range(3))
 def sub(a,b):return tuple(x-y for x,y in zip(a,b))
 @lru_cache(None)
 def sectors(a,b,r):
  g=groups[a,b]; options=[tuple(combinations([w for w in g if w[2]==c],r[c])) for c in range(3)]
  out={}
  for z in product(*options):
   val=sum(z,())
   if not nopair and any(sum(a==b for a,b in zip(s,t))>=2 for s,t in combinations(val,2)):continue
   signature=(tuple(sum(v[0]==j for v in val) for j in range(3)),tuple(sum(v[1]==j for v in val) for j in range(3)))
   out.setdefault(signature,[]).append(sum(IDs[a,b,w] for w in val))
  return out
 @lru_cache(None)
 def rows(x,ns):
  word=U[x]
  t=tuple(2-int(i in word)-len(W[i].intersection(word))-sum(i in U[y] for y in ns) for i in range(27))
  if min(t)<0 or t[:3]!=(0,0,0) or sum(t)!=24:return False
  j=[t[3:6],t[6:9]];k=[t[9:12],t[18:21]];d={}
  for a,b in groups:
   c=(2-b)*9+(2-a)*3
   d[a,b]=sectors(a,b,t[c:c+3])
   if not d[a,b]:return False
  found=[]
  for u,v in d[0,0]:
   for u1,v1 in d[0,1]:
    if sub(j[0],u)!=u1:continue
    for u2,v2 in d[1,0]:
     if sub(k[0],v)!=v2:continue
     fs=(sub(j[1],u2),sub(k[1],v1))
     if fs in d[1,1]:found.extend(x|y|z|w for x,y,z,w in product(d[0,0][u,v],d[0,1][u1,v1],d[1,0][u2,v2],d[1,1][fs]))
  return tuple(found)
 return rows
def assign(R,pairs):
 choices=[]
 for x,ns in pairs:
  mm=R(x,ns)
  if not mm:return False
  choices.append(mm)
 def search(choices):
  if not choices:return True
  choices.sort(key=len)
  for m in choices[0]:
   t=[tuple(v for v in r if not v&m) for r in choices[1:]]
   if all(t) and search(t):return True
  return False
 return search(choices)
def pack(s):
 best=0
 def rec(t,n):
  nonlocal best
  best=max(best,n)
  if len(t)+n<=best:return
  for i,k in enumerate(t):rec([l for l in t[i+1:] if not k&l],n+1)
 rec(list(s),0);return best

def assignments(R,pairs):
 choices=[]
 for x,p in pairs:
  mm=R(x,p)
  if not mm:return
  choices.append((x,mm))
 def rec(li,o):
  if not li:
   yield tuple(sorted(o));return
  li.sort(key=lambda p:len(p[1]));x,ms=li[0]
  for m in ms:
   others=[(v,tuple(a for a in et if not a&m)) for v,et in li[1:]]
   if all(f for _,f in others):yield from rec(others,o+[(x,m)])
 yield from rec(choices,[])
def extended(which=None,minimum=2):
 T=Counter();tm=monotonic()
 for ip,(pp,sz,ar) in enumerate(recs(True)):
  if which is not None and ip not in which:continue
  hist=Counter();W=Wg(pp)
  for ij,(A,B) in enumerate(product(*ar[:2])):
   U=A+B; pr=potential(U);Uset=[frozenset(q) for q in U]
   for iz,rem in enumerate(product(*ar[2:])):
    V=sum(rem,());R=basis(W,U,V,False); good={};maybe={}
    for gr,pa in pr:
     if gr not in good:
      if assign(R,pa):good[gr]=1
    v=pack(good)
    if v<minimum:
     hist[v]+=1;continue
    blockpairs=[(x,y) for x,y in combinations(good,2) if not x&y];need={z for t in blockpairs for z in t};al={}
    for gr,pa in pr:
     if gr in need:al.setdefault(gr,[]).extend(assignments(R,pa))
    def compatible(x,y):
     return all((m&n).bit_count()==2-len(Uset[i]&Uset[j]) for i,m in x for j,n in y)
    links={}
    for x,y in blockpairs:
     ed=[(i,j) for i,q in enumerate(al[x]) for j,r in enumerate(al[y]) if compatible(q,r)]
     if ed:links[x,y]=set(ed)
    q=1+bool(links)
    if v>=3 and links:
     for x,y,z in combinations(good,3):
      if (x,y) not in links or (y,z) not in links or (x,z) not in links:continue
      if any((i,j) in links[x,y] and (i,k) in links[x,z] and (j,k) in links[y,z] for i in range(len(al[x])) for j in range(len(al[y])) for k in range(len(al[z]))):q=3;break
    hist[q]+=1
    if v>=3 or q>=2:print('S',pp,ij,iz,v,q,len(links),[(m,len(rr)) for m,rr in al.items()],flush=True)
  T.update(hist);print('case',pp,hist,round(monotonic()-tm,2),flush=True)
 print('TOTAL',T,flush=True)

if __name__=="__main__":extended()
```
