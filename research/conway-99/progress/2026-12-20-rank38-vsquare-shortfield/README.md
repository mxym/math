# A native short-field mark for each doubly prism-covered nongrid square

Research: Zhang, Yongxian.

Throughout, let A be a hypothetical SRG(99,14,1,2) and d_i=(3I−A)e_i. For the primitive (original seven-class) integer fields use charge a with Af=−4f−2a1, sum f=−11a and cost f·f. Site fields have charge 1, cost 23 and f·d_i=7f_i+2a. This note assumes rank 38 only when we use the exclusion of the native neutral cost-14 field; not all actual integral cost-14 fields are excluded.

For an induced four-cycle R, take the unique triangle cap on each of its four edges. The caps are distinct. Opposite corners use up both common neighbors on R; adjacent corners use up their sole common neighbor at their cap. Therefore each outside vertex touches at most one corner except for these four caps. A pair of opposite caps joined by an edge gives exactly one triangular prism through R. All prisms containing R arise in this way. Write b_R in {0,1,2} for this count. Then sum b_R=3P over the 2,079 squares, where P is the number of triangular prisms. Let G denote the number of induced 3-by-3 rook graphs. Every such grid contains 9 squares. A square determines its eight corners-and-caps; a possible ninth vertex must be the common neighbor of an adjacent pair of opposite caps and hence is unique. Write V for the number of b_R=2 squares not completing a grid. Then # {b_R=2}=9G+V; in particular 3P≤2079+9G+V.

