# Six-prism shell: each far triangle crosses at least three of the two-face separations

Research progress, 2026-12-20. Zhang, Yongxian.

This is a restriction on the six-prism case of the Conway 99-graph, not on arbitrary root triangles and not a nonexistence proof. Source for the already-established far-triangle spread and exterior eigenspaces: mxym/math, research/conway-99/unpublished-neighbor-sieve, covered-spread.md and six-prism-far-five-rank.md. We use the ordinary real eigenspaces; no ambient symmetry, finite-field rank, or walk-histogram assumption.

**Objects.** Suppose the 36 wing sites at a marked triangle are six disjoint triangular prisms. The sixty exterior vertices have an 8-regular induced graph H; each lies in exactly one of its twenty triangles. Each vertex is represented by a length-six word, choosing one physical site (w_i,s_i) in every prism: wing color w_i∈{0,1,2}, face sign s_i∈{−1,+1}. Every word has each color twice. Each letter occurs ten times. A specified pair of signed letters in different prisms occurs once if their colors agree and twice if they differ. H's real spectrum is 8,3,1,−1,−2,−4. Its word-defined eigenspaces are the constants (8), the single signs s_i (−2, Gram 60I), the even centered color contrasts (−1, Gram 24 times the coefficient dot product), and the odd per-prism centered signed color contrasts (1, Gram 20 times the coefficient dot product). These facts follow from HB=2J−B(I+W) for physical contact incidence B and prism adjacency W.

**Local statistic.** For any one of the twenty triangles T with indicator v, its three vertices hit three different sites in every prism: two adjacent vertices of T already have the third as their unique common neighbor. Write m for the number of coordinates where all three signs agree; write b for the number where one of the three colors is used twice (the third not used). These two types are disjoint. In the other 6−m−b coordinates all three colors occur and the signs split 2:1. In the b coordinates the duplicate color contributes one site of each sign and the singleton has either sign.

Set a_λ=||P_λ v||². Counting the above three types gives
a₈=9/60, a₋₂=(6+8m)/60, a₋₁=b/12, a₁=(8(6−m)−6b)/60.
Indeed the i-th signed sum has square 9 or 1. Centered even color counts have squared length 2 on a repeated-color coordinate, zero elsewhere, and total over the six coordinates of every color contrast vanishes by the two-per-color word rule. Centered signed counts per coordinate have squared lengths 0 (all one sign), 8/3 (all colors with mixed signs), 2/3 (repeated color). Divide their totals by 20. Since ||v||²=3 and <v,Hv>=6, the residual λ=3,−4 weights are
a₃=12/7+2m/35+b/28,   a₋₄=(99−24m−8b)/420.
Positivity gives 3m+b≤12, so m≤4 and m=4 forces b=0.

**Ruling out m=4.** If m=4,b=0, orient prism signs independently so the four monochromatic coordinates use plus and each of the other two has majority plus. In each of the latter, let u₅,u₆ be the color of its sole minus sign. Put w=7P₋₄ v and c=−5P₈v+5P₋₂v+4P₋₁v+2P₁v, so w=(3I−H)v−c with (3I−H)v integral. Here P₋₁v=0. The explicit single-letter projections yield
20c(y)=−5+5Σ_{i≤4}s_i(y)+ Σ_{i=5,6}(3−4[w_i(y)=u_i]) s_i(y).
Because Σ_{i≤4}s_i is even, the magnitude of 20w(y) is at least the least absolute residue of 5+(3−4[w₅=u₅])s₅+(3−4[w₆=u₆])s₆ modulo 10. This depends only on two signed letters, whose 36 multiplicities are 1 or 2 as above. If u₅=u₆ the populations by least magnitude 1,3,5 are 28,18,14; if u₅≠u₆ they are 26,16,18. Hence Σ_y(20w(y))²≥540 or ≥620. But the projection norm above says 400·49·(99−96)/420=140. Contradiction. Thus **m≤3**, i.e. each of the twenty far triangles crosses the two faces of at least three prisms. In terms of the 33-line spread, each crossing yields a 1-edge and a 2-edge matching to the pair of wing triangles, so every far line has partial interactions with at least six wing lines (at least 120 such distinct far–wing incidences in total).

Two-prism hand-replay:
```python
from itertools import product
from collections import Counter
for u in (0,1):
 h=Counter()
 for a,b in product(range(6),repeat=2):
  x=(3-4*(a//2==0))*(1-2*(a%2))
  y=(3-4*(b//2==u))*(1-2*(b%2))
  z=(5+x+y)%10
  h[min(z,10-z)]+=1+(a//2!=b//2)
 print(h,sum(k*k*n for k,n in h.items()))
```


