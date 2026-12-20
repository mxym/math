# The 27-site chart forced by a four-cycle (bounded reduction only)

Research progress, 2026-12-20. Zhang, Yongxian.

**Relation to prior work.** The same 27-site array and its unmarked contact tables already appear in the [unconditional rook-array exclusion](../rook-array-exclusion/README.md), which goes further and rules out every such chart. The enumeration here is a partial independent replay and a rooted variant, not a new exclusion.

Work in a putative SRG(99,14,1,2), at a six-prism root Q with a saturated pair of opposite wing faces in axis i. Use the outside triangle graph of the [ten-face degree estimate](2026-12-20-six-prism-other-face-grid-budget.md). A four-cycle has two alternating matching colors j,k; its four outside triangles, the four faces of j and k, and Q form a 3×3 chart of nine disjoint triples. The chart's six rows and columns of triples are all 3×3 rook grids: across each j pair and its matching color wing face the nine sites give exactly these rows/columns. No additional edges between different rows and columns occur. In particular, the opposite exterior triples have the same twelve contacts on the four remaining axes; the two other exterior triples on the square provide six matched length-two paths in addition. These are already eighteen common neighbors summed over the nine pairs, so the two opposite triples have no edge (the available total would otherwise be less than eighteen). Outside versus root Q, and unmatched distinct faces, have no extra edges by the root decomposition.

Label each triple's three vertices in their row-aligned order. Within column j, use column label g_ij(t), a permutation on three symbols. Row and column relabeling allows g to be identity throughout the first row and first column; the remaining four permutations are unconstrained at this stage. Thus 6^4=1,296 charts with that standardization, not 1,296 isomorphism types. Relabeling whole row/column triples, transposing, and simultaneous conjugation induces the orbit action given in the replay. With the root cell specified the row/column permutations have to fix row 0 and column 0.

Any outside site has exactly one neighbor in each of the three row grids (and in each column grid). Indeed it cannot see any two vertices of a single rook grid: such pairs have all their required common neighbors internally. The nine grid vertices each have ten edges leaving that grid, and there are ninety outsiders, so all receive one. Thus a point's three contacts have one triple per row and per column, a permutation transversal. No triple of contacts occurs twice. For two cells in a permutation transversal the ordered sites x,y therein have no edge, so exactly 2−|N_C(x)∩N_C(y)| of the 72 outside sites see both; the third cell is forced. This prescribes all three pairwise margins of six binary 3×3×3 tensors, one for each of the six permutations. Each tensor has twelve occupied words (18 possible common-neighbor incidences less the 6 through the two other cells for the pair of fibers). Conversely choosing any six of the admissible tensors is precisely a contact matrix satisfying all these pairwise constraints, not a certificate for the existence of any remaining edges. Exact replay uses Python standard library only, normalizes charts and exhausts all binary tensors by backtracking row slices.

| conventions | charts before marginal test | survivors, modulo that convention | admissible full 72×27 contact matrices summed over chosen representatives |
|---|---:|---:|---:|
| geometric chart relabeling, root not retained | 18 | 5 | 484 |
| same action, but root (0,0) is retained | 59 | 16 | 1,380 |

In both conventions 416/1,296 individually labeled charts survive. Distinct admissible matrices in one representative can still be equivalent by residual automorphisms of the chart. There are five unmarked representatives (lexicographic order on S3): (0,1,2,3): 4 banks, (0,1,3,2): 36, (1,2,2,1): 324, (1,2,3,5): 56, (3,4,4,3): 64. Nothing here rules out all such charts, any actual four-cycle, or a 99-graph. The all-identity chart has no contacts admitted and agrees with the external Hamming cube obstruction; nonsplit charts cannot be excluded on that basis alone. In the rooted convention two transversal classes containing the root provide the remaining four six-vertex wing prisms; this extra structure is not used in the table.

## Reproduce

Save as `chart27_margins.py` and run Python 3 with no external packages.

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
if __name__=='__main__':
 from math import prod
 for g in (False,True):
  rs=recs(g); print('root?',g,len(rs),'all reps',len(reps(g)),sum(n for _,n,_ in rs),'models',sum(prod(map(len,a)) for _,n,a in rs),[(pp,n,[len(x) for x in a]) for pp,n,a in rs][:15])
```
