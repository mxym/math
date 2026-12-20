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
