# Unique extra 123: only 143 formal triple-high footprints on six of the 62 local graphs

Zhang, Yongxian

Assumptions and notation are exactly those of the [previous package](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0): selected rank-42 determinant-49 face, no Fano, no 335/444, 412 equitable 333s, (M,S)=(0,1). The unique extra 123 is s=1_P−1_Q, where |P|=6, |Q|=17, P independent, Q has just one edge, and O denotes the other 76 vertices. High marks t=−1_T take no P and 13 Q. Distinct marks use the [eight signed sectors](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd); the maximum intersections at distances 0,1,2,3,4 are 19,20,18,16,17, with seven-unit steps down in each fixed sector pair. Other notation: d_i=(3I−A)e_i; D_X=Σ_{i∈X}d_i. A genuine charge-a field g satisfies Σg=−11a and g·d_i=7g_i+2a.

**Results.** Among *all* 412 markers, the number H of high ones is at most **183** (formerly 189). Three distinct highs omitting the same four negative sites must have intersections **19,20,20**; only **143** formal footprints on **six** of the 62 skeletons are left even as possibilities. The other 56 skeletons have fiber size at most two. These are not statements of existence. The high-free case and both N=412 endpoints remain open.

## A whole-inventory correction valid even without high footprints

The true edge field d_u+d_v has cost 36, charge 2; its marked index (s·g−4)/7 is s_u+s_v. All 693 edge fields are distinct: cancel a shared site or note that disjoint edges have product at most 8 (versus square 36). The PQ, PO, QQ, QO, OO counts are 36,48,1,200,408. There is no PP. Consequently L(2,36,−2)≥1 and L(2,36,0)≥444. Substituting in the two **exact** whole-stock identities of the previous package gives
```
151H+5L ≤ 27722,          39H+17L ≤ 9116.
```
In particular H≤183. If the QQ edge triangle has its third point in O, its triangle field has cost 39, charge 3 and index −2, so the second right side falls to 9092. These inequalities do not force H>0.

## Why the endpoint and intersection patterns are forced

Suppose three distinct high sets omit the same four-set V in Q and put R=Q−V. Let J=Σ_{i<j}|T_i∩T_j|, t=Σ_i(−1_{T_i}). The signed-sector bound above gives J≤59 (also enumerated in the verifier).
If V misses both QQ endpoints then R has one edge: t+2s+D_R+3·1 has charge −3 and cost 2J−87≤31, impossible. If V includes both endpoints y,z, t−3s−D_V−d_y−d_z is neutral, cost 2J−98≤20, but is nonzero: its sum on P is −18+12+4=−2. No nonzero neutral of cost ≤20 is present on this face. In these calculations use d_i·d_j=23 at equality, −5 on an edge, 2 otherwise; D_X²=21|X|−14e(X)+2|X|²; t_i·s=13 and t_i·D_R=−13.

Now denote the omitted endpoint by z and the selected endpoint by w. Write d(p)=|N(p)∩V| and define
```
g₀=t−3s−D_V,                 g₁=t+3s+D_R+3·1.
```
These have charges +2 and −2, respectively, both of cost 2J−76. On the positives their values are d(p)−3 and d(p); on Q their only nonzeros are g₀(w)=1 and g₁(z)=−1. If d(p)=0 then g₀+d_p has cost 2J−87; if d(p)≥3 then g₁−d_p has cost at most 2J−87. Both violate the charge-three floor. Since Σd(p)=9, three positives have d=1 and three have d=2. For a d=1 positive p, g₀+d_p is a true charge-three field of square 2J−73. It has a +1 at p and a −2 at each of the two other d=1 positives. Square ≤33 is excluded by the charge floor and equality form; 35,37 are absent. Square 39 is also impossible: adding the station of one of the two −2 entries leaves a charge-four square-46 field containing a +1 and an unchanged −2 (the two sites are nonadjacent), whereas Σv(v+1)=2 for such a field. Hence J≥57.

## The nine physical pair slots

For each o∈O put h=|N(o)∩P|, b=|N(o)∩V|, c=|{i:o∈T_i}| and r=c−b. The actual outside coordinates of g₀ and g₁ are −r and 1−h−r. The 37/30/9 sites of heights 0/1/2 were proved in the previous package. A height-two site has a pair ij of positive neighbors; each pair occurs with multiplicity 2−|{q∈Q:i,j∼q}|, by μ=2. The 9 sites are thus completely labeled by the skeleton, including repeats.

Over O, Σr=14: there are 60 marked outside incidences, versus 3·12+10=46 outside edges from V. Removing the known P,Q coordinates from the two field sums and squares gives
```
Σ r(r−1) = Σ (r+h)(r+h−1) = 2J−106.
```
Thus the total defect (sum of both sides' pointwise polynomials) is 4J−212. At h=0 its minimum is 0 at r=0,1. At h=1 it is 2r²≥2|r|. At h=2 it is at least 2, attained at −1,0; the next cost is 6 at −2,1. The nine h=2 sites cost at least 18. In particular J=57 is impossible.

There are six **separate** incidence constraints:
```
Σ_{o∼p}r(o) = 4d(p)+1_{p∼w}−8,           p∈P, o∈O.
```
Indeed a high T does not contain p and contributes exactly six selected neighbors, of which 6−d(p) are in Q. Counting common neighbors of p and all v∈V gives 8−d(p) witnesses; 1_{p∼w} of these lie in Q and none in P. Subtract the resulting outside b-sum from the c-sum 3d(p).

For J=58 or 59 we have at most K=2 or 6 excess defect after the basic 18. Enumerate the 2^9 assignments r=−1,0 on the nine h=2 pair slots; an exceptional slot can change −1→−2 or 0→1 at fee 4 and at most one can be exceptional. For each such assignment subtract its contributions from the six right sides above and denote the resulting six deficits by u_p. Each h=1 site belongs to only one positive p, so its total cost is at least 2Σ_p|u_p|. Thus a required necessary test is (exception fee)+2Σ|u_p|≤K. It deliberately does not give credit for nonnegative h=0 costs; a survivor is only a necessary case. Across **all** 62 skeletons and every balanced V, the exact enumeration has **zero** survivors for K=2, even without invoking a radius cut. This excludes J=58. For J=59 the sector maxima can sum to 59 only as 19,20,20, with two equal and one neighboring signed-sector label; there is no room for a seven-unit drop.

## The final exact 143

All three marks have the same station-span projection on P∪Q. For their common squared residual ρ the previous package gives ρ=22−7uᵀW⁻¹u, W=27I−9A₀+J_all; u is +1 on P∪V, −2 on R. The three residuals have sum of squared length 9ρ−2(99−J). Hence at J=59 we require 9ρ≥80.

`python3 -I -B verify.py` (standard library) constructs all 14+48 local skeletons up to relabeling, rechecks the 23×23 inverse over the rationals, then enumerates every one of their 147,560 labeled negative four-sets. One endpoint, a 3+3 degree split and the radius test leave 11,330; the fee-6 test leaves **143**. Their counts by the verifier's zero-based lexicographic skeleton indices are:
```
endpoint triples disjoint:      #0:58, #5:8
endpoint triples meet once:     #0:26, #1:29, #16:10, #17:12
```
The counts are on labeled footprints within each canonical skeleton, not graph isomorphism counts or completions. All other skeletons have no triple-high footprint. Nothing here rules out a double-high footprint, assigns a graph to one of the 143, or establishes a contradiction when H=0.

