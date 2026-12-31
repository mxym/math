# A genuine 020 owns at most one fivefold ordinary square

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), write n5 for the number of actual squares on five ordinary 016 axes and L20 for the number of actual unoriented genuine 020 axes. Then **n5 ≤ L20**, independently of all marker presences, including 024, 026, 121, 226 and 230. This improves the factor two and does not assert that five ordinary occupants are impossible.

## Real configuration

By the [all-dark fivefold square theorem](../2026-12-31-ordinary-fivefold-square-all-dark/), write f1,...,f5 for the occupants oriented alike on the square S, with alternating signed indicator s. Put P=(3I−A)s. All ten mutual products are +4, different occupants agree precisely on S and are disjoint off it, and W=Σf_i−P is a genuine 020 blind to S (no point of S meets either shore). Off S each f_i has eight **wings**, singly adjacent to S, and four further points contributing with their own signs to W. Across the five the latter partition the twenty sites of W, and the wings partition the forty singly adjacent sites of S. No occupant uses a triangular edge cap of S. Each square produces one unoriented W.

Suppose two different squares S and S' produce the same W, reversing all five occupants of S' if necessary to make their W fields equal. By the [two blind square classification](../2026-12-29-all-rank-020-two-blind-square-shapes/) the two squares are disjoint with no edge between them. Both miss the support of W and hence all five lines on S vanish on S', and conversely. In particular every cross pair consists of different axes. The cross matrix M_ij=f_i·g_j, with g on S', has all row and column sums exactly four: f_i·W=4 by its four private W sites, and f_i·P'=7 f_i·s'=0 since Af_i=−4f_i. The [general ordinary product theorem](../2026-12-31-ordinary-square-palette/) permits entries only from {−4,−2,−1,0,1,2,4}.

Write N=Σ_ij max(0,−M_ij). The 20 W stations contribute exactly twenty agreements, one in each of their corresponding cells; elsewhere the only intersections are wing–wing. Since the sum of all entries is 20, half of the wing–wing intersections are oppositions. Each opposition can contribute to only one cell. Thus 2N is at most the number u of physical points singly adjacent to both squares.

In fact **u≤24**. The 16 pairs of roots in S×S' are nonedges, each with two common neighbors. Every possible common neighbor belongs to neither root square and touches either one root (wing) or two (cap) on either side. Thus u+2v+4w=32, where v counts mixed wing–cap and w counts cap–cap points. By the [all-rank blind-square height budget](../2026-12-26-all-rank-020-blind-squares/) every cap of S' is outside W and has height h≥2, whereas Σ max(0,h−1) ≤2 on all outside-W sites far from S. At most two of the four caps of S' can be far from S. The same holds with S,S' interchanged. Consequently at least four cap roles take part, counted by v+2w, so 2v+4w≥8. This proves N≤12 without using finite rank.

## Finite rank discrepancy

Neutral integral fields modulo their pairing radical lie in the [rank-38 six-space of square determinant](../2026-12-20-rank38-337-seven-common-pair.md) over F7. The first five signatures form a nondegenerate basis of their span: their Gram is G=5I+4J over F7, with determinant 5^4·4 a nonzero square and inverse 3I+4J (J is all ones). There is a perpendicular sixth basis vector of norm one. An actual second signature is specified by its five real products v with the first, and a perpendicular coefficient a in F7. Its residue norm 16 and Σv_i=4 give

    a² = 1−3(v·v)  mod 7.

For two different columns (v,a),(w,b), mutual real product four gives

    3(v·w) + ab = 3  mod 7.

In particular two equal lifted columns cannot coexist (16≠4 mod 7). Enumerate all five-tuples of real entries from the displayed seven-symbol set whose sum is four, and all seven lifts; exactly 640 columns survive. Join columns when their pair test passes. Enumerate five distinct columns in increasing order, retaining every five-clique with exact real row sums four. Column order is immaterial; row labels are kept. There are exactly 84 sets: 60 have N=16 and 24 have N=20. Both contradict the genuine bound N≤12. Neither this completeness argument nor the physical budget requires excluding a third square by hand.

Run `python3 -IB verify.py`. Standard library only, no input, solver or network. It reproduces all lifted columns, five-cliques with the prescribed sums, and their signed product multisets.
