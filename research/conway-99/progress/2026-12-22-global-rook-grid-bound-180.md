# At most 180 complete 3×3 rook grids in the whole graph

This is rank-independent and needs no absence of a marking. Use the Python 3 standard-library replay below, no external input, solver or tolerance. A complete grid means an induced 3×3 rook graph.

Let g_T count grids through a triangle T; p_T counts disjoint triangles joined to it by three matching edges. Each outside site sees at most one point of T. There are three decks of 12 neighbors, each internally a matching; the three inter-deck graphs are also perfect matchings by the nonedge common-neighbor condition. A grid containing T consumes two matched sites in each deck and has two other parallel rows. All six sites form a prism component in these 36 seats: each site has exactly three neighbors within the 36. Different grids through T have disjoint components, since their three pairs of deck mates determine one another through the inter-deck matchings. In particular g_T≤6 and p_T≥2g_T. If five components are grids, the remaining 2+2+2 sites similarly have internal and interdeck matchings. Either the two transverse triple rows close (sixth grid), or a length-six cycle across the decks with the three diametral mate edges gives K3,3, violating the nonedge bound of two. Thus g_T is 0,1,2,3,4 or 6.

**Unique six-grid root.** If g_T=6, the 39 known points are T and six disjoint prism components, one attached by each vertex to its T deck root. Every far site meets each component once: a nine-site induced grid saturates its internal common-neighbor requirements, so each of the 90 outside sites meets it exactly once by the 90 crossing edges. Every far point meets each T deck twice, by its two common neighbors with the root. Its six labeled prism seats are therefore a word of length six, each chosen from three deck colors × two row signs, each deck occurring twice. There are exactly 5760 possible words. Every far point has six near neighbors, mutually nonadjacent, in different prism components. Its six near-far edges belong to six different triangles, so its remaining seventh triangle lies wholly in the far set. The 60 far sites partition into 20 disjoint triangles F.

Every F hits three **distinct** symbols of each component, since a near site cannot touch two adjacent far sites already in F. Their possible shapes under independent sign swap per component and simultaneous deck permutation: monochrome row (a); both row signs with deck counts (1,1,1); both signs with deck counts a permutation of (2,1,0) (b). Here a,b count components of the specified shapes. Across the entire F, each deck is used six times.

**Small projected norm.** Use 9 times the triangle-kernel scaling of the precursor prism note, i.e. the point Gram matrix Q=27I−9A+J; it is 63 times the projector onto the −4 space. For the sum of the three point vectors in F, its self inner product is 36 and its cross entries to the 39 anchors are 3−9·(number of F neighbors). Remove its orthogonal projection onto their span. The squared residual is

    297/20 − 18a/5 − 6b/5.

To verify the formula, split each near six-space into components constant, row-sign, deck contrasts, and their products. The constant subspace together with T gives a fixed contribution 9/4 (alternatively multiply Q by a vector 1/4 on T and zero near: the constant cross values are 3 on T and −3/2 near, so the pairing is 9/4). After removing the within-component mean, the six-vector of zero/one F contacts has squared norm 3/2. Its squared row-sign component is (3−2j)²/6 for j in one row, and its deck-contrast component is Σ(d_t−1)²/2 from counts d_t. The remaining interaction component supplies the balance. The inverse Gram coefficients on these three subspaces are respectively 1/18, 1/27, and 1/45: the prism adjacency eigenvalues are 1,0,−2. The deck-contrast vectors aggregated across all six components do not couple to T, since each deck is used six times. Multiply by 81 for the actual cross vector. In a balanced mixed block the contribution is 63/20; switching to a monochrome block adds 18/5, switching to an imbalanced block adds 6/5. Thus 36−9/4−6·63/20=297/20 as stated.

Hence a≤4. If a=4 then b=0, and exactly two mixed blocks each single out one minority deck. Up to permuting the two mixed blocks, the four monochrome blocks, row signs inside any component and the global deck colors, the two singled-out decks coincide or differ. The replay treats both separately. The residual F norm is 9/20, each individual far word's residual point norm is 273/20 (one exact 31×31 solve suffices because the near anchor symmetry is transitive on the words). Cauchy applied to the two residuals leaves 3420 or 3600 word/type columns. A type is in F, adjacent to F, or neither; its required total inner product is respectively 12, −6 or 3. For membership the word must also use only one of the three F symbols in every block. All Gram solves and filters in the replay use exact fractions.

