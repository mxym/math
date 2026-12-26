# Rank 38 without genuine 026: independence of all physical Fano coclique endpoints

Zhang, Yongxian. This is a necessary condition only. Throughout, 026 means an actual signed-unit line, not merely a raw shell.

For each physical Fano choose an orientation F_i, let h_i^+,h_i^- be its two distinct 22-coclique indicators, and put g_i=h_i^++h_i^- (14 coordinates equal to one, 15 equal to two, all others zero). We have F_i=h_i^+−h_i^-, g_i·1=44. Set v_i=g_i−(4/9)1. The no-026 contact table gives F_i·g_j=0 for every i,j, since on either nonidentical Fano the two endpoint intersections have the symmetric same/cross table; the self product is zero too. The g_i Gram has diagonal 74, off-diagonal 18 when the Fano product has absolute value 2 (light) and 4 when it has absolute value 4 (heavy). Hence the (9/14)-scaled centered Gram has diagonal 35 and off-diagonal −1 for light pairs and −10 for heavy pairs.

**Theorem.** In rank 38 with no genuine 026, the 2L physical Fano endpoint indicators and the constant vector 1 are linearly independent over the reals.

The signed F_i are already linearly independent (44b320744f9b246cf177db72d8f91ca4915fb9ea). They are perpendicular to 1 and every v_j. It suffices to show v_1,...,v_L are independent. The published complete rank-38 configuration superset has L≤10; it enumerates all five-root anchors and true-line extensions in the squarediscriminant six-dimensional neutral space over F7, after imposing both real PSD Grams. The companion JS repeats that exhaustive superspace enumeration using integer Bareiss determinants and checks the following additional physical filter.

n | marked matrices | singular centered unsigned Gram
---|---:|---:
5 | 197 five-root anchors before PSD | 0 after PSD
6 | 8295 | 203
7 | 20972 | 104
8 | 13562 | 0
9 | 7209 | 122
10 | 2156 | 0

For n≤4 strict diagonal dominance works. At each remaining singular marked matrix the checker constructs a primitive integer kernel vector c by integral cofactors (and verifies it is nonzero and in the kernel). Changing its sign makes all entries positive. For *every* physical coordinate p this would imply Σ c_i g_i(p)=(4/9)Σc_i, with g_i(p)∈{0,1,2}. At n=6 the sorted vector is (5,5,5,5,8,8) and the right side 16: no coefficient-5 field can appear at all. At n=7 it is (4,5,5,5,5,6,6) with right side 16: the coefficient-4 field cannot equal two (remaining 8 cannot be made with 5 and 6). At n=9 it is (5,5,5,5,5,5,6,9,9) with right side 24: the coefficient-6 field cannot equal two (remaining 12 cannot be made with 5 and 9). All are contradictions since each field takes all three values. Thus all the v_i are independent. Replacing (v_i,F_i,1) by (h_i^+,h_i^-,1) is an invertible change of basis.

## Global consequences for any selected set, including outside Fanos

Select n distinct lines and write m for the number of heavy pairs, T=Σ g_i. For each integer k the field T−k1 has charge 9k−4n, sum 44n−99k and norm 18n²+56n−28m−88nk+99k². Different subsets (even allowing different k) give distinct fields by the theorem. For all ranks without genuine 026 the integral bound norm≥|sum| gives m≤9,10,11,13 respectively for n=6,7,8,10 (k=3,3,4,4). For n=9 the ordinary PSD bound is m≤13. If m=13 then T−4·1 is a nonzero neutral field of norm 14, hence a Fano; but it is orthogonal to every physical Fano, including itself. Thus m≤12 at n=9, again independently of rank.

If n=5,m=8, then H=T−2·1 has sum and norm 22, hence is {0,1} and its field equation AH=4(1−H) gives a true independent 22-set. It is perpendicular to every Fano and thus is not any existing Fano endpoint. Under rank 38 each such five-set gives a *distinct* H. Consequently G222 ≥ 2L + #{five-subsets with eight heavy pairs}, counting actual distinct 22-cocliques. In any rank every outside Fano j has H·g_j=2−14d_j where d_j counts heavy contacts to the selected five. Nonnegativity forces d_j=0. For j in the five, H·g_j=58−14d_j, so H meets both endpoints of j in 29−7d_j points apiece. Degrees less than two are impossible. Degree two would give two separate 15-neighbors for H, impossible by the published global 15-intersection Hoffman matching in the no-026 case (2026-12-21-337-fano-switch-fibres.md, Global coclique consequences). Therefore the heavy graph is K5 minus two disjoint edges.

**If rank 38 and such a saturated five exists then all Fanos number at most six.** All outsiders are light to all five. Orient the five positively relative to an outsider X. Every heavy internal product is positive, since otherwise its triangle containing X would be negative with exactly one heavy edge, forbidden by the no-026 contact theorem. The two missing disjoint edges, labeled 01 and 23, have signs a,b. In the signed half-Gram (diagonal 7, off-diagonal ±1 or ±2), the six determinants for (++),(+−),(−+),(−−) are 65088,55872,55872,45568, respectively, i.e. 2,5,5,5 modulo seven. A nonsingular six-dimensional basis in the finite neutral space must have square determinant, forcing ++. Denote this five-base half-Gram by C; det C=9792≡6, and 1ᵀC^{-1}1=6/17≡2 modulo seven. Any second outsider Y must be positive on all five after one choice of sign: the connected positive heavy graph propagates signs since X,Y are light to all five. Hence X,Y have identical projection onto the nonsingular five-space and each has residual norm −2 in its one-dimensional complement. The two residuals coincide or are negatives. Thus X·Y in the finite half-form equals respectively 0 or 4, neither of ±1,±2 modulo seven. Contradiction.

## Reproduction

Run `for n in 5 6 7 8 9 10; do node verify.js "$n" || exit 1; done`. No dependencies external to Node. Marked matrix counts are certificates for the exhaustive candidate superset, not a count of actual graph realizations. The analytic price and five-set arguments require no search in actual graphs. This does not exclude rank 38, nor either of its no-026 branches.