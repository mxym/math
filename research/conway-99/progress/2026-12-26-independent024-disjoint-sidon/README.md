# The 024 companions of double 121 edges are disjoint from all 016-pair axes

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2), an unoriented 024 companion of two distinct genuine centered 121 directions at the same edge cannot be a signed sum or difference of two genuine 016 fields. This is independent of rank, the absence of any marking, positive-site coverage, and the number of native 123 fields.

Write b4 for the number of unordered pairs of 016 lines at absolute ordinary product four, L024 for total unoriented norm-24 neutral lines, and G121 for the oriented 121 inventory. Let d count physical edges carrying two centered directions. The [all-rank 016 Sidon theorem](../2026-12-24-all-016-sidon/README.md) gives b4 distinct norm-24 axes. By [two directions per edge](../2026-12-21-all-rank-two-direction-cap/README.md) and [the unique inverse for each independent 024 companion](../2026-12-21-orth121-independent024-price-one/README.md), double edges use 2d distinct lines, and d≥G121/2−693. The theorem makes these two sets disjoint. Thus

    b4 + 2d ≤ L024,     b4 + G121 ≤ L024 + 1386.

More precisely the new disjoint set consists of 2d genuine signed-unit 024 companions. The conclusion remains valid if the original Sidon census includes nonunit axes: they already cannot coincide with a unit companion. This is not by itself an exclusion of a graph.

## The cancelled set and its two full 016 decks

Choose orientations so that v=f−h is the charged unit 024. The fields f,h each have norm 16 and f·h=4. As v is unit, all common support signs agree, and exactly four coordinates cancel. This set T has two positive and two negative sites. Indeed, suppose three have the same sign; after reversing signs take these three as a positive set P. Their shore is independent. For A the graph adjacency and K=3I−A, K²=7K+2J, so the squared norm of K1_P is 81 and its product with f+h is 42. Then K1_P−f−h is integral of sum −33, norm squared 81+40−84=37 and equal to +1 on all three points. For an integer w, ∑w_i(w_i+1)=4 permits at most two positive coordinates, contradiction.

The [signed 016 deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701) has two independent shores of size eight, with four neighbors at every support site, and row masks 53,77,83,106,154,166,169,212. The deck is isomorphic to its transpose (checked by seeds.py). Let S=supp(v), the two sets of twelve noncancelled sites of the decks. Between the exclusive parts a site in f can join a site in h only at equal original signs, since v has two independent shores. A site has precisely as many cross edges as its old degree on T: the original four neighbors in its deck are replaced by four neighbors in S, so only the neighbors lost to T need replacing.

Label the shared sites 0,1 positive and 2,3 negative. Enumerate all ordered injections into each complete 016 deck, up to actual signed deck isomorphism; seeds.py constructs all eight isomorphisms by testing all permutations on one shore. There are 392 orbits. Match two decks whose labelled common block has the same induced adjacency and allow swapping whole copies (reversing v). This gives 5412 seed gluings, not an assumed global graph symmetry. Enumerate all cross edges of the required signs and degrees (0,1,2), rejecting when a determined pair exceeds its common-neighbor quota 2−Aij. The full pass starts with 407 viable seed gluings and gives 423630 full 28-site boards before the dark tests.

## Distinguishing the charged edge and its cap

We use explicitly the [previous all-rank companion geometry](../2026-12-21-orth121-independent024-price-one/README.md). In S there must be two alternating anticomplete induced six-cycles Z,W and twelve contacts C, each with one neighbor on each six-cycle. The contacts form cycles of lengths divisible by four with endpoint allocation 0011 up to phase, giving six contacts (three per sign) to each endpoint of the principal edge. The second companion g, after choosing its sign, equals v on Z, −v on W, and vanishes on C. Its remaining twelve nonzeros are exterior wings of v-height one. The v-height of a v-zero is its number of positive v-neighbors, equal to its negative count. Endpoints have height three; their common cap has height zero; all other v-zero neighbors of an endpoint have height one. Hence the generator need output only boards admitting this geometry. There are 416. Although its fast preliminary screening stops once a decomposition has been found, verify.py recomputes **all** valid six-cycle/wing decompositions of each output adjacency; the first witness is not used in the proof.

For t in T its v-height is 4−deg_T(t)≥2: the degree in S is 8−2deg_T(t), by summing the four neighbors in both decks. No point of T can be a wing or cap; all have g=0. If endpoint p belongs to T then deg_T(p)=1, and the shared neighbor of p must be the other endpoint, since no other v-zero of height ≥2 neighbors p. Otherwise both endpoints are outside the entire 28-board, and neither has any neighbor on T. In the exterior case f and h vanish on an endpoint; their evaluations on its contacts must sum to zero, since all their nonzeros lie in the two original decks. Branching on these two cases and rejecting edge quotas gives 3048 geometric allocations, then 416 exterior-root boards and four shared-root boards.

## Integer projection, then a missing common neighbor

The negative-eigenvalue projection satisfies 63P=27I−9A+J. On the old coordinates form the three fixed evaluation columns V=(f,h,g). Since v⊥g, f·g=h·g=a. Both products are known from the board, as the first two fields are fully supported there. The full Gram is

    Γ = [[16,4,a],[4,16,a],[a,a,24]],   det Γ = 5760−24a².

A necessary semidefinite condition is det(Γ)(27I−9A_old+J)−63 V adj(Γ) Vᵀ ≥ 0 (quadratic-form order), because it subtracts only the projection onto these three fields. The determinant is verified strictly positive. We use exact fraction-free elimination, allowing zero pivots only when their remaining row vanishes. Sixteen boards survive, all exterior-root. Append the unique common cap. It is outside S and T, joins both endpoints, and may join any sign-balanced subset of T since f=h=0 there. All six balanced masks are tested. Forty of 96 choices respect old pair quotas, sixteen pass the enlarged three-column projection.

For each last board, test the still-needed common neighbors of the positive shared pair or the negative shared pair. Every new vertex has f=h=0. In either individual 016 deck it meets equal numbers t of positive and negative sites, with t≤3: its two-walks to the eight positives total 16−t, and its t negative neighbors already contribute 4t, so 5t≤16. Enumerate all masks of up to six sites in each deck, retaining equal signed counts and both sites of the chosen pair. Join the two masks only with the same restriction on T. Prohibit a pair in the column already at its old quota. For each old site i require that its old neighbors in the joined column, plus its own column bit, total at most two. It is safe to forget prospective incidence to the new endpoints and cap: their f,h vanish, and omitting their bits only weakens this upper test. For each of the sixteen boards at least one same-sign shared pair is strictly below its common-neighbor quota but has no exterior column satisfying even these weakened tests. This is the final contradiction.

## Reproduce from scratch

Python 3.10+ standard library and a GNU C++17 compiler suffice. No solver, cached layouts, floating-point arithmetic, or elimination of unexamined cases. Run from an empty work directory containing the three source files:

    python3 -IB seeds.py
    g++ -O3 -std=c++17 boards.cpp -o /tmp/conway-independent024-board
    /tmp/conway-independent024-board < b4comp-boards.txt > /tmp/conway-independent024-hits
    python3 -IB verify.py b4comp-boards.txt /tmp/conway-independent024-hits

The generator checks 5412 seeds, 407 initial gluings, 423630 full bridgings, 416 retained supports. Final counts are 3048 / 420 / 16 / 40 / 16, followed by zero unresolved.


An independent clean replay of the complete final sources reproduced all coverage counts and all sixteen terminal missing-column contradictions. All arithmetic tests were exact.
