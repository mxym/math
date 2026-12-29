# At most sixteen Hoffman cocliques pinned to one point of another

Zhang, Yongxian. Write "22-set" for an actual independent set of size 22 in a hypothetical SRG(99,14,1,2). Fix one such set C and c in C. There are at most **16** other 22-sets D with D intersect C = {c}. In particular any two such sets meet in **at most nine** points. These statements are real, independent of mod-seven rank and with no restriction on markers.

On the sole remaining four-marker support in the second rank-38 entrance, **each actual native 22-set C has at least 60 distinct other 22-sets meeting it in eight**. This is a lower bound on actual sets, not an existence assertion for the support.

## A two-shore integer moment

Every vertex outside any 22-set sees exactly four points in it by Hoffman equality (equivalently A1_D=4(1-1_D)). For distinct pinned D,E write K=D intersect E, j=|K| >=1, P=D minus E, M=E minus D, s=22-j. P and M are independent, and every vertex of either sees four in the other. At each point outside P union M the two shore neighbor counts agree; denote the common number by h. Double counting neighbors and common-neighbor pairs in P gives

    sum h = 10s,     sum binom(h,2) = 2 binom(s,2)-6s = s(s-7).
    sum binom(h-1,2) = s^2-19s+99.

In particular s>=7. All j points in K have h=0, so the last expression is at least j. This gives (s-7)(s-11)>=0 and removes s=8,9,10. For s=7 the first two equalities force exactly 70 exterior points of height 1 and 15 of height 0; K is the entire blind set. In U=C minus {c} every one of the 21 points must therefore have h=1 and three K-neighbors, giving 63 incidences. But every K point apart from c has four C-neighbors, none of them c (K independent), giving only 4(j-1)=56.

For general j, the same incidence count yields sum_U h=4|U|-4(j-1)=88-4j. Write R for the remaining zero-shore sites (outside P,M,K,U). Subtract the j blind contributions and replace binom(h-1,2) on U by binom(h-2,2), a change of 2-h per site. Thus

    sum_U binom(h-2,2) + sum_R binom(h-1,2) = (j-11)^2-2.

The left hand side is nonnegative, since x(x-1)/2 >= 0 for every integer x. This removes j=10,11,12. Together with the previous exclusions and distinctness this proves j<=9.

## The pinned real code

Set W=N(c), Omega=V minus (C union W), of size 63. Each Omega vertex sees four in C and two in W (common neighbors with c), hence eight in Omega. Write D'=D minus {c} and y_D=1_(D') - (1/3)1_Omega, extended by zero elsewhere. Inside Omega, D' is independent and every point outside D' has four D'-neighbors. Every point in C minus {c} sees 4 in D' and 12 in Omega. Every w in W sees 3 in D' (four D-neighbors including c) and nine in Omega (remove its four C-neighbors and the unique W-mate); c sees none in Omega. Therefore A y_D=-4 y_D. All y_D lie in the common residual of dimension nine by [the rooted weighted Laplacian theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-root-fourcut.md). Their squared norm is 14 and their distinct inner products z equal j-8, hence are integers in [-7,1].

For m vectors in this real space we have sum_(i,l) z_il >=0, and sum z_il^2 >= (14m)^2/9, by the squared centroid norm and the trace inequality on the frame operator. For f=(z+7)(z-1), the sum of f over ordered pairs is at least (133/9)m^2. Away from the diagonal f<=0, so m<=floor(273*9/133)=18. If no pair has z=-7, use f=(z+6)(z-1): m<=floor(260*9/142)=16.

If a pair has z=-7 their D',E' are disjoint. They fill 42 of 63 sites in Omega. Every remaining vertex uses all its eight internal neighbors in D' and E' (four each), so the remaining 21 vertices are independent. Adjoining c yields a third pinned 22-set. These three centered vectors sum to zero. For any other pinned vector its three inner products thus sum to zero, are integral and at most 1 each; the possible triples up to order are (0,0,0), (-1,0,1), (-2,1,1). Their total deficits -sum f(z) for f=(z+7)(z-1) are 21,19,15. The unordered off-diagonal pairs from this one triple to outside vectors therefore contribute at least 15(m-3), whereas the global unordered deficit is at most (273m-(133/9)m^2)/2. The latter is strictly smaller at m=17 and m=18. Hence m<=16 in this case also.

## Four-marker corollary

On support {026,337,125,230}, the [native-22 anchor and population bounds](../2026-12-29-second-main-native22-anchor/README.md) give H>=414 actual 22-sets and F<=1 Fano axis. For a native C, the charge-two field -1_C is orthogonal modulo seven to neutral fields; the pairing with any charge-two field is congruent to its self pairing 22 modulo seven, since their difference is neutral. Thus |D intersect C|=1 mod 7 for all 22-sets D, giving 1,8,15 for D distinct from C. At most 22*16=352 such D meet in one. Any D meeting C in 15 gives the true Fano axis +- (1_C-1_D) because the two shores have size seven; for fixed axis there is at most one such D, as its removed shore lies in C and its added one outside. Thus H_8(C)>=414-1-352-1=60. Each gives a distinct true neutral 028 axis for this C by the same signed-shore reconstruction. Neither the conditional support nor the whole second entrance is excluded.

Reproduce with Python 3 standard library: `python3 -IB verify.py`.
