# The 899 two-return 335 configuration is excluded at every rank

Zhang, Yongxian

In the 339 small-Hoffman return configuration of d08cff204db0ec348449334f2272bc6f54ea2919, suppose that exactly two pairs return. The missing pair are 018,018; write them as a1,a2, with a0 the remaining small field. The 41-model integer sieve fe7ec59c6952c9be0f17a1ed84fe565187e9d55e leaves, for each choice of a0=016 or 018, only c=(2,2,2), g=0, alpha=1. This note excludes the **entire a0=016 case**. Hence all three returning-side anchors in any two-return configuration must have norm 18. The other 999 control is not excluded by this certificate. The 899 models with three returns go to 333 and are separate.

**Full physical core.** Reuse the earlier 27 refined cells and its necessary roster of 11,157 columns for 899(222;0;1). In particular p0 is positive in a0, p1,p2 are negative. All three are pairwise nonadjacent. Exactly two private positives of a0 meet p1 and p2, so these negative core sites have two common positive neighbors. A true norm-16 core is unconditionally the C8 support: each shore is independent, and in a labeling of the two shores its columns are 53,77,83,106,154,166,169,212 (research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md; verified as unique in the all-rank source of research/conway-99/progress/2026-12-21-mixed-fano016-injects-018/README.md). The source dictionary includes either signed orientation: the unique signed deck is self-dual up to row/column relabeling. Label the positive side 0..7 and negative side 8..15. There are 40 choices of a positive p0 and an unordered pair of nonneighbor negatives p1,p2 with the required common two positives. Enumerating every permutation of 8 positive labels preserving the column set obtains all side-preserving relabelings; a column labels its negative uniquely. Since a1,a2 can interchange, these 40 choices form five full orbits of size eight. No automorphism of the 99-vertex graph is assumed.

**Exact refinement.** Each of the 16 core sites is now a singleton. Its old cell is determined by its sign and root-neighbor mask. The union of these old cells is exactly the support of a0. For a core site use the true induced matrix row on the core. For an external site list all binary core contact masks with equally many positive and negative sites; the common height is 0,1 or 2. A pair of same-sign sites already having two core common neighbors cannot be met again. Also require m_i+(Am)_i≤2 on the core for every site i, where A is the induced core adjacency and m the new site's contacts. These are necessary pair budgets. For each original column take every allowed exact mask projecting to its original counts on all core groups, leaving all other group degrees unchanged. Enforce the four-neighbor law of each actual C_i. Also for their intersection-11 pairs, every site outside both sees one or two members of each exclusive shore (2026-12-21-222-fano-slice-and-eleven.md, Distance eleven); a site in the common part sees zero in either, and a site on an exclusive side sees four on the opposite side and none on its own. No field or native class is assumed absent.

For the new rows impose the original population, undirected edge balance, and all exact two-step moments under the finer partition. Explicitly, for cells i,j of sizes n_i,n_j, the sums over all sites of d_i d_j plus the number of oriented edges from cell i to j are 2n_i n_j+12 [i=j]n_i. This is the ordinary SRG matrix identity with its diagonal. If a graph existed the multiplicities of its new columns would give a nonnegative integer solution.

All five refined systems have verified integral linear contradictions:

| rooted core representative | columns | validated negative right side (one replay) |
|---|---:|---:|
| (0,11,12) | 5,526 | −13,822,693 |
| (0,11,13) | 5,494 | −10,749,022 |
| (0,12,13) | 5,427 | −1,229,731 |
| (0,12,15) | 5,488 | −10,954,224 |
| (0,13,15) | 5,463 | −11,716,030 |

Run python3 verify.py with NumPy and SciPy, or set sh=i and nsh=n (zero-based shards). --prices prints the complete integer multipliers. The LP only proposes a potential. The verifier rounds it and adds nonnegative center-count corrections, checks an explicit signed-64-bit overflow bound, evaluates every column to a nonnegative integer, and requires a strictly negative exact right side. Alternative numerical LP solutions can produce other valid negative values; the orbit sizes and complete column counts are checked literally. The two-return family is now reduced to the **single 999** old model, not the full rank and not a graph construction.


**Independent exact replay.** A separately staged verifier ran five disjoint cloud shards and returned the exact column counts 5526,5494,5427,5488,5463 with YES on all five, all PASS, process exit 0. Thus 899 is completely excluded in the indicated two-return case; the 999 profile is the remaining actual control.
