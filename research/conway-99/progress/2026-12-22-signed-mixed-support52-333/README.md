# Mixed rank-38 signed support at budget 51 and 52

Zhang, Yongxian.

Use the [terminal-six unaveraged sector theorem](../2026-12-22-terminal-six-signed-debit/README.md) and the [support-51 argument](../2026-12-22-signed-sector-support-51/README.md). Write δ=Δ125/2, T=G333 and C=G335 (these are genuine rare-shell counts, not the native 123 variable). Set L=δ+T+C. The first-level active rays are those with nonzero mod-7 coefficient a+3b on the normalized square class (125/333) or c on the other class (335). The following conditional enhancement holds:
* If L≤51 and T≥6, there are no first-level active rays.
* If L≤52 and T≥16, there are no first-level active rays.

In particular when the respective premises hold, C≤6 implies oriented sign balance on each original 335 ray and hence even C. The conclusion is about a+3b and c, not a and b individually.

Suppose first-level support is nonempty with N rays. For every active original ray its 400 compatible maximal planes see local equation requiring score ≥2, where another active ray observed in that plane scores 2 if its projected column shares the anchor's projective column, and 1 otherwise. Individual other-ray total score ≤16, so N≥51. Reserve |a| units from the actual 125 path-end deficit on each original 125 ray and the actual shell population units on the two rare shells. This costs at most L. Each active ray uses at least one unit from one of these three categories. In particular N≤L. If N=L then there is no shared counting across categories or axes, and all 333 marks have separate directions with signed unit coefficient, all original projective rays unmerged. At N=51,L=52 at most one original ray carrying an effective column has anything other than a single ±1 mark from one shell category. This one possibly anomalous ray could combine a 125 and a 333 coefficient and need not have coefficient ±2. There are at least T−2 distinct unit 333 rays in this case.

## Local exact column lemma

Put P,Q,R for the actual signed 125,333,335 blocks of the published four-row identity. Take the four columns and their negatives for each type. After reducing mod 7, among zero-sum triples from these 24 signed columns with mutually distinct projective classes the only unordered type patterns are PPQ,PPR,PRR,QRR, eight triples each. In particular two unit Q columns cannot be in one. Among four pure Q columns (with repetitions permitted), a zero sum always splits into opposite pairs; this also follows from the pure P quartet check since Q is 3P with signed column permutations. The exact standard-library checksum tests the 2,600 mixed triples with repeats and 330 pure Q quartets. Were the local score exactly two with two nonproportional-to-anchor columns, they must be mutually projectively distinct as well: otherwise their sum cannot cancel across the anchor's direction.

Call a pair of unit 333 signed vectors good if their dot is minus their common nonzero norm q. A shared-projective occurrence where their columns exactly cancel is good: the projected quotient vectors are opposites and their sum is in the isotropic plane, so their dot is −q in the original space. A unit 333 anchor can have no bad unit 333 source in a score-two plane containing only unit coefficients, by the triple check (or the sole cancelling tangent case). In a score-three plane of unit coefficients, a proportional partner of score two and an independent partner of score one cannot cancel; one has only three score-one partners. At most two of these can be bad unit 333 sources, since otherwise four pure Q columns would cancel but the anchor has no opposite among them. At score s≥4 the total score from bad partners is at most s≤2(s−2). These statements concern physical selected rays; no relaxed charts are used.

## Summing the bad co-directions

Fix a unit 333 anchor. An eligible second distinct unit 333 ray either contributes score zero or contributes total score 16: a nondegenerate span has 0 or16 common planes of score 1, and a tangent span has eight of score 2. This is exactly the usual polar span calculation. Put e=N−51. Sum of deficits of individual other-ray totals from 16, plus sum of per-plane surpluses over score two, is exactly 16e (each sum is nonnegative).

If all columns are pure unit (N=L), a bad 333 partner that contributes zero costs deficit16; otherwise its 16 scores charge at most twice the aggregate per-plane surplus, because of the local score bounds just proved. Hence the graph of bad unit 333 pairs has maximum degree at most 2e. When e=0 all T unit 333 rays are mutually good. When e=1, T≥16 gives at least 6 mutually good vertices, by selecting one vertex and deleting its bad closed neighborhood of size at most3 each time.

In the remaining case N=51,L=52, every score total is exactly two and every other source contributes exactly16. At a plane with a bad unit 333 mate of the anchor, the mate must be nonproportional, since a sole cancelling proportional partner is good. The only remaining partner must be anomalous; if all three were unit, the local two-Q triple would be impossible. The one anomalous ray shares at most16 eligible planes with the anchor. Every bad 333 mate needs 16 different planes among these, and two bad mates cannot occupy the same plane because the anomalous ray plus both would score at least three. Thus there is at most one bad mate. At least T−2≥14 unit 333 rays then give at least six mutually good ones.

Finally six mutually good vectors have Gram 2q I_6−q J_6, which has nonsquare determinant 5q^6 modulo 7. They would be a basis of the rank-38 six-dimensional minus space, whose determinant over F_7 is square. This is impossible. Apply it in the e=0 all-unit case too if T≥6, proving both statements.

These are signed-coordinate restrictions, not numerical endpoint exclusions. In particular for a trial shape T=17,C=3 the signed support theorem now forces δ≥33 (since C=3 is odd and at most six), but not the exclusion of all δ for that same B value.


Run `python3 verify.py`; the four mixed triple counts and the ten pure quartets were also independently enumerated in a second implementation.