## A further m=3 edge case
Assume three monochromatic prisms and three repeated-color prisms. Balancing each wing color over the three words forces the departures (repeated color -> absent color) to form a directed 3-cycle. Up to relabeling, the three ordered (repeated, singleton) pairs are (0,1),(1,2),(2,0). Orient the singleton sign to plus in each. Put z=60c, where c is as in the previous projection calculation. The constant and the three monochromatic 15s terms cancel mod30. In each other prism, for site (color j,sign s), the contribution is (3+6[j=singleton])s+10([j=repeated]−[j=absent]). For each 3-letter word, let cost be the square of the least absolute representative of their sum modulo30. Then Σ cost ≤ ||60·7P₋₄v||², which must be 420(99−24·3−8·3)=1260. The pair marginal constraints give the contrary lower bound 2340; exact small dual and 216-word replay below. Thus if m=3 the repeated-color count can be only 0 or 2 (one repeated-color departure cannot balance).

```python
from itertools import product,combinations
from fractions import Fraction
import base64,zlib,json
cert="eJxVTwEOAyEI+1BNgOMU32L8/zdG0WVZ1AK1Ql1rLYVANzIqrKJB9s5qtaHwCS5FU50gcxLVzJ7LzDeJPDFO7uPwjCWMS2gn40/C/HX6A5NxYdCSczbvnjeNntU8EmevpPL8gglCOCFtGTKUwszxdkSkB6qmwSRYq2Ug1YPqxqr5HdCdzYZVWx5BNs19Kr4hIvWNz78iFmqkua8zDpBvw6LVveabCIxW994f7o9Ncw=="
types,den,u=json.loads(zlib.decompress(base64.b64decode(cert)))[0]
assert types==[[1,0,1],[1,1,2],[1,2,0]]
pairs=list(combinations(range(3),2))
for Y in product(range(6),repeat=3):
 z=0
 for l,(_,r,t) in zip(Y,types):
  j=l//2;s=1-2*(l%2);z+=(3+6*(j==t))*s+10*((j==r)-(j not in (r,t)))
 cost=min(z%30,(-z)%30)**2
 assert sum(u[36*k+6*Y[i]+Y[j]] for k,(i,j) in enumerate(pairs))<=den*cost
lb=Fraction(sum(t*(1+(a//2!=b//2)) for ((i,j),a,b),t in zip(product(pairs,range(6),range(6)),u)),den)
assert lb==2340
```
No optimization library is required for certificate replay. No conclusion that any of the other m=3 types can occur.


## Every two face coordinates agree throughout at most ten far triangles; at most two saturated partners of the root

Keep the six-prism hypotheses and (w_i,s_i) notation above. Choose two prisms i≠j. The four sign fibers A=(s_i,s_j) have size 15: sum the signed-letter multiplicities over the nine wing pairs, 3·1+6·2=15. Within each fiber the three physical colors at each of the chosen prism faces occur exactly five times: 1+2+2 for each color. Let t_y be the number of its H-neighbors in its own sign fiber. Since the degree is eight and H s_i=−2s_i, each coordinate individually has exactly three same-sign neighbors. Thus y's counts into the four sign fibers (own, first-flipped, second-flipped, both-flipped) are exactly (t_y,3−t_y,3−t_y,2+t_y), with 0≤t_y≤3. Summing cross edges between any two fibers shows the sum s of the t_y over a fiber is the same for all four (for both-flipped and for singly flipped). The numbers of within-fiber edges are s/2 each; in particular s is even.

Count common H-neighbors over all unordered pairs of distinct vertices in the same sign fiber, then sum over the four fibers. For an intermediate far vertex y the contribution is C(t,2)+2C(3−t,2)+C(2+t,2)=2t²−4t+7. On the other hand, for each fiber the SRG gives total 2·C(15,2)−s/2 over all common neighbors anywhere. The two selected prisms account for exactly 2·3·C(5,2)=60 common-neighbor pairs per fiber. Each of the other four prisms accounts for at least 12: distributing fifteen items across six physical sites minimizes the sum of their binomial pair counts at (3,3,3,2,2,2), giving 12. Root triangle sites are never adjacent to an exterior vertex. Therefore the four fibers together give
Σ_y(2t_y²−4t_y+7)≤4[210−s/2−60−4·12]=408−2s.
Using Σ_y t_y=4s and writing n_a=|{y:t_y=a}|, one obtains **3n₁≥24+2n₂+15n₃**. A triangle monochromatic simultaneously in the two chosen prism signs supplies three distinct vertices whose own two triangle neighbors are in the same fiber, so t_y≥2 at each. If M is the number of such triangles then n₂+n₃≥3M and n₁≤60−3M. The inequality implies 15M≤156, or **M≤10** rather than the trivial 20. If M=10, write n₂+n₃=30+d; the same inequality gives 5d+3n₀+13n₃≤6. Hence n₃=0 and d=0 or 1. Since Σt is divisible by 8 (four times an even within-fiber sum), n₀=2,d=0 follows, giving (n₀,n₁,n₂,n₃)=(2,28,30,0). All four discarded pair-count bounds in every fiber must then be tight.

