# Small supports in the image of the Conway-99 Gram matrix modulo seven

Zhang, Yongxian.

Let A be the adjacency matrix of any SRG(99,14,1,2), and let Q=27I−9A+J. Write wt for support size modulo 7. For every nonzero f in the image of Q over F7, wt(f)≥14 and wt(f)≠15. In weight 14, after multiplication by a nonzero scalar the coordinates are seven +1, seven −1 and 85 zeros. No automorphism, Fano configuration, rank assumption, or choice of root is used for this statement.

A²=12I−A+2J gives AQ=−4Q, Q1=0 and Q²=63Q. Thus Af=3f, Σf=0 and Σf²=0 in F7. The self-pairing condition follows from *image* membership, not just the eigenvector equation.

## Finite proof

Set S=supp(f), m=|S|, n_a=|{x:f(x)=a}| for a=1,...,6, and let t_a(x) count the neighbors in S of color a. Put d(x)=Σt_a(x). The congruence Σa t_a(x)=3 f(x) holds at every x. An outside vertex incident to S therefore sees at least two vertices of S. Every support vertex has at least one support neighbor.

Fix x in S. Counting the common neighbors of x with each other support vertex in two ways gives the exact identity
  2m−16 = Σ_{j∈N(x)∩S}(d(j)−1) + Σ_{j∈N(x) outside S}(d(j)−2).
All terms on the right are nonnegative. This already excludes m<8, for any nonzero modular 3-eigenvector (no isotropy needed).

Write v=f(x). An outside neighbor of x with exactly two support neighbors must have its other neighbor of color −v. Counting all common neighbors between x and all n_{−v} such vertices bounds their number by 2n_{−v}−t_{−v}(x)−Σ_{j∈N(x)∩S} t_{−v}(j). Comparing this with the number 14−d(x) of outside neighbors in the preceding identity yields both
  Σ_{j∈N(x)∩S}(d(j)−1) ≤ 2m−16,
  Σ_{j∈N(x)∩S}(d(j)−2+t_{−v}(j)) + t_{−v}(x) ≤ 2m−30+2n_{−v}.

For each multiplier l=1,...,6 lift lf to its least nonnegative integer residues w. Every outside neighbor of x has (Aw)(j)≥7, since it is divisible by seven and includes positive w(x). Evaluating A²w at x therefore gives
  Σ_{j∈N(x)∩S} (Aw)(j) + (Aw)(x) + 7(14−d(x)) ≤ 12w(x)+2Σw.

There is also a total budget. Put e=e(S), and let k2 be the number of outside vertices seeing exactly two support points. Subtracting the total number of outside neighbor-pairs from total outside incidences gives k2≥15m−m²−e+Σ_{x∈S} binom(d(x),2): degrees 0,2,≥3 satisfy d−binom(d,2)≤1[d=2]. Each degree-two outside vertex uses an opposite-color pair. All opposite pairs have a combined 2Σ_{a=1..3}n_a n_{−a}−e_opp common neighbors, counting multiplicities, and support vertices themselves use Σ_{x∈S}Σ_{a=1..3}t_a(x)t_{−a}(x) of these. Here 2e_opp=Σ_{x∈S}t_{−f(x)}(x). Combining the two bounds gives
  Σ_{x∈S} [d(x)(d(x)−2)+t_{−f(x)}(x)+2Σ_{a=1..3}t_a(x)t_{−a}(x)] ≤ 4Σ_{a=1..3}n_a n_{−a}−30m+2m².

The verifier enumerates nonnegative six-color weight histograms satisfying the two modular sums, up to the six scalar multiplications. At each present color v start with *every* neighbor vector t satisfying the degree bound 1…14, available multiplicity t_a≤n_a−1[a=v], and the eigenvector congruence. Eliminate a type only when a displayed budget fails even after minimizing every unspecified neighbor contribution independently within its color. Iterate to a fixed point. A missing color type rules out the histogram. The global budget similarly uses the minimum at every other vertex. No graph is inferred from a type surviving these relaxations.

For surviving histograms, enumerate every remaining internal type and every outside count vector with 0≤t_a≤n_a, degree at most 14 and Σa t_a=0 mod7. A real graph gives a nonnegative integer count for each listed column. The equations are: (i) internal multiplicities n_a, outside count 99−m; (ii) total incidences of color a equal 14n_a; (iii) counts of oriented a-to-b support edges equal the b-to-a count; (iv) count common neighbors of each support color pair over all 99 vertices. For distinct colors a,b the last row is 2t_at_b plus t_b on type-a vertices plus t_a on type-b vertices, and its total is 4n_a n_b. For a=b it is t_a(t_a−1) plus t_a on type-a vertices and totals 2n_a(n_a−1). These equations are necessary even over the nonnegative reals.

Every supplied integer row multiplier z is checked against *every* possible column C and the true right hand side b: z·C≥0, z·b<0. The discovery LP is not required or trusted by the replay. The initial histogram counts for m=8,...,15 are 5,8,11,14,24,29,41,55. Local types survive for 0,0,0,0,0,2,12,26 histograms; integer separators reject respectively 2,11,26 at m=13,14,15. The only remaining weight-14 histogram representative is (0,0,7,7,0,0), i.e. seven each of opposite nonzero residues. It is not asserted realizable.

Run `python3 replay.py` in this directory (standard library only).

## Integer lift and the rank-38 specialization

Scale the weight-14 vector to a signed integer lift u with entries 0,±1 and sum zero. Put k=(A+4I)u/7 and h=u−k; the original modular eigenvector equation ensures these are integers. Since (A−3I)(A+4I)=2J, they are orthogonal real +3 and −4 eigenvectors respectively (with zero allowed), and their squared norms add to 14. If both were nonzero, each has norm squared at most 14, so neither is 0 modulo 7. Both reductions satisfy Af=3f, so by the first identity each has support at least 8. Their integer squared norms would add to at least 16. Thus u is *either* an actual +3 eigenvector *or* an actual −4 eigenvector. This does not identify modular and real image spaces.

In the rank-38 case the existing [primitive neutral norm-14 exclusion C014=0](https://github.com/mxym/math/blob/9d9704cdd8a0e809188577562d8a000da4e3e079/research/conway-99/progress/2026-12-20-rank38-original-fano/README.md) eliminates the latter: u is an integral neutral −4 field, and u mod7 belongs to im Q, the zero-discriminant class criterion. Equivalently, lift its modular old-image coefficient, use Q=9(3I−A)+J, and remove its constant component over Z_(7), since 99 is a unit there. Consequently only the real +3 case remains under rank 38.

For a real +3 lift each positive vertex has at least three neighbors in its own seven-point island. Within that island take a vertex of maximum degree d. Its d neighbors have combined island degrees ≥3d, but at most d+2 floor(d/2)+2(6−d): the neighborhood induces a matching, each nonneighbor sees at most two of it. Hence d≤4. An odd-order cubic graph is impossible, so d=4. Equality forces the four neighbors all to have degree 3, forming two matching edges; the other two vertices must be adjacent, attach to two neighbors each and cannot both cover an already paired edge by λ=1. The four neighbors consequently see exactly one of those two. The negative island has the same shape. The +3 equation leaves exactly one positive-negative edge, joining their unique degree-four vertices. These necessary islands are not themselves claimed to extend to a full 99-vertex graph.