Physical row lower certificates use 60 far sites, 3 in F and 18 outside F adjacent to F (the other 18 of its 36 neighbors are in the six prisms). Each near seat i has exactly ten far neighbors and exactly h_i=0 or 1 neighbors in F as prescribed. The number of its far neighbors which are adjacent to F but not in F is 6−3h_i−|N(i)∩H|, with H the marked 18 near seats; this follows from A²1_F=12·1_F−A1_F+6·1. For each pair i,j of near seats the remaining common-neighbor count is 2−A_ij−|N(i)∩N(j)∩anchors|. The integer multipliers are pooled only over permutations fixing the marked block pattern. For every permissible column their sum is ≥0; mandatory right sides are −24 and −96. This is an exact contradiction in both cases. Consequently **every far triangle of a six-grid root has a≤3**.

**Global inventory.** For each of its twelve near row triangles U, every prism partner other than T or its paired fellow row must be an all-far triangle F with all its symbols in U in that block. A possible partner chooses one neighbor on each site of U. Old candidates are its three T correspondents and the three fellow-row sites; they have no edges to the far-neighbor pool of far neighbors of the other U sites (far sites see no T and touch at most one site of this grid). The remaining partners are thus exactly the far triangles with the monochrome condition. Summing gives Σ_{U parallel to T}p_U=24+Σ_F a_F≤84 (the far neighbors of the three U sites constitute 30 sites; the no-mixing argument is per site). The uniform graph of parallel lines in full grids has degree 2g_U, with no repeated neighbor. Thus for each T with g_T=6, the sum of deficits 12−p_U over its twelve neighbors is ≥60. Writing h for the number of such T, and double counting with p_U≥2g_U, obtains

    15h ≤ Σ_{g_U≤4}g_U(6−g_U).

For d=Σ_{g_U≤4}(4−g_U), the right side is at most 8(231−h)+d. Hence 23h≤1848+d, and 6G=924+2h−d≤924+3696/23, proving G≤180. No claim that a six-grid root is itself impossible.

Finally, from the independently established rank-free trichotomy, each non-grid prism has at most one completed side. Each full grid owns six prisms and nine squares, and a prism lies in at most one full grid (the three matching-edge caps fix its third row). If P is the number of all prisms, the count of doubly completed squares is at most (P+12G)/2, hence at most 1655 using P≤1151. On the low-angle alternative of the last rank38 seven face only, at most 1655 squares can reach 45 fields, the rest at most 44. Together with ≥5922 distinct unoriented true020 lines carrying 15 or ≥16 squares, this forces **at least 1621 minimum lines**. This is not an exclusion of that alternative or the whole branch.

Independent replay on 2026-12-22: both integer certificates passed (3,420 and 3,600 columns; mandatory RHS −24, −96), as did all three final bounds. For reproduction, place the code block in `conway-grid180.py` and run `python3 conway-grid180.py`.

