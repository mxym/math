# At most two rectangles per pair of diagonal prisms; a global 132-grid bound

No rank assumption. A physical rectangle is an unoriented four-cycle in the graph H on the 231 host triangles, where adjacency means parallel triangles in a full 3×3 grid. Public prerequisites: research/conway-99/rook-array-exclusion/README.md @8f602146d61684079b5d5f39626fc490ca237c7b excludes the entire nine-triangle rook array; bad-prisms.md in the same directory @4b975b41fe5abcadc470dd9cdd15b71443624bf6 proves that both diagonal prisms of every rectangle have the *same nonstation* true339 witness, with at most three such negative prism components per witness. A further public result, research/conway-99/progress/2026-12-22-native-C339-prism-fibers.md @093e40f0721825986ca6c43761c039c9fdba0bed, shows a one-edge positive triple has at most one negative prism. An induced prism's three cap vertices cannot have two edges (the induced path yields a unit014 with a zero common neighbor to two positives). Hence rectangle-paying prisms have no completed lateral square. The cap triple of a charged prism is exactly the owner's three positives, its owner being −1−D1_prism. Equivalently use the explicit two-bridge marking/inverse in 053505aae1bda3424446d9f2dfa67f98846e88f8.

**Improved inverse.** Fix two negative prism components of a common true339 w, with actual negative rows a,a′ and b,b′ in the respective prisms. In this paragraph an actual triangle name also denotes its centered vector v=√7 E_−1_triangle (norm squared 4). Put W=(w+1/3)/√7, so W=−a−a′=−b−b′. A pair from opposite components has dot +1 (anticomplete); a·a′=b·b′=−2 (matched). A zero triangle c that is a corner of an inverse rectangle touches exactly the selected rows a,b as parallel-grid neighbors; its three partners in the rectangle are determined uniquely as d=−a−c, e=−b−c, f=−a′−e=c+Δ, where Δ=a+b+W. The third row recovers the named triangle itself, not only its vector. For each inverse rectangle exactly one of its corners plays c for the two specified negative rows.

If there were ≥3 rectangles, select three distinct c_i. Since they are all full-grid partners of a and b, and a,b are distinct and anticomplete, each pair c_i,c_j is anticomplete, hence has dot +1 (see 5220db9d7e6c61b0b1f29ae52251f93183163ef9). In particular c_i·a=c_i·b=−2, c_i·a′=c_i·b′=+1 and c_i·W=1. The 16 rows a,a′,b,b′,c_i,d_i,e_i,f_i each represent a different triangle and are disjoint: their distinct cross dot products are all +1 or −2 by substitution of the displayed vectors. The companion arithmetic verifies the full Gram row pattern. In particular c_i has matches to exactly a,b,d_i,e_i,f_j (j≠i), six other row triangles. When i≠j, c_i,c_j have common matched row triangles exactly a,b,f_k with k the third index.

Of the 51 sites outside the sixteen triangles, a site may meet at most one point per triangle. Write the same lower-case names as its zero/one incidence bits. The twelve known complete grids impose a+c_i+d_i=b+c_i+e_i=a′+e_i+f_i=b′+d_i+f_i=1. Thus a+a′=b+b′=0,1,or 2. In the last case the site meets both triangles of each original negative prism, which is possible only on the three matched-edge caps (two unmatched endpoints already share two interior neighbors); these are the three positives of w and lie outside all sixteen rows. In the middle case one row from each pair is met and the choices of bits c_i,d_i,e_i,f_i are then forced identically in i. Each of these four patterns occurs six times: for its particular pair of rows from opposite negative components, 9 nonadjacent pairs need 18 common witnesses; precisely three common matched row triangles supply 9 within the sixteen, and the three positives supply 3 more. The remaining 24 sites have neither original prism contact. For them independently per i one has c_i=f_i=1,d_i=e_i=0 or c_i=f_i=0,d_i=e_i=1.

Each c_i gets 3(14−2−6)=18 total outside contacts; exactly six come from the middle-case class uniformly touching all c_i. Thus on 24 sites its subset has size 12. Two different c_i,c_j are anticomplete, have 18 common witnesses, of which 9 occur in the three common interior rows and 6 in the same middle-case class. Their subsets therefore intersect in exactly three sites. Three such 12-subsets on 24 points have 36 incidences but pair sum 9, impossible: the minimum is 12 by balancing 12 single and 12 double contacts. Therefore each fixed diagonal prism pair pays for **at most two physical rectangles**.

**Global pricing.** Let G be the number of full grids and P the total prisms. If g(T) is the number of grids containing T as one of six triangles, Σg=6G. The number A of unordered anticomplete triangle pairs is 3696−P, because each T has exactly 32−p(T) anticomplete partners where p(T) is its matched prism partner count, and Σp=2P. This can be derived just from three 12-vertex private decks: among 212 disjoint triangles (231 minus T and 18 other triangles meeting it), their matching counts j∈{0,1,2,3} have Σj=216, ΣC(j,2)=36, and j=3 p(T). The 216 edges count the 36 near points each in six disjoint triangles (one of seven triangles containing each point meets T); 36 counts the three perfect matchings between different private decks (36 edges). Thus the four ground frequencies are 32−p,144+3p,36−3p,p.

