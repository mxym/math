# Complete exclusion of the 3/6 common-center interface

Zhang, Yongxian

On the selected rank-42 determinant-49, unique-extra-123, N=412 face, let q,w be distinct true e=2 oriented 022 fields of product nine sharing their blank center x. **They cannot have three common positive and six common negative vertices, or vice versa. Every such pair must split its nine same-sign intersections 4/5.** This does not exclude 4/5, other products, e<2, different centers, the entire 412 endpoint, rank 42, or the Conway graph itself.

For the last sentence about the split, the [two-axis result](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac) makes z=q−w a unit 026, so there are no opposite-sign overlaps and a+b=9. Put h_q=D_{Pq}−3q+1 as there. The genuine charge-two field h_q−q+w has square 14a−12: h_q²=38, h_q·q=11, h_q·w=7a−27 and z²=26. Its square must be at least 28. Thus a≥3, and simultaneously reversing q,w gives b≥3. Up to sign the only splits were 3/6 and 4/5.

## Exactly which gap is closed

For the hypothetical 3/6 split put A=Pq∩Pw (three), B=Qq∩Qw (six); X,U are the two positive-exclusive eight-sets and Y,V the two negative-exclusive five-sets with lone sites y,v. Of the ten original parameter tuples, the [238](https://github.com/mxym/math/commit/da35e1a32e5b0b8e06697900c46e8a29bcf2d36d), [positive-edge](https://github.com/mxym/math/commit/0c9b99920ab94ac924e25c8f6b383e55a3cff95c), [t=2](https://github.com/mxym/math/commit/a115fb459df02bade715f3b647eb2165697467ba) and [both-optional](https://github.com/mxym/math/commit/592a7ba452d40d450b7be4da9536ae43f144cc24) results leave only **(3,3,0,0,1)**. The complete [single-support nine-site theorem](https://github.com/mxym/math/commit/fb38a9b0c5bb322247d0ab3a71f0126d36097f50) leaves exactly **035566** and **124567** in this tuple. Both are excluded here.

The digits are the six sorted masks of adjacency from B into A={a,b,c}, with bits 1,2,4 for a,b,c. The common positive edge is ab, and c has different matching mates i∈X, j∈U. The actual negative Y–V edges are a perfect matching with y not matched to v. Neither optional X–v nor U–y edge exists. Each lone site sees exactly one of a,b and not c. The [448 theorem](https://github.com/mxym/math/commit/8a1cf2a5d19e542d66fad6b08ee9d502b16d7576) still gives four positive labels T at x, and the two labels of each of y and v belong to T. **We do not assume these two label pairs disjoint** when the optional edges are absent; the four-label stage explicitly allows a positive label adjacent to both or to neither. It checks the graph restrictions only on vertices already present. The remaining unique far H-positive site need not be fitted to obtain the contradiction.

### An illustrative forced four-cycle in 035566

The sole mask-0 vertex B₀ has no A-neighbor; each of the other five has two. If i did not see B₀, the four q-matching endpoints R=A∪{i} would give B₀ zero R-neighbors. By the [complete 2K₂ seed distribution](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) this is type II, and every other negative vertex sees exactly two of R. Yet i has nonzero w-height, and its only potential w-negative neighbors are in B because there is no optional X–V edge. Any such neighbor other than B₀ would see its two A points and i, contradiction. The other axis gives the same for j. Therefore c–i–B₀–j is an induced four-cycle, using both common-neighbor slots of c,B₀. In particular D_A−q−w−d_{B₀} is a true 228: D_A²=67, D_A·(q+w)=42, (q+w)²=62 and (D_A−q−w)_{B₀}=2. The proof search covers 035566 even without explicitly pruning by these extra observations.

### Why 137 first templates cover every 124567 possibility

In 124567 there is a unique mask-4 vertex u in B, adjacent to c. If both single-axis templates make their own fork mates i,j adjacent to u, the edge cu has two triangle tips, impossible. Interchanging q,w preserves the geometry since both optional edges are absent. Consequently **one may put first a template with i not adjacent to u**; retain every second template, including one that also has this property. No assumption is made that all pairs of these templates are realizable. The [single-side theorem](https://github.com/mxym/math/commit/fb38a9b0c5bb322247d0ab3a71f0126d36097f50) counted 137 such choices in all 5,196 supports with both signs. The hash-pinned full support reconstruction, after discarding the 759 previously excluded supports, has 893 eligible templates in this shape and still all **137** permitted first choices. Its common nine-site relative group has order two, yielding 244,682 ordered relative placements (137·893·2). The 035566 shape uses all 375 possible first and second templates and its eight relative automorphisms, hence 1,125,000 placements.

## Full integer calculation

The search is the [preceding both-optional proof's](https://github.com/mxym/math/commit/592a7ba452d40d450b7be4da9536ae43f144cc24) complete reconstruction from 5,196 22-site supports, enumeration of the unknown Y–V matching and 8×8 X–U matrix with true margins, signed integer PSD pruning, and search over all 14 near-label incidence rows and actual partner involutions. Here the optional edges are absent throughout. The only change to `search.cpp` beyond choosing the new parameters is the justified 124567 orientation immediately before traversing the second template; the positive-label reader, full footprint reader, and final covering/matching/minor test are **the same hash-pinned sources**. As before, every spectral rejection is checked as a strictly negative integer quadratic form on the unregularized matrix; floating-point proposals alone never remove a configuration.

| Complete stage | 035566 | 124567 |
|---|---:|---:|
| Relative template placements | 1,125,000 | 244,682 |
| After two successive overlap capacity screens | 253,701 → 253,342 | 47,794 → 43,486 |
| Strict negative integer forms in partial 35-site search | 241,707,921 | 65,668,880 |
| Completed labeled 35-site boards | 1,047,351 | 483,338 |
| Strict positive-label individual / joint negative forms | 41,666,876 / 844,148 | 21,788,408 / 622,130 |
| Boards admitting four positive labels | 19,701 | 13,600 |
| All single-label trials / certified negative / retained | 9,374,611 / 6,911,670 / 2,462,941 | 6,707,524 / 4,984,745 / 1,722,779 |
| Boards with sufficient individual supply | 15,861 | 12,745 |
| Full label-cover search nodes | 26,747,191 | 61,951,951 |
| Candidate covers reaching matching after necessary pruning | 56 | 120 |
| Actual candidate partner assignments reaching rank test | 26 | 44 |
| Assignments not excluded | **0** | **0** |

The cover counts are algorithm states after necessary partner-availability pruning, not all raw integer covers or the number of graphs up to isomorphism. The final rank test is exact. For the 14×35 label-to-station incidence F, physical partner permutation P and known A₃₅, eliminate the 14 independent near-label vectors from the rank-44 centered station Gram. Its residual rank is at most 30, hence so is that of

    K = 24 I + 2 J − 8 A₃₅ − 3 FᵀF − FᵀPF.

Each of the **70** assignments has a nonzero 31×31 minor **modulo 5**, so its rational rank is at least 31. For 035566 the counts by determinant residue 1,2,3,4 are **7,10,5,4**; for 124567 they are **9,12,14,9**. Both lists store the actual graph, incidence, partner involution, and minor row/column indices. Independent standard-library determinant evaluation checks every witness; it never interprets a matrix singular modulo a prime as singular over the rationals.

## Reproduce

Use Python 3.10+ and a 64-bit C++17 compiler supporting signed `__int128`. Supply the two exact files generated by the [5,196-board verifier](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) and the checked-out [both-optional proof directory](https://github.com/mxym/math/commit/592a7ba452d40d450b7be4da9536ae43f144cc24). Run:

    python3 -I -B verify.py BOARDS_DIRECTORY BOTH_OPTIONAL_PROOF_DIRECTORY --jobs 3

`--jobs` defaults to one. Input and predecessor-source hashes are enforced. Each worker streams the 35-site boards, and every intermediate count and the complete multiset of terminal witness records is checked. For only the 70 stored terminal determinants: `python3 -I -B verify.py --minors-only`. This quick option is **not the full proof replay**.