```python
"""Python 3 standard library. No solver and no floating point."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
from collections import Counter
cert=[[(('all',), 4), (('deg', 3), -4), (('inner', 3), -2), (('adj', 3), 4), (('deg', 4), -4), (('inner', 4), -4), (('adj', 4), -4), (('deg', 5), -4), (('inner', 5), -2), (('adj', 5), 4), (('deg', 6), -4), (('inner', 6), -4), (('adj', 6), -4), (('deg', 27), -4), (('inner', 27), -4), (('adj', 27), -4), (('deg', 28), -4), (('inner', 28), -4), (('adj', 28), 4), (('deg', 29), -4), (('inner', 29), 4), (('adj', 29), -4), (('deg', 30), 4), (('inner', 30), -4), (('adj', 30), 4), (('F',), 4), (('NF',), 4), (('pair', 3, 4), -4), (('pair', 3, 5), -4), (('pair', 4, 5), -4), (('pair', 3, 6), -4), (('pair', 4, 6), -4), (('pair', 5, 6), -4), (('pair', 5, 7), -4), (('pair', 5, 8), -4), (('pair', 6, 8), -4), (('pair', 3, 9), -4), (('pair', 3, 10), -4), (('pair', 3, 11), 2), (('pair', 4, 11), 2), (('pair', 4, 12), 4), (('pair', 5, 11), -4), (('pair', 5, 12), -4), (('pair', 5, 13), 4), (('pair', 5, 14), 2), (('pair', 6, 14), 4), (('pair', 3, 27), 1), (('pair', 4, 27), 1), (('pair', 5, 27), 2), (('pair', 6, 27), 4), (('pair', 3, 28), 4), (('pair', 5, 28), 3), (('pair', 6, 28), 1), (('pair', 27, 28), -4), (('pair', 3, 29), 4), (('pair', 4, 29), 4), (('pair', 5, 29), -3), (('pair', 6, 29), 1), (('pair', 5, 31), 1), (('pair', 6, 31), 3), (('pair', 27, 29), -4), (('pair', 28, 29), -4), (('pair', 3, 30), 4), (('pair', 5, 30), -4), (('pair', 6, 30), -4), (('pair', 6, 32), -2), (('pair', 27, 30), -4), (('pair', 28, 30), -4), (('pair', 29, 30), -4), (('pair', 29, 31), -4), (('pair', 29, 32), -4), (('pair', 30, 32), -4), (('pair', 27, 33), -4), (('pair', 27, 34), -4), (('pair', 27, 35), -4), (('pair', 27, 36), -1), (('pair', 28, 35), -2), (('pair', 28, 36), -3), (('pair', 29, 35), -4), (('pair', 29, 36), -2), (('pair', 29, 37), -4), (('pair', 29, 38), -2), (('pair', 30, 36), -4), (('pair', 30, 38), -4)],
[(('all',), -24), (('deg', 3), 24), (('inner', 3), 24), (('adj', 3), 24), (('deg', 4), 8), (('inner', 4), -24), (('adj', 4), -24), (('deg', 7), 24), (('inner', 7), 24), (('adj', 7), 24), (('deg', 8), 24), (('inner', 8), -24), (('adj', 8), -24), (('deg', 27), -24), (('inner', 27), -24), (('adj', 27), 24), (('deg', 28), -24), (('inner', 28), -24), (('adj', 28), -24), (('deg', 29), 18), (('inner', 29), -24), (('adj', 29), -24), (('deg', 30), 24), (('inner', 30), -24), (('adj', 30), 24), (('deg', 31), -24), (('inner', 31), -24), (('adj', 31), -24), (('deg', 32), -24), (('inner', 32), -24), (('adj', 32), 24), (('F',), -24), (('NF',), 24), (('pair', 3, 4), -24), (('pair', 3, 5), -24), (('pair', 3, 6), -24), (('pair', 4, 6), -24), (('pair', 3, 7), -24), (('pair', 4, 7), -24), (('pair', 3, 8), -24), (('pair', 4, 8), -24), (('pair', 7, 8), -24), (('pair', 3, 9), 24), (('pair', 3, 10), 12), (('pair', 3, 11), 24), (('pair', 3, 12), 12), (('pair', 3, 13), 10), (('pair', 3, 14), -5), (('pair', 4, 10), 24), (('pair', 4, 12), 24), (('pair', 4, 13), 15), (('pair', 4, 14), 24), (('pair', 7, 13), 20), (('pair', 7, 14), 2), (('pair', 8, 14), 8), (('pair', 3, 27), 24), (('pair', 3, 35), 6), (('pair', 7, 27), -24), (('pair', 8, 27), -24), (('pair', 3, 36), -6), (('pair', 4, 36), 12), (('pair', 7, 28), -24), (('pair', 27, 28), -24), (('pair', 3, 29), -24), (('pair', 4, 29), -24), (('pair', 3, 33), -24), (('pair', 4, 33), -6), (('pair', 7, 29), -24), (('pair', 27, 29), -24), (('pair', 28, 29), -24), (('pair', 4, 30), -24), (('pair', 3, 34), -18), (('pair', 4, 34), -24), (('pair', 7, 30), -24), (('pair', 8, 30), -24), (('pair', 27, 30), -24), (('pair', 28, 30), -24), (('pair', 29, 30), -24), (('pair', 3, 31), -24), (('pair', 4, 31), -7), (('pair', 3, 37), -18), (('pair', 4, 37), 17), (('pair', 7, 31), -24), (('pair', 8, 31), -3), (('pair', 27, 31), -24), (('pair', 28, 31), -24), (('pair', 29, 31), -24), (('pair', 30, 31), -24), (('pair', 3, 32), -17), (('pair', 4, 32), -24), (('pair', 3, 38), -11), (('pair', 7, 32), -21), (('pair', 8, 32), -24), (('pair', 27, 32), -24), (('pair', 28, 32), -24), (('pair', 29, 32), -24), (('pair', 30, 32), -24), (('pair', 31, 32), -24), (('pair', 27, 33), 6), (('pair', 28, 33), -18), (('pair', 29, 33), -24), (('pair', 29, 34), -12), (('pair', 29, 37), -12), (('pair', 29, 38), 12), (('pair', 27, 34), -24), (('pair', 28, 34), -24), (('pair', 30, 34), -24), (('pair', 30, 37), -24), (('pair', 30, 38), -24), (('pair', 27, 35), -24), (('pair', 27, 36), -12), (('pair', 27, 37), -24), (('pair', 27, 38), -24), (('pair', 28, 36), -24), (('pair', 28, 37), -24), (('pair', 31, 37), -24), (('pair', 31, 38), -4), (('pair', 32, 38), -8)]]
ids=range(39);A=[set() for i in ids]
def ed(i,j):A[i].add(j);A[j].add(i)
def vx(i,a,z):return 3+6*i+2*a+z
for i,j in combinations(range(3),2):ed(i,j)
for k in range(6):
 for a,z in product(range(3),range(2)):
  ed(a,vx(k,a,z));ed(vx(k,a,z),vx(k,a,1-z))
  for b in range(a):ed(vx(k,a,z),vx(k,b,z))
Q=[[F(1+27*(i==j)-9*(j in A[i]))for j in ids]for i in ids]
U=[r[:]for r in Q]; ix=[]
for i in ids:
 if not U[i][i]:
  assert all(not r[i] for r in U[i:]);continue
 assert U[i][i]>0;ix.append(i);p=U[i][i]
 for j in range(i+1,39):
  d=U[j][i]/p;U[j]=[x-d*y for x,y in zip(U[j],U[i])]
def solve(rhs):
 m=[[Q[i][j]for j in ix]+[F(rhs[i])]for i in ix];n=len(ix)
 for i in range(n):
  p=m[i][i];assert p
  m[i]=[v/p for v in m[i]]
  for j in range(n):
   if j==i:continue
   d=m[j][i];m[j]=[x-d*y for x,y in zip(m[j],m[i])]
 p=[F(0)]*39
 for i,r in zip(ix,m):p[i]=r[-1]
 assert all(sum(x*y for x,y in zip(r,p))==b for r,b in zip(Q,rhs));return p
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
base=(0,0,1,1,2,2)
words=[tuple(vx(i,k,s)for i,(k,s)in enumerate(zip(l,sg)))for l in sorted(set(permutations(base)))for sg in product((0,1),repeat=6)]
assert len(words)==5760 and len(ix)==31
bb=[1-9*(i in words[0])for i in ids];ny=28-dot(bb,solve(bb));assert ny==F(273,20)
ps=list(combinations(range(3,39),2))
def proto(oo):
 H={vx(i,k,int(k==oo[i])) for i in range(6)for k in range(3)};rhs=[3-9*(i in H)for i in ids]
 v=solve(rhs);nf=36-dot(v,rhs)
 return H,v,nf
# Pure, balanced split and unbalanced split exhaust the three types of three occupied distinct symbols in a block.
# For all patterns with each wing total six, the Schur expression is affine in type counts.
# Check that directly, without floating point, via the linear solution below or the separate proof in README.
for no,odd in enumerate([(0,0),(0,1)]):
 H,vc,nf=proto([None,None,None,None]+list(odd));assert nf==F(9,20)
 grp=[]
 for pm in permutations(range(3)):
  for pp0 in permutations(range(4)):
   for pp1 in permutations((4,5)):
    pp=pp0+pp1
    if any(odd[pp[i]-4]!=pm[odd[i-4]]for i in (4,5)):continue
    grp.append([pm[j]if j<3 else vx(pp[(j-3)//6],pm[(j-3)%6//2],(j-3)%2)for j in ids])
 def canon(k):return min((k[0],*sorted(u[i] for i in k[1:]))for u in grp) if len(k)>1 else k
 raw=dict(cert[no]);types=[('all',),('F',),('NF',)]+[(t,i)for i in range(3,39)for t in ('deg','inner','adj')]+[('pair',i,j)for i,j in ps]
 W={k:raw.get(canon(k),0)for k in types};rhs=60*W['all',]+3*W['F',]+18*W['NF',]
 for i in range(3,39):
  rhs+=10*W['deg',i]+(i in H)*W['inner',i]+(6-3*(i in H)-len(A[i]&H))*W['adj',i]
 for i,j in ps:rhs+=(2-(j in A[i])-len(A[i]&A[j]))*W['pair',i,j]
 assert rhs==[-24,-96][no]
 stats=Counter(); low=100000;ss=sum(vc)
 for w in words:
  pred=ss-9*sum(vc[i]for i in w)
  for val in (12,-6,3):
   if (val-pred)**2>ny*nf or (val==12 and not set(w)<=H):continue
   stats[val]+=1
   amt=W['all',]+(W['F',]if val==12 else W['NF',]if val==-6 else 0)
   for i in w:amt+=W['deg',i]+(W['inner',i] if val==12 else W['adj',i] if val==-6 else 0)
   amt+=sum(W['pair',i,j]for i,j in combinations(w,2))
   assert amt>=0;low=min(amt,low)
 assert low==0 and sum(stats.values())==[3420,3600][no]
 print('PASS',odd,dict(stats),'pooled physical lhs ≥',low,'but mandatory rhs',rhs)
print('No all-six grid root has a far triangle with four monochrome prism blocks.')

from math import floor
for i in range(5):assert i*(6-i)<=8+(4-i)
assert floor((924+F(3696,23))/6)==180
assert (1151+12*180)//2==1655
assert 16*5922-44*2079-1655==1621
print('PASS G<=180; D<=1655; low-angle minimum 020 count >=1621')

```
