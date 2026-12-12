# A rank-four radical exterior forces a larger interior rank

**Zhang, Yongxian.** Independently reviewed research note, 2026-12-12.

## Statement

Let S be a binary Sidon subset of F₂¹² of size77 with maximum affine eleven-section 45. Choose a true width45 hyperplane H whose normal is not in the radical of the centered ambient quadratic polar form. Let A=A45 be the inside bank and B=B32 the exterior, in the same genuine eleven-coordinate chart. Normalize their XORs to 0 and g≠0 respectively, and let h(u)=u·g. For X=A,B set q_X(u)=binomial((|X|−W_X(u))/2,2) mod2. Suppose the restricted form q_B|h=0 has polar rank four and its restriction to its own polar radical is nonzero.

1. The polar rank of q_A|h=0 is at least six.
2. **Separately:** if that rank is exactly six, its polar image and the four-dimensional B polar image have nonzero intersection in the actual dual of h=0.

This is a theorem about one actual nonradical cut under the specified exterior B4R hypothesis. It is not an exclusion of all nonradical H45, all maximum-45 size77 sets, or a new global 76 bound. B4R means rank four with nonzero restriction of the quadratic itself to its polar radical, not a nonzero polar pairing on the radical.

## Common reduction and external dependencies

Center physical S to have XOR zero. A true width45 hyperplane includes the centered origin as an affine subspace (it need not contain the point zero of S), since the actual signed coefficient at the normal is +13 in the centered palette. Its transverse coordinate is zero, and the two horizontal banks have the same XOR g. The ambient quadratic phase in these coordinates has this normal in its polar radical precisely when g=0. Our cut is nonradical. A common horizontal translation by g makes XOR(A)=0 and leaves XOR(B)=g since A is odd and B even. For total width77≡1 (mod4), binomial parity is unchanged by sign-negating the corresponding Walsh coefficient. In this normalization the full phase is q_A(u)+q_B(u)+v h(u): A evaluation parity is zero; complementing width32 B under v=1 changes its phase exactly when h=1. The rank of this full polar form is two greater than the polar rank of its restriction q_T=(q_A+q_B)|h=0. By the pinned ambient rank floor for maximum45, rank(q_T)≥6. A true physical shear translating only B makes its phase as a function on h=1 identical with its chosen even quadratic extension, without changing A, either XOR, any record of h=0, or any geometric condition. Namely the general extension defect is h times a linear function, and B's signed Walsh negation changes its binomial phase on h=1 and not h=0.

The external inputs are limited to:
- The fixed global upper bound 77 at ed7ebf7559e0a82f72ade9a0060c30b506f4cb60, research/theory-2026-12-11/sidon12-upper-77/. Its use is inclusion-maximality: an actual size77 set has no addition preserving Sidon; every off-set point is the sum of three distinct existing points.
- The maximum45 ambient polar-rank floor 8 at b9fd9463aefa0dad791bada0a265e98a59016cf0, research/theory-2026-12-11/sidon12-size77-polar-rank/. Its use is the common h=0 rank floor6. No later restricted H46 or ambient all-C21 theorem is used.
- Standard finite binary quadratic classification and the usual orthogonal one-space extension theorem for the small nondegenerate four-/six-coordinate charts. The standard representatives, actual symplectic/orthogonal maps and effective phase-count multiplicities are explicitly specified by the component verifiers.

All subsequent inequalities are necessary for the actual banks. In particular P=A+B has 1440 distinct cross sums, I_A=|P∩(x+B)|, I_B=|P∩(x+A)|, and the ambient signed cap implies |W_A(u)|+|W_B(u)|≤13 off the shared principal. η_A and η_B are genuine disjoint internal pair-sum supports. A proof model may relax unneeded physical variables but never assumes a projected point set is Sidon. All finite certificate checks use the standard library and exact integers.

## Classification and exact checks, in order

| A restricted case | Coverage argument | Local sibling directory and command |
|---|---|---|
| Rank 0 | Analytic. The rank of q_T is at most 0+4, contradicting the actual floor 6. | no-A-rank2 companion README |
| Rank 2 | Rank(q_T)≥6 forces rank6 and disjoint polar images, then 35 genuine relative normal keys by both radical-type linear forms. Exact common real spectra exclude all35, min gap192. | sidon12-size77-m45-nonradical-r4R-no-A-rank2-repro, python3 verify.py |
| Rank 4, trivial radical and H | The same true moment model with only p_T≥448 excludes p_A≤448; 45 fixed multipliers, gap2764800. Rank-four hyperbolic width384 is below that threshold. | same directory, python3 A-WEIGHT-verify.py |
| Rank 4, trivial radical and E | 100 relative keys distributed 5,32,63 by dimension of the actual common polar images. 98 use full phased moment system, two use independent A counts per actual B tag, all exact. | sidon12-size77-m45-nonradical-r4R-no-A4E-repro, python3 verify.py |
| Rank 4, nontrivial radical | 1244 normal keys distributed 31,333,880; exact partition 1227,4,6,7 by first B-side profiles, reverse side, exact integer-orbit cuts, joint two-slice moments. | sidon12-size77-m45-nonradical-double-r4R-coarse-repro, python3 coverage.py |

No A rank0/2/4 survives; all alternating polar ranks are even, proving (1). These two all-type results for rank 2 and rank 4 are not statements assuming independent polar images where independence does not follow from rank.

For conclusion (2), **now impose actual disjoint images** and A rank six. Their dimensions six and four span all of the true ten-dimensional dual. In the H/trivial case, p_A=448 exactly, excluded by the already checked bound. In the E/trivial case, two coarse even and twelve finer actual odd models are checked exactly. In the nontrivial-radical A case, 16 real coordinate types give 16 even and184 possible odd profiles; thirteen even direct certificates suffice, and all 34 actual odd refinements of the last three even cases are exact. The two narrower proofs are:
- sidon12-size77-m45-nonradical-r4R-no-disjoint-A6E-repro: python3 verify.py, 14 exact, min gap843264.
- sidon12-size77-m45-nonradical-r4R-no-disjoint-A6R-repro: python3 verify.py, 47 exact, min gap91518929.

Consequently disjoint images are impossible if A has restricted rank six. An overlapping rank-six A is expressly not accounted for, and no reduced spectra are asserted to be actual configurations.

## Integrity and audit instructions

The accompanying component directories contain the required source files and certificates. The top-level SOURCE-SHA256SUMS.txt lists all executable and numerical certificate bytes relative to this package's parent directory, including the separately fixed A-WEIGHT-verify.py and supplemental component hashes from the now completed double-radical directory. The double-radical coverage script verifies that the three supplements partition the exact 17 keys not excluded by the first projection. Use python3 run-all.py from this directory (or with its full path). It checks the fixed source bytes, then calls all six component commands. The individual mathematical checks are deterministic and do not require third-party software. Keep Python assertions enabled.

Highest-value independent audits: the two genuine normalization operations, the common-intersection Gram rank rule, the real isometry coverage of both nontrivial radical terms, why orbit cardinalities convert means to **integer sums** before flooring, the mixed-moment cancellation in the last seven two-slice cases, and the interpretation of the separate disjoint A6 conclusion. Numerical lines or earlier partial terminal counts are not verification inputs.

See the [independent audit](AUDIT.md).