**Saturated partners.** In a root six-prism shell, the twelve wing face triangles are exactly its twelve prism partners. A face L has a matching across to the root and to its opposite prism face; its remaining neighbors outside L are the thirty far vertices that touch L. No root point is adjacent to a far point, and an opposite-face site cannot be adjacent to a L-contacting far point because every far vertex visits exactly one site in that prism. A triangle among the root and the opposite face crossing those two would contain a cross edge whose unique triangle includes the corresponding site of L, so cannot form a disjoint partner. Every other prism partner of L is therefore an entirely far triangle, all three of whose contacts are on L. Conversely, such a far triangle has three distinct contacts (by λ=1) and hence is a partner. So L is saturated (has 12 prism partners) iff those thirty far vertices form ten whole far triangles, or equivalently iff all twenty far triangles are monochromatic in that prism coordinate. The opposite face of this same prism is then also saturated. The M≤10 theorem excludes this scenario simultaneously at two different prisms. Thus among the twelve partners at most two are themselves saturated, and any two such are opposite faces of a single prism. This conditional conclusion is also evident from M≤19, but the stronger bound works even when neither face is saturated.


## Improved bound: only two whole triangles per individual sign fiber

Take two specified prism signs and fix one of their 15-site fibers A. Let A* be the double-opposite fiber, also with fifteen vertices. If an entire exterior triangle T lies in A, every y∈T has t_y≥2 from its two triangle mates, hence at least 2+t_y≥4 neighbors in A*. No single point in A* can see two members of T, since their edge already has its internal triangle mate as unique common neighbor. Thus T has at least twelve distinct neighbors in A*. For two different such triangles T,T′ in A, their two sets in A* have intersection at least 12+12−15=9. Every point of the intersection gives a distinct length-two path between some member of T and some member of T′.

Let e be the number of edges from T to T′. They form a matching; more generally λ=1 already prevents two from reaching the same member. The nine cross pairs in the SRG have 18−e common neighbors counted with multiplicity. The two specified prism faces contribute exactly six such length-two paths: in each face each triangle hits all three sites once. Write o for the sum of cardinalities of intersections of the two triangles’ contact triples in the four remaining prisms. These give o additional paths through wing vertices. Each matched edge p–q with p∈T,q∈T′ contributes two paths p′–p–q for p′ the other two in T and two paths p–q–q′ for the other two in T′. All 4e walks are distinguished by their ordered endpoints and middle vertex; each uses one unique cross edge, so no pair of cross edges double-counts a path. Their middles belong to T or T′ (inside A), never to A* or to the wing sites. Thus 18−e≥9+6+o+4e, or **o+5e≤3**. In particular such triangles are never adjacent, and at most three of their far-to-wing contact coincidences occur across the other four prisms.

Suppose there were three whole triangles inside A. In each of those four prisms they select three subsets of size three from six sites. Across the three pairs of triangles the intersections sum to at least 3: distribute 9 marks over 6 sites and sum C(m_x,2), minimized by (2,2,2,1,1,1). Summing over the four prisms yields at least 12. But the o≤3 inequality for each of the three triangle pairs yields at most 9. Contradiction. **Every two-coordinate sign fiber contains at most two complete exterior triangles, hence at most eight triangles are simultaneously monochromatic on any chosen pair of prism axes.** The ≤10 and degree histogram above remain independent constraints; their equality case is impossible by this argument.

For three selected axes, their eight sign-cell occupancies are d on one sign parity and 15−d on the other, by strength two. Any monochromatic T in pattern σ uses, at each y∈T, all but one of the three same-sign neighbors in each coordinate. Among its six neighbors outside T at most three fail to be opposite in at least one of the three coordinates. Thus at least three per y are fully antipodal, i.e. T needs at least nine different neighbors in the opposite cell. Consequently its own cell has size ≤6 and the opposite size ≥9: for that fixed triple of axes, all wholly monochromatic triangles have the *same* sign parity and their cell is on the smaller side. Equivalently, if the third-order sign moment h is nonzero, the pattern’s parity is −sign(h) and |h|≥12. If h=±4 no such triangle exists. This does not impose distance invariance on the word set.


**Consequence if one prism is saturated on both faces.** Every far triangle is monochromatic on that prism. Fix either face of any of the other five prisms and split its far triangles by the two signs in the saturated prism. Each resulting two-sign fiber contains at most two whole far triangles. The chosen face therefore has at most four far prism partners. With the original root and its opposite face, its total number of prism partners is at most six. This is conditional on having a saturated prism and does not assert that such a prism exists.
