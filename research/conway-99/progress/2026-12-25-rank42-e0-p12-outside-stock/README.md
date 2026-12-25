# A unique nine-site core, 24 outside inventories, and a forced external double neighbor

Zhang, Yongxian

Work in the [selected rank-42, no-Fano, determinant-49 N=412 endpoint](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac), with one extra 123. Let q,w be true two-matching-edge 022s at product nine, sharing their unique blank center x; orient their common signs A and B to sizes 4 and 5. Write X,U (size 7) for q,w-only positives, Y,V (size 6) for q,w-only negatives and K=A∪B∪X∪U∪Y∪V (size 35). This result concerns **only** the layer
```
e_z=0 for z=q−w,    E(A)=1,    E(B)=0,    p=E_directed(P_q,P_w)=12.
```
No full sublayer, 4/5 interface, endpoint, rank or graph is excluded.

## One physical core suffices, both halves still need to be joined

There are no X–X,U–U,Y–Y,V–V,X–V,Y–U edges, as the signed shores X∪V and U∪Y of z are independent. Each q/w signed shore has two internal matching edges, so on A precisely three sites belong to that positive matching, on B precisely two belong to the negative matching (in each case separately for q and w). The [two-axis incidence identities](https://github.com/mxym/math/commit/ef5920fdc01ff1e0300caca96a7765bbc1404dfe) give E(A,B)=13, E(X,U)=8, E(Y,V)=4. Equivalently for m=0 at general d_A,d_B, E(A,B)=24+d_A+d_B−p. The total B-degree of X is 9, and total A-degree of Y is 6; on each of these sites the respective degree is 1 or 2, the height on the other axis. These rules are symmetric between q,w.

The [5,196-board classification](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) and [759 previous individual exclusions](https://github.com/mxym/math/commit/255225aa8c5ebf4b11efc8f82c00cecfa7ec70b6) leave 4,437 possible 22-site supports. Try both shore orientations and all A and B subsets with those sizes, matched-endpoint counts and degrees. There are 4,247 one-side records. Minimizing the common nine-site lower-triangle edge word over permutations of the four positives and five negatives gives exactly **one** word, 1435920608. Its two automorphisms yield 8,494 named one-side records. All positive/negative preserving name identifications are included; no choice of exclusive-edge matrix, unlabeled multiplicity or graph existence is implied.

Number the positive sites 0,1,2,3 and the negative ones 4,...,8. The unique internal A edge is 2–3, B is independent, and the four A-to-B rows are
```
0: 6,7,8       1: 4,5,7,8       2: 5,6,8       3: 4,6,7 .
```
There are 72,148,036 ordered named pairings. At a pair i,j in the core, let cap(i,j)=2−[i~j]−|N_core(i)∩N_core(j)|. Add the counts of their common exclusive neighbors from each 22-board; they must total at most cap. This leaves **7,069,540** ordered named pairings. Counts are of records, not isomorphism classes of complete graphs.

## Complete 90-point inventory before using the two 022 shores

For an exterior site v write S=N(v)∩(A∪B), a nine-bit mask. Each pair in S needs positive residual cap; for each core site i require |N_core(i)∩S|+[i∈S]≤2. Of 512 words exactly 48 pass, of sizes 0,1,2,3,4 with multiplicities 1,9,23,14,1. Let n_S be their populations on the 90 points outside the nine-site core. All counts are nonnegative integers and satisfy
```
∑_S n_S=90,
∑_{S contains i} n_S=14−deg_core(i),
∑_{S contains i,j} n_S=cap(i,j).
```
These equations have exactly **416 solutions**. To check exhaustiveness enumerate counts of the 15 masks of size at least three, each bounded by the remaining capacity of all its pairs. Two-site populations are then forced by each pair equation, singletons by each site equation and the empty mask by the total. In every solution masks {1,7} and {1,8} occur **exactly once each**, not merely at most once. No solution is asserted realizable.

Every pair of A sites has already exhausted all common neighbors inside the core. Hence each exterior site touches at most one A and the eight occurrences of A sites as distance-two labels at x are **all on different labels**. No exterior site touches more than two B: at a site in X or U use the other axis's height bound, at a Y or V use its own negative matching, and elsewhere use either exterior height bound (x is blank). Thus masks with three B sites disappear, leaving 384 inventories.

From each surviving inventory subtract the actual nine-bit masks of the two exclusive 13-sets together with the zero mask at x. In the 7,069,540 retained pairings only **24 of the 384 inventories** remain usable anywhere. The 8,494 individual named records yield 488 distinct 13-site histograms (positives and negatives distinguished); their multiplicities are retained in the second checker. Subtraction leaves 63 sites and at most four inventories per pairing; subtraction alone does not eliminate an entire pairing.

## A single physical external vertex is forced

The B-pairs with a remaining common neighbor are exactly (4,5),(4,6),(5,6),(5,7),(4,8), each with capacity **one**. Since no outside word has three B sites, these five tips are five different exterior sites. The seven X sites have B-degrees 1 or 2 totaling 9, so exactly two of them take a double pair. Two more come from U and none from Y or V. **The fifth point o is the unique B-double outside the entire 35-site K**. It is not x. Its q and w heights are both two. If it touches a=0 or 1 common positive, it has precisely 2−a neighbors in each of X and U and none in Y or V. Its near-or-far status relative to x is not prescribed. Consequently all 62 remaining exterior sites after removing K,x,o have at most one A and one B neighbor: their exact 5×6 cell (including 'none' in each dimension) is defined.

## A common transportation bound on the two high sets and the near labels

Write H_q(v)=|N(v)∩P_q| (and similarly for w). Let O be the 63 sites outside K and x. On O the true binary indicators are k=H_q−1, l=H_w−1, n=[v~x]. Their sums are 24,24,14: a true two-edge axis has 26 high exterior sites, of which two are the opposite positive exclusives and none the opposite negative exclusives. (In this layer Y and V each have exactly one A neighbor.) Each of the 14 labels has height 1 or 2 on each axis, with total 22 on each, so Σkn=Σln=8. For every named core site i,
```
∑_{v∈O, v~i} k(v)
 = 12[i∈P_q]+22−H_q(i) −∑_{v∈K, v~i} H_q(v) − |N(i)∩O|.
```
This follows from A_graph²=12I+2J−A_graph. The values H_q on K are known from both side records without specifying their remaining cross edges: on q-positive it is its matched flag; on q-negative it is four plus the flag; on the opposite U its B-degree, on V its A-degree. The analogous equation holds for l. Each named site has exactly two near labels, so all nine n-margins equal 2. Also
```
∑_{v∈O} k(v)l(v) =167 −∑_{v∈K} H_q(v)H_w(v)
```
since the full H_qH_w inner product is 12·4+2·11²−12=278; x contributes zero and the 1,k,l offsets total 111 on O.

At o both high indicators are one. Remove o and try both possibilities for n(o). On the remaining 62 sites each indicator must be a selection from the same bounded 5×6 integer table, with the above row and column margins minus o's contribution. For capacities M_ij and margins r,c of the same nonnegative total, the exact bounded-transport criterion is ∑_{i∈I}r_i≤∑_j min(c_j,∑_{i∈I}M_ij) for every row subset I (the elementary integral max-flow/min-cut condition). Apply it separately to k,l,n. For any two selections and any row, their intersection is at least max(0,r₁+r₂−row size) and at most min(r₁,r₂); sum these bounds over rows and also over columns. The exact three target pair intersections above must all lie within those ranges. These are necessary criteria, **not a claim of joint feasibility of all three selections**.

The high-set margins eliminate 67,464 named pairs (7,069,540→7,002,076). The pair-intersection intervals leave **7,001,004** named pairs, spread across 24 formal stocks. In this surviving necessary projection 11≤|{v∈O:k(v)=l(v)=1}|≤15. The exterior double point and the actual incidence constraints are what the projection encodes, not an enumeration of full graphs or a final contradiction.

## Reproduction

Run `python3 -I -B verify.py BOARDS_OUTPUT BOTH_OPTIONAL_DIRECTORY` with standard Python 3.10+ and a 64-bit C++17 compiler. BOARDS_OUTPUT is the 5,196-board verifier's output, BOTH_OPTIONAL_DIRECTORY the [both-optional proof directory](https://github.com/mxym/math/commit/592a7ba452d40d450b7be4da9536ae43f144cc24). Input hashes are checked and the 4,437 boards rebuilt. No LP solver, nonstandard Python package, numerical approximation or external network is used.
