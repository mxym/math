# Only the path-plus-six-cycle host remains for nine ordinary Fanos

Zhang, Yongxian

**Theorem.** In Seidel rank 38 over F7, without signed-unit 018, 026 or 125, if nine ordinary unoriented Fano lines occur, orient them coherently. The graph of product-four pairs must be the disjoint union of a three-vertex path and a six-cycle. This is a necessity, not a realization or the exclusion of nine. It covers both no-125 supports of the fourth branch. The earlier three-host theorem is ae454255c51af71f00c1bc13ce47d353a08a3c20; its ten-heavy host 2 was eliminated in 200d6f38a051dbd31d0da4e97bf719d791d74d66. Here we remove the nine-heavy host 7.

## Physical reconstruction

For host 7 root 0 is isolated; the heavy edges are 17, 26, 28, 34, 36, 45, 57, 58, 67. On its other eight vertices each degree-three root has three pairwise light neighbors. Thus its three distinct squares meet pairwise in actual edges, all occupying one common positive or one common negative, not both (else three light Fanos on an edge). The resulting 0/1/3 versus 0/2 shore rule is as in the previous host proof. Enumerate all high-root polarity assignments, all same-shore masks with each root repeated seven times and each pair exactly once (light) or twice (heavy), respecting the signed heavy–light closure and the 14-neighbor bound. Pair complementary assignments on the two shores. There are 30 eight-root boards after simultaneous reversal. Restore the isolated mark by all exact partitions of the eight core indices into already occupied same-shore site masks under that new mark, plus enough new sites for a total of seven. The 13,588 full boards retain 3,950 after the actual degree, shared-point, square and common-neighbor checks. Quotient only by the four heavy-graph automorphisms and simultaneous reversal: 1,030 literal representatives.

All crossing pairs sharing two marks are edges. Inside each mark the actual 7-by-7 bipartite incidence matrix must be one of the 151,200 labelled copies of the complement of the Fano plane. Remove a design only for conflict with required/forbidden edges, with its per-root shore degree limits including already forced neighbors outside it, or the two-common-neighbor bound. Propagate edges common to all remaining designs. This exhausts 839 boards. Another 182 are excluded by the same integer-price method as the ten-heavy host: unknown edges/degree capacities, signed field equations and upper bounds at every named site, exact overlap of forced neighbor lists without double counting, and identification of all independently chosen root-design edge marginals with one common graph. The standard-library verifier reconstructs every inequality and validates a positive integral strict gap for every board.

## A real count not given by the signed field equation alone

For distinct coherently oriented Fanos i,j there are exactly **five** physical edges from their positive shores to one another; likewise for the negative shores. At the seven positive sites of j, respectively k=1 or k=2 lie in i's positive shore (light or heavy). None of these sees a positive neighbor from i, since that shore is independent. Among the other 7−k sites of j's positive shore, exactly one is in the blind set of i in the light case and none in the heavy case. This is the no-026 signed two-Fano incidence table used in the nine-host theorem (one blind contact on each shore for a light pair, none for a heavy pair). Every other site has one positive neighbor of i. Both cases therefore give 5. There is no overlapped edge to count twice: an endpoint in both positive shores cannot see any other vertex of their union. The negative count follows by reversing every sign. With these exact extra rows, eight more representatives have strict integral box-price contradictions.

## The last literal board

At board 181 there is a site carrying all eight nonisolated roots, coherently on the same shore, and it has a forced edge to a supported site of root 0 (the opposite site shares at least two core marks). Hence root 0 is not blind here, nor are the eight roots present at the site. Set v=(0,1,1,1,1,1,1,1,1), up to simultaneous reversal, u=|v|, t=9u−4. The actual signed/unsigned Bessel inequality reads

vᵀ(2h)⁻¹v + tᵀC⁻¹t/126 ≤ 4/9,

where h has diagonal 7, light pairs +1, heavy +2. C has diagonal 35, light pairs −1, heavy −10. For this signed word the left side is 296486/593505, exceeding 4/9 by 3634/65945. Thus the last board is impossible.

Run `python3 verify.py`. No solver, numerical package or external input is needed. Expected output: PASS all 1030 real mother boards: [839, 182, 8, 1]. The unopened path-plus-six-cycle host has eight heavy pairs and therefore requires at least sixteen genuine 228; the theorem does not remove it.