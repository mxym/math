# Physical radius-fourteen source keys and their reverse width prices

Zhang, Yongxian

Work on the residual rank-38 seven-family face 016,020,121,125,127,226,337. Fix a physical nonadjacent positive pair P and a real signed-unit 028 *line* f. At most **seven** co-positive unordered 337 pairs on P have this exact difference line; at most **six** if f has nonzero original seven-residue. At six in the latter case their disjoint-token graph must consist of two four-cycles sharing an edge (the theta graph of path lengths 1,3,3). This is an upper bound, not an assertion of realization.

In the reverse direction, the number of physical switch rectangles whose sides exchange 14 and 10 or 14 and 11, with the 14-side difference an **original-native** line, satisfies

    R_native(14,10) <= 5 E10 / 2,     R_native(14,11) <= 3 E11 / 2.

Here E10, E11 count actual unordered co-positive 337 pairs across the graph, not lines. In particular, if n(P,f) counts realizations as above, then

    sum_(P,f native028) binom(n(P,f),2) <= (5 E10 + 3 E11)/2.

The count includes all P once for every true pair with that pair of roots. It does not multiply a single global stock by the number of possible root pairs. It does not bound a single isolated use of a native line on each of several different P, or rule out the face.

## Forward records

Orient f once for bookkeeping and write each unordered realization as the uniquely ordered pair b,b+f, with b negative on the positive f shore. By the [no-genuine-026 transfer](../2026-12-20-unit-26-37-transport.md), the two hats of P are negative; each 12-site private wing has eight negatives. For a fixed difference of radius r and root heights h_p,h_q (both shores have the same height at a root), use the [true token encoding](https://github.com/mxym/math/commit/8fc5fd32fec30917ac6030ad5f3c096c6482a583). On a residual private site record omission from the common negative set, and on a residual far site record inclusion. Put a=4−h_p, b'=4−h_q. The three available blocks have sizes 4+2a,4+2b',87−2r−2(a+b'); token occupancies are a,b',25−r−a−b'. Their signed indicator y has private positive and far negative entries. Differences of base fields are exactly differences of these signed token indicators, so (A+4I)y is common to the whole key. Every true token set specifies its physical pair uniquely.

At a 14-key there are 11 tokens. Two different records must exchange at least 7 by the neutral minimum; at most 11. Exchange 7 on the variable tokens would make a parallel Fano rectangle of width 14 on the fixed difference, impossible by the [Fano rectangle width theorem](../2026-12-21-337-fano-rectangle-width.md). Disjointness of the two switch supports follows because the tokens avoid the fixed axis support. Eight forces 230; nine gives true 018. Thus the variable exchanges are precisely in {10,11} and intersections in {1,0}. For m such records write Γ for the graph of disjointness (i.e. r=11 sides). Every token at station x of multiplicity v uses binom(v,2) one-point intersections. Inside any block the minimum sum of these binomials at total s across n positions is n*binom(q,2)+tq, s=nq+t. Exhaust the 15 unordered (a,b') profiles. The maximum possible number of edges of Γ is 7 at m=8 and 11 at m=7. No other physical assumptions enter those two figures.

The centered physical b fields have original finite norms 5; their products are 5−10 or 5−11 at the two distances. Their Gram over F7 is **3I+2J−A_Γ**. The six-dimensional original space has square determinant [as proved here](../2026-12-20-rank38-337-seven-common-pair.md). At radius 14 the original f class is isotropic; if nonzero all these fields are perpendicular to it since each b·f=−14. Divide its perpendicular by the radical: the resulting regular dimension-four space has nonsquare determinant (remove one hyperbolic plane from the square six-space). Thus Gram rank is at most four in this case; if four the nondegenerate discriminant must be nonsquare.

The checker enumerates **all labelled graphs** on eight vertices with ≤7 edges, and every Gram has rank ≥7. On seven vertices with ≤11 edges all have rank ≥5. These establish the two ceilings by taking subfamilies. For six records on a nonnative key, exhaust all 32,768 labelled graphs without a combinatorial edge cutoff. The rank and determinant conditions leave exactly 180 labelled graphs; a direct loop over at most 6! permutations verifies that each is the theta graph above. Consequently there are exactly eight radius-ten and seven radius-eleven rectangles inside that key if equality occurs. The original f-orientation was arbitrary and reversing it merely exchanges the two field rows, not Γ.

## Reverse counting for native 14-sides

Fix instead a physical short line g of cost 20 or 22, common P, and orient g. Partition its unordered realization records, each written c,c+g uniquely in this orientation, by the original residue of c. When two records lie in the same bin, the difference of the first endpoints is original-native and supported on the variable tokens. The nonzero native neutral minimum is 28 and its cost is divisible by 14 (native norm divisible by seven, and a neutral integer vector has even cost). A token set has 15 or 14 positions respectively, so the only possible actual exchange between members of a bin is 14. In particular two token sets intersect in exactly one position for g of cost 20, zero for cost 22. Conversely any native-14 rectangle appears in one such bin for its specific short difference line. This is true whether or not the short axis is itself native.

For 15 tokens with intersections one, the same block equalization excludes seven members for every profile, hence bin size ≤6. For 14 disjoint tokens it excludes six, and five requires a=b'=1. In this last case each y has two private +1s and twelve far −1s, sum s=−10. All five supports are disjoint, so their sum Y has square 70. Give each 99-vector its orthogonal decomposition into constants, the 3-eigenspace of A, and the −4-eigenspace. For Z=(A+4I)y, the 3-projection of each y is identical. Its square is therefore at most one twenty-fifth of the nonconstant square of Y:

    ||Z||² <= 324 s²/99 + (49/25) (70−25s²/99).

On the other hand (A+4I)²=28I+7A+2J, so ||Z||²=592+14(e_private+e_far−e_cross), where the three edge numbers refer to the two private and twelve far token subsets of that record. Combining the inequalities forces e_cross≥13. Each of the two private tokens is zero in the true 337 and has precisely one positive neighbor (its root), so has seven negative neighbors. In that root's neighbor matching, the mate of the private zero must be negative: **the absence of genuine unit 026** forbids a triangle with a positive and two zeros, by the cited 026–337 transfer. That mate is a near site, leaving at most six far negative neighbors. The two private points therefore supply at most twelve edges to the negative far tokens. Contradiction; bin size ≤4.

At a short key, a bin of m records forms binom(m,2) unordered rectangles; it is at most 5m/2 or 3m/2, respectively. Summing the bin populations counts each physical short source edge exactly once, not its two orientations. Conversely at any native 14-key two different records give exactly one of these rectangles, and its side lengths identify the 14-key uniquely. This proves the global counts above.

Run `python3 -B verify.py` with Python 3 and a C++17 compiler; the verifier checks the full finite matrix domains, the exact block balancing and the real projection inequality, with no downloaded input and no numerical optimization.
