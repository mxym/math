# The two remaining positive populations of a ten-odd four-direction square: 8 and 16 necessary types

Zhang, Yongxian

**Claim.** In rank 38, on the L+226 palette, fix one genuine one-negative-cap 226 mother in each direction of a physical square. Let W be the sum of the four mothers minus the sum of its four corner station fields. If W has ten odd sites, no pole, and t=2 or 3 positive sites, its entire 99-site four-corner/four-mother multiplicity table, up to the normalizations in parents.py, belongs respectively to just **8 or 16** listed candidates. This does not assert that a candidate can be realized, that all such squares are absent, or that the palette is excluded. Populations are not numbers of physical squares.

Use the pole exclusion 1ec81cf485f405b8dbadeba92667db04a73e8db7 and the complete wing/far census of c4f0390e69d8af06819f1444c7743143416b702b, 63eab330e6f5eeceb151ad20eb1ae18a8fbf8634. The only change to the latter's initial wing/far enumeration is setting the number of positive odd tips to two or three. In each wing, choose 0, 2 or 4 odd tips; a positive has no negative mother bit, a negative has two of its three available bits. The three-bit tip count is 2+positive_count−odd_count/2. The one-bit counts fill the mother marginal (4 on its own wing, 5 on each adjacent wing, 0 opposite). Far doubletons total 5+half the wing odd count, with each opposite marginal at most 1 and adjacent at most 3. Singleton far counts fill each of the four far negative marginals to 5. The cited adjacent/opposite overlap tests and square relabeling are applied exactly as before: every physical population has a representative; dropping no residual stabilizer duplicates is harmless. parents.py and population.py build all 10662/6768 possible initial tables. The first four classes are the corners and the next four their edge-triangle leaves. The leaves are blind to the odd support, by the actual wing/far template: outside the corners they see only single-negative wing tips and far sites with empty mask. True far negative sites and a mother's own single-wing negative tips are isolated inside its negative shore.

**Two simultaneous integral transfers.** Write P,M for the positive and negative odd sites, O=P union M (size 10), I for W=−2 (size 17+t), a=e(P,M), e=e(O), eP=e(P), k=e(I), and D_S=(3 Id−A)1_S, extended linearly. At site v write o=1_O, w=W(v), h=d_P(v), u=d_O(v)/2. The complete ten-word classification d937b530112328e58fce44bb1b79363815ffbefa gives u in {0,1,2}, exactly 5−e/4 sites with u=2, and the eight induced graph templates used in verify.py, allowing even the redundantly included zero-cross hub template. R=1_P−1_M has the same parity as W, and AR is even; thus the following are actual integral fields, not formal projections:
    
    X=(W−D_R)/2,       q_X=7−t,    X(v)=(w−3ow+2h−2u)/2,
    Y=(D_O−W)/2,       q_Y=3,      Y(v)=(3o−2u−w)/2.

Here W is charge 4 with squared norm 78+4t. Since AW=−4W−8, d_I=4+2w+h−u. Summing incidences as in 33039186a5f8e1c29f1f8bb5999b3923d1ba29b4 gives 2k=4t−10+e/2−a. Use (3 Id−A)^2=21 Id+2J−7A, f·d_v=7f(v)+2q_f, and X+Y=D_M. Expansion gives:

    X²=57+t+2t²−14k,             Y²=117−6t−7e/2,
    2 X·Y=166−28t+7(2eP+a−e).
    2 f·X=f·W−7 sum_O R(v)f(v)−2q_f(2t−10);
    2 f·Y=7 sum_O f(v)+20q_f−f·W.

As X²≥11(7−t), k=0 at t=2, k≤2 at t=3. For t=3, at an I site d_I=h−u≤1 (h≤min(3,2u)). Both ends of an I edge have at least two positive neighbors; one seeing all three would share at least two common neighbors with the other, contrary to lambda=1. Each nonisolated I site thus has (u,h)=(1,2). Use all signs on all eight ten-site templates with the preceding equation for k, without assuming a unique template or any independently chosen signs.

**Exact contradictions.** All charges have mass −11q and squared norm at least 11|q|. In this palette use the known empty shells: positive neutral norm below 14 or norm 16/24/26, absolute charge one at norm ≤21, absolute charge two at norm ≤24 or 28/30. Raw neutral 26 needs the absent genuine 121 in addition to absent genuine 026. For norm 30 charge two, a positive double gives a charge-one translate below 21; a negative double gives charge three of norm at most 33 with a positive coordinate at equality (impossible at absolute mass 33); larger doubles give strictly lower norm. The unit type would be absent genuine 230. The other empty shells are justified in the cited transfer and four-positive census. Against each edge/sign profile some populations admit an explicit forbidden combination of the eight columns and X,Y. We store only its coefficient index and verify it directly.

For other populations run one- and two-station translations of integer combinations of the eight base fields, using exact known coordinates at the four corners and the selected distinct stations. A residual mass exceeds residual squared norm only in an impossible case. Selection cutoffs only drop tests; they never cause rejection. For each actual remaining pair of classes and edge state, independently allow an edge count between zero and its capacity, or the forced endpoint. An edge consumes neighbor-feature rows (1,F,O,P,I) at each end, including both ends within one class. The right sides are the degree, AF=−4F−2q, and the respective unknown incidence sums. For a class i split its N_i vertices according to (u,h) and d_I, respecting the above restrictions. Require the resulting degree/field/incidence equations, exact class sizes, 4 times the number of four-hits plus sum_O u =20, X,Y masses and all sixteen inner products with the base fields. The three quadratic sum rows are, respectively, the sums of

    X(v)²+7·1_I(v)d_I(v),   2Y(v)²+7o·u,   2X(v)Y(v)+7o(u−h).

Their targets are 57+t+2t², 2(117−6t), 166−28t. This single system includes all possible adjacency/sign layouts. Each stored price is checked by ordinary integer arithmetic: its target exceeds the largest price obtainable by independently setting each variable at its appropriate endpoint. No numerical solver is called.

At the remaining 9+17 tables add the three-station tests and exact interval codegree/neighbor-sum constraints of 63eab330e6f5eeceb151ad20eb1ae18a8fbf8634. The local degree/coordinate/capacity here are those of these actual populations. Every triple mask is tested under permutations and type multiplicity, and the 19 projected row coordinates are degree plus eight mother/corner sums at each selected endpoint, and their common-neighbor number. For a given pair state their targets subtract the other endpoint from degree/field sums and require codegree 2−adjacency. Each sign interval follows without independence assumptions; updates that force an empty actual pair eliminate the population. This rules out t=2 index 4132 and t=3 index 221. The other 8 and 16 are *unresolved*.

**Reproduce** with Python 3 standard library and C++17: run both commands from this directory (the optional argument is the worker count). Both compile in new temporary directories; no optimizer, external files, or precomputed feasibility verdicts suffice for a rejection.

    python3 -B verify.py 4
    python3 -B tails.py 2

Totals, listed in mutually exclusive order direct / FIELD / PAIR / integer price / 3-station test / retained, are 3531 / 2750 / 4370 / 2 / 1 / 8 at t=2 and 2981 / 795 / 2959 / 16 / 1 / 16 at t=3. The two scripts print each surviving index relative to the included generator.