Fix one of these V squares. H comprises its four corners and four caps. The induced degrees on H are 4 on the corners and 3 on the caps. For each of the six cap pairs there is exactly one further required common neighbor: when the caps share a corner there is one outstanding common neighbor; when opposite their edge requires its triangle cap. Every other pair of H vertices already has its prescribed count of shared neighbors in H. Thus a point with at least two neighbors in H meets only caps. No outside point can meet exactly three caps: H plus that point would have 17 induced edges on nine vertices, which is forbidden by the known nine-point density gap. If an outside point meets four caps, it completes the grid (identify corners as a rectangle in a 3-by-3 board, caps as opposite sides' remaining row/column entries, and the ninth vertex as the center complement). Thus the six pairs have six different witnesses; all other outside points touch H in one or zero vertices. The cross-edge count is 8·14−2·14=84, hence there are 72 singles and 13 zeroes.

The recovered integer field u=−1−(3I−A)1_H has charge 1 (−1 has charge 9), cost 23 and is in the original sector: its six +1 entries are the pair witnesses, its 17 minus entries are the four caps and thirteen zeroes, and all others vanish. This is the signed site-sum definition, with no unsigned incidence assumed. For **any** unit field of charge 1 and cost 23, write P,N for the six positives and seventeen negatives and let e=e(P). The eigen-equation gives e(N)=e+1. Count pairs of positives at their common neighbors: the total is 30−e. The negative vertices contribute 17+4(e+1)+sum_N binom(deg_N,2), the positives contribute sum_P binom(deg_P,2), and zeroes contribute a nonnegative integer. Hence 5e≤9 and e≤1. Our four caps give two disjoint negative edges, so e=1, and no other negative edge occurs. The caps are precisely the four endpoints of the negative edges, determinable from u. Each nonadjacent cap pair has only two common neighbors, one of them a positive witness and the other an original corner. Thus u recovers R, proving injection. Moreover its two negative edges have positive triangle cap. We obtain V≤E and 2V≤T, where E counts native unit cost-23 fields with one positive edge, and T counts (field, physical triangle) incidences with signs −,−,+.

**An exact companion count at cost 28.** In rank 38 let U=C123−99, where the charge-positive sector is counted once and both signs of a neutral field are counted. Every native charge-1 cost-23 field not a site is unit: +2 at i would give native cost-14 f−d_i, impossible; +3 gives f=d_i. A −2 would give f+d_i of charge 2 cost 22 taking +1 at i, impossible since sum=−22 already exhausts its cost. Still larger coordinates violate nonnegativity of ||f±d_i||² or the same charge lower bound. Thus U counts precisely all unit native (1,23) fields. For each of their six positive positions i, g=d_i−u is native of charge 0 cost 28 with a unique +2 at i. A −2 occurs exactly when i belongs to the unique positive edge of u; in this case it is at the other endpoint. Conversely any nonunit native cost-28 g, up to sign, has a +2 (a +3 gives d_i−g of charge 1 and cost 9, less than |sum|=11). Then u=d_i−g has cost 23, takes +1 at i and cannot be a site, so it is unit. The signed count of nonunit neutral 28 fields is exactly 2(6U−2E)+2E=12U−2E. This is not an equality for the entire 28 shell, which can also have unit fields.

None of these counts asserts the existence of a graph, a grid, a marked square of a prescribed type, or even a native non-site cost-23 field.

## Equivalent count of all eight-site 14-edge subgraphs

The identification needs no rank assumption. The seven-point edge bound (at most 11) forces minimum induced degree at least 3. If a vertex has induced degree k≥5, its k neighbors induce a matching and each induced nonneighbor has at most two of those neighbors. Hence the total induced edges are at most k+floor(k/2)+2(7−k)+binom(7−k,2)≤12, impossible. Thus degrees are 4,4,4,4,3,3,3,3. Let H and L denote the high and low four, and a=e(H), b=e(L). Degree sums give a=b+2; a≥5 would include a four-vertex graph missing at most one edge, contrary to the adjacent-pair common-neighbor cap. So b≤2.

Counting common-neighbor incidences of the six pairs in H gives
`sum_{v in L} binom(3-deg_L(v),2)+sum_{v in H} binom(deg_H(v),2) <= 12-a`.
For b=0 or 1, the left side is at least 12 or 10, exceeding 10 or 9 respectively. For b=2 with incident edges in L, the left side is at least 5+4>8. Therefore L is a matching of two edges. In that case the left term from L is 4, and the H degree sum is eight; equality forces all four H-degrees equal two. Thus H is a square, and each L point is the unique cap of one of its edges: opposite corners already have their two common neighbors inside H, and the four L pairs of neighbors must account for the four adjacent H pairs at most once. Adjacent caps cannot be adjacent (their shared corner already has its neighborhood pairs), so the L matching joins the opposite caps. Conversely every doubly prism-covered square produces this induced 8-set, and its degree-four vertices recover the square. The number of such 8-sets is exactly 9G+V.

## A quantitative necessary condition on one rank-38 support

Suppose the selected *unit* field support is contained in {018,024,121}; this does not assert that all nonunit raw fields of other costs vanish. There are at most **28** native, non-site, positive-charge-one unit fields of cost 23. In particular V≤28 and 3P≤2107+9G. Neither V≤28 nor this latter numerical prism-grid inequality is asserted on all other supports. Even V=0 does not by itself exclude a graph.

The attached 17-term exact identity expresses 26985/946−(C123−99) as a nonnegative rational combination of rows of the native marked rank-38 chart. No four-site harmonic equations, floating-point LP classifications, or uncompleted searches are used. The only non-matrix rows actually carrying weight are nonnegativity with the indicated absent unit types, the disjoint-seed bound 9G018+210G014≤110880 when 016 and 020 vanish, and the physical positive-edge bound 344U121≤2772 on this face. The latter follows because a charge-1 unit-21 field has one positive edge, and any physical edge in this face supports at most four such fields. Coefficients G denote actual neutral populations, whereas U121 is the chart's multiplicity divided by 344. The input is the all-four-types *three*-site harmonic chart; the raw and reduced filenames and the row keys are included, not a new assumption of four-site feasibility. See [the physical edge prerequisites](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/cost21-edge-parity.md) and [the previous native chart and source conventions](https://github.com/mxym/math/commit/4f1696302844ef244914bd0cd91e85664616346c).

Reassemble the two Git files and open the archive in a fresh directory:

```sh
cat certificate.part00 certificate.part01 > rank38-vsquare-shortfield-replay.tar.gz
printf '%s  %s\n' 2b10de9e48bad9fcee22be1e2b1a7913b7157a2f5107580154a456f3229af8a9 rank38-vsquare-shortfield-replay.tar.gz | sha256sum -c -
mkdir replay && tar -xzf rank38-vsquare-shortfield-replay.tar.gz -C replay
cd replay
```

Run `python verify.py` for the 17-term certificate using Python standard library only. To regenerate the mother table from packaged sources, use Python 3.11+, NumPy, SciPy, SymPy and python-flint 0.9.x:
```sh
python export.py
python sieve.py
python pair.py 01 harm small
python unitchart.py pair-01-harm.json.gz
python tri.py unit-pair-01-harm.json.gz 0123 harm
python elim.py tri0123-h-unit-pair-01-harm.json.gz
python verify.py
```
The packaged matrix has 180 exact coordinates; its already-solved equations need not be reopened to verify the final rational identity. A different compressed-file timestamp need not change the decoded rational table.
