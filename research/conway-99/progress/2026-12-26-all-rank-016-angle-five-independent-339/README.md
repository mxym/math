# An actual independent 339 for each angle-five 016 pair and the resulting global prices

Zhang, Yongxian

**All ranks, no missing colors.** There is an injection from physical unordered pairs of true 016 lines of absolute ordinary inner product five to positive-charge, signed-unit 339s whose three positive sites are independent. When the two lines lie in the same original projective residue bucket, the target is an original-native 339 of this very type, not an arbitrary element of the raw native 339 shell.

Orient the two fields f,h so that f·h=5. Their difference has cost 22 and must be signed-unit (the neutral cost-at-most-24 lemma), so they overlap on exactly five sites, all agreeing. No four common sites can carry the same sign. Otherwise orient them positively, put P equal to the four sites, and let d=3I−A. The sites are independent in the positive shore of f. The charge-four field d1_P−f−h has square 116+42−112=46 and sum −44, but has value +1 at each of the four sites. Each such coordinate contributes two to the square plus sum; every integer coordinate contributes nonnegatively. This is impossible.

Orient the resulting 3+2 split uniquely with three common positives P. Then
     
    w=d1_P−f−h,     w²=81+42−84=39,    sum(w)=−33.

At each of the three independent marked sites w=+1. These spend all six units in w²+sum(w), so everywhere else w is 0 or −1. Its positive set reconstructs P without any multiplicity factor. Next the actual field d1_P−w=f+h determines its unordered pair of signed 016 summands by [all-graph Sidon](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-all-016-sidon). This proves global injectivity, not just uniqueness at a fixed root. A literal triangle is never one of these targets.

For the common-projective-bucket pairs orient both residue representatives equally. The two possible ordinary off-diagonal products are +2 and −5. For the latter, the orientation chosen by the construction has opposite residues, so f+h and w are original-native. The independent native 339 stock is exactly 98406 times native atom 1023: an unordered independent triple admits 98,406 choices, and the displayed positive marking, which exhausts the coordinate budget, recovers the triple exactly. The station label is [T0,C,(-6,72,2,2,2)] at charge 3/square 39 with (1,1,1) on the triple; add the constant vector +1 to obtain that tag. Equivalently use the [earlier direct independent-unit 339 expression](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-21-native-unit339-or-actual135-joint). For the above angular coefficient the original and full-source distinction is essential; using an undifferentiated raw 339 bound would be weaker.

## Rank 38 global consequences

Write n and T for counts of unoriented true 018 and 026, B for the number of true positive-charge 337, H for the number of actual bad 337 (with a missing common negative cap), and M=B+T. No missing raw shell is assumed. The new bounds are:

| Scope | Required stocks |
|---|---|
| All four branches | M+32n≥58181; M+100n≥58216; M+400n≥58353; M+1400n≥58453. Also B+2T+31n≥68997 and 11B+H+60T+280n≥745473. |
| No true 018 | M≥60375; B+2T≥76524; 11B+H+60T≥841758. |
| No true 026 | B+45n≥69063; B+125n≥69446; B+400n≥70053; B+1600n≥70270. |

In particular the entire fourth branch n=T=0 now needs B≥76524; its previously proved upper bound 101092 is not changed by this calculation. No whole branch is excluded. The old M≥59985 for n=0 has increased by 390 integer levels. The unconditional B+2T+31n≥64859 has increased by 4138. H is the marked-026 count 2860704·atom2813 (the bad 337 count), not the total number T of 026s.

## A second graph-wide count using one common same-shore pair

Let s(P) be the number of true 016 lines containing the two nonadjacent points of P on a common shore. Sum s(P)=56D over the 4158 nonadjacent pairs, where D is the number of unoriented true 016 lines. Each pair f,h of parent lines contributes, for each of the four signed overlap cells of size c, exactly c(c−1)/2 to the sum of binomial(s(P),2). If a cell contains two marks P, sign the parents so they are positive there and set v=d1_P−f−h. Then v(P)=+1,+1 and v²=26+2 f·h. Every integer charge-two field has square plus sum ≥4 when two positive sites are specified, hence the figured value f·h must be nonnegative. Three same-sign marks require f·h≥5 by the same charge-three budget. Four require f·h≥8 by the charge-four budget (angle eight is already impossible).

At products 0,1,2 the charge-two costs of v are respectively 26,28,30. No positive double can coexist with its two marked +1s, and a negative double at z would make v+d_z a charge-three field of cost at most 33 but with a positive site (if v_z=−2); larger negative values give cost strictly below 33. Thus v is unit, with two, three or four positive sites. From v and the chosen positive pair P we recover the unique f,h by Sidon. All sources at each of these three angles therefore cost at most G226, 3G228 and 6G230 physical flags, respectively; the factors mark positive pairs within a single target. At absolute angles 3,4,5,6, the difference is unit (angle three uses the earlier true-026 theorem); the common cells have sizes (2,1),(2,2),(3,2),(3,3), respectively. Absolute angle seven was previously excluded, and eight is also excluded. Thus for any integer k≥0,

    56kD − 4158·binom(k+1,2)
       ≤ sum_P binom(s(P),2)
       ≤ G226 + 3G228 + 6G230 + b3 + 2b4 + 4b5 + 6b6,

where bj counts actual unoriented 016 pairs of angle j. This physical two-site price is independent of the first injection. None of the thirteen projected scalar values in the table requires this additional inequality; we do not assign it a numerical gain not supported by the certificates.

## Exact replay

Use the [native bucket pricing package](https://github.com/mxym/math/commit/d3b5db04020326dcdf55c70a47ca21445c3bcc04) source inputs, and run:

    python3 -IBu verify.py ATLAS_DIRECTORY BASE_PY SOURCE_TAR_GZ ATLAS_PYTHON

The verifier rebuilds the 8428 finite projective norm-two points and four positive kernels. In the degree-zero angular row it can now cap the same-bucket negative pairs by the actual independent-native 339 atom and the positive pairs by the distinct native 028 differences. The new 339 cap is the only previously unavailable row which has positive multiplier in the reported improvements. The verifier separately regenerates all 526 unrestricted, 525 no-026, and 514 no-018 settled scalar histograms, and checks all thirteen exact rational identities in 221 original coordinates. The four published input parameters are unchanged; the source inputs use the same integrity checks as the previous checker. No floating point is used for this verification.
