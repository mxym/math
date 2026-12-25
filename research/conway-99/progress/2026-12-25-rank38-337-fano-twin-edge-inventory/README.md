# One physical 121 per same-positive Fano exchange and a price on both ends of a reflected 121

Zhang, Yongxian

Let E7 be the number of unordered pairs of genuine 337 fields with the same two positive points at half-distance seven. Let G121 count positive-charge, cost-21 fields. With no genuine 024 and no genuine 026, at **any** rank and with 121 and 230 allowed, the unmarked midpoint map is injective:
```
E7 <= G121.
```
For each unordered pair of Fano lines whose common blind set is empty and each of whose supports misses the other's blind set, one can pay at most 90 *doubly used reflection pairs*. In particular on the seven-type face {016,020,121,125,127,226,337}, if G121=2R and F is the number of actual unoriented Fano lines, then F<=2 and
```
E7 <= min(2R, R+90*binom(F,2)).
```
At rank 38 the [seven-colour certificate, 55ba05ff](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4) yields G121<=717, hence R<=358 and **E7<=448**. If F=1 the bound is 358, if F=0 it is zero. The price is on actual exchanges across all positive pairs, not a cap on all short exchanges.

## A single midpoint without recording the old positive pair

A Fano line has two seven-point signed shores, 15 blind sites Z missing both shores, and 70 sites Y seeing one point on each shore and three points of Z. The two 22-cocliques C_+, C_- are Z adjoined to the respective shores. In each same-positive exchange on this line, the [physical midpoint](../2026-12-20-conway-337-common-pair-midpoint/README.md) is a genuine 121 c. The two 337 endpoints are c-1_(C+) and c-1_(C-). In particular knowing c and the unoriented line suffices for the unordered pair; no old roots are required. The five positive sites of c split into the two old roots in Y and three in Z. Its negatives all lie in Y and c vanishes on both signed Fano shores. Its unique positive edge joins an old root x in Y to one of the three points y in Z.

If one c supported different Fano lines, the two corresponding triples in its five positives would meet, hence their blind sets would meet. Use the [cross table a72f90bc](https://github.com/mxym/math/commit/a72f90bce7a837f28b3e0e7d4e54479a7d7dc748) with the [actual Fano spectrum](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). The only possible positive-blind-intersection rows have absolute product 1, 2 or 4; the row of product 3 is not physical. At products 1 and 2 the [24-mark transfers](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) give a genuine 024. At product four with positive blind intersection the associated intersections are (7,7,9,9), and two actual 22-cocliques meeting in 9 give a genuine 026. All three alternatives are impossible here. Thus at most one exchange uses c. This strengthens the [fixed-(c,P) bound](../2026-12-24-fixed-121-fano-positive-pair-single.md) only under the additional no024 assumption.

## Reflection on the actual positive edge

Write d_x=(3I-A)e_x. The [edge reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md) pairs c with c*=d_x+d_y-c on the same unique positive edge xy. The reflection has no fixed point, for at the private neighbors of each end the station sum is -1. A given Fano line cannot support both c and c*: if c uses it with x in Y and y in Z, take one of x's signed-support neighbors t. Then y misses t, c(t)=0, and c*(t)=-1 rather than zero.

For two different Fano lines on this no024/no026 face, the only surviving cross-table rows have zero common blind points and zero intersections between each blind set and the opposite signed support (absolute product zero, or possibly four, but then not the row containing intersection 9). Thus Z_f and Z_g are disjoint, and every site in either lies in the other line's Y. If f supports c and g supports c* then the endpoints of xy include one point of Z_f and one of Z_g. Orient x in Z_g and y in Z_f for a fixed naming f,g. The number of edges between these two disjoint blind sets is exactly 15*3=45. This counts real edges, not modular directions.

For a fixed such edge, count the possible reflected pairs with the f member c, oriented by f. Four different private neighbors of x must have c value zero: its one neighbor in each f-shore, and the two other blind sites of f adjacent to x besides y. The latter cannot be positive because xy is the only positive edge of c, nor negative because the midpoint has all its negatives in Y_f. All four miss y: y is blind to the signed shores, and the blind set itself is independent. They are thus in the twelve-site x-wing of xy. The wing is partitioned into six mate pairs, each with one negative and one zero of c. Hence four distinct bits are fixed, or the face is empty. Distinct reflected directions have distinct projective six-bit words of projective Hamming distance at least two, as in the [unconditional cost-21 edge theorem](../2026-12-21-all-rank-five-direction-cap/README.md). In the remaining two ordinary bits at most two oriented words can occur, since adjacent words are forbidden. There is no further orientation factor: the other member cannot use f. Consequently one pair f,g gives at most 90 reflected 121 pairs with both members supporting an exchange; this is not a charge of 90 per midpoint.

Let D count reflected pairs with both ends used. The number of used 121 fields is at most R+D. The earlier 024 transfers kill Fano angles 1 and 2; in the seven-colour specialization m4<=3G230 also kills angle four. The [rank-free prohibition of three pairwise orthogonal physical Fano lines](../../unpublished-neighbor-sieve/README.md#three-orthogonal-fano-configurations-cannot-coexist) gives F<=2. Applying the bounds above gives the claimed result. Neither a 121 with a permitted pattern nor a pair of Fano lines obeying the necessary table is asserted to occur.

The standard-library replay verify.py checks the finite end of this argument, the filtering of the quoted table (including the nonphysical angle-three row), the bit-word cap for every choice of pinned wing signs, the exact edge and population budgets, and the radius inventory arithmetic. It is not an existence test for a graph.