In H every triangle has degree 2g. Its pairs of neighbors from the same full grid (g pairs) are adjacent partners, and all other neighbor pairs are anticomplete (their six-site components in the private decks are disjoint). Summing common neighbor counts c across the A anticomplete pairs gives S=Σ c=2Σ g(g−1); summing C(c,2) gives twice the physical rectangle count F, because either diagonal gives the same rectangle. The new inverse and k≤3 imply F≤2B0 where B0 is the number of nongrid prisms with zero completed lateral square (indeed Σ C(k,2)≤Σk≤B0). Then S≤A+2F≤3696−P+4B0. In particular B0≤P−6G (each grid uses six prisms, each completed prism in a unique grid). Integer g gives g²≥7g−12, hence S≥72G−5544. Therefore 96G≤9240+3P. The independently published P≤1151 gives **G≤132**.

For doubly completed squares D, write B1 for nongrid prisms completing exactly one lateral square; there can be none with exactly two. Double-count lateral completions: 2D=18G+B1, since each doubly completed square is seen in its two prism directions. Also B1≤P−6G−B0. The other integer tangent g²≥5g−6 gives S≥48G−2772, so 4B0≥48G−6468+P. Eliminating B0 yields **8D≤6468+3P**, hence D≤1240 for P≤1151. For the last rank38 seven-type palette's low-angle subcase, 5922 true020 lines and 2079 host squares imply at least 16·5922−44·2079−1240=2036 minimum 15-square lines. No graph or full branch exclusion follows.

The optional prism bound P≤1150 comes from the 231 Gram matrix B on v_T^⊗3 with row absolute sums 132+4p(T)≤180; hence Σ (M′·v_T^⊗3)^2≤180 ||M′||² for M′ orthogonally projected away from X=Σ_x w_x^⊗3. Using T-triangle w_x contacts gives v_T^⊗3·X=−4/3, previously ||X||²=18172/9, M·X=−308, M·v_T^⊗3=60−6p(T). Thus Σ(p(T)−588/59)^2≤5(13860−12P−308²/(18172/9)). If P=1151, the integer sum Σp=2302 yields minimum LHS at 8 nines and 223 tens; exact LHS exceeds RHS. This supplies D≤1239 and the corresponding low-angle minimum 020 count ≥2037.


Independent exact check: all 16 centered vector norms 4; all pair products −2 or 1; each c_i has 6 matched rows and every relevant pair has exactly 3 common rows. The convexity contradiction is pair sum 9 vs minimum 12. The refined prism bound's integer minimum is approximately 7.723068, while the exact Bessel RHS is approximately 5.084746; comparison was performed by integer rational cross-multiplication. Thus P≤1150, G≤132, D≤1239, and the low-angle minimum020 count is ≥2037. Standard-library replay below.

```python
from fractions import Fraction as Q
from itertools import combinations
# Coordinates represent a,b,W,c1,c2,c3; the Gram on these is exact.
M=[[4,1,-2,-2,-2,-2],[1,4,-2,-2,-2,-2],[-2,-2,4,1,1,1]]
for i in range(3): M.append([-2,-2,1]+[4 if i==j else 1 for j in range(3)])
I=[[int(i==j)for i in range(6)]for j in range(6)]
neg=lambda v:[-u for u in v]
def add(*z):return list(map(sum,zip(*z)))
a,b,W,*c=I;ap=neg(add(a,W));bp=neg(add(b,W));dd=add(a,b,W)
d=[neg(add(a,x))for x in c];e=[neg(add(b,x))for x in c];f=[add(dd,x)for x in c];vec=[a,ap,b,bp]+c+d+e+f
def dot(x,y):return sum(x[i]*M[i][j]*y[j]for i in range(6)for j in range(6))
assert all(dot(x,x)==4 for x in vec)
assert all(dot(x,y)in(-2,1)for x,y in combinations(vec,2))
ne=[{j for j,y in enumerate(vec)if dot(x,y)==-2}for x in vec]
assert all(len(ne[i])==6 for i in(4,5,6))
assert all(len(ne[i]&ne[j])==3 for i,j in combinations((4,5,6),2))
assert all(len(ne[i]&ne[j])==3 for i in(0,1)for j in(2,3))
assert 3*3<36-24 and (9240+3*1151)//96==132
assert (6468+3*1151)//8==1240
c=Q(588,59); assert 8*(9-c)**2+223*(10-c)**2>5*(13860-12*1151-Q(308**2*9,18172))
assert (6468+3*1150)//8==1239 and 16*5922-44*2079-1239==2037
print('PASS: 16-fiber Gram and common-neighbor counts; two rectangles per prism pair; G≤132, D≤1239, low L≥2037')

```
