# The two minimal no-026 supports must concentrate 018 pairs on a real 022

Zhang, Yongxian

Assume the rank-38 first entrance (genuine 018 present, 026 absent), restricted to one of the two remaining five-family supports of the [twelve-marker census](../2026-12-29-no026-marker-support/README.md). This hypothesis only restricts the twelve named markers; it does not suppress unmarked fields. Both cases contain 018,125,127,337. Write N for the number of unoriented genuine 018 axes, A127 for the number of genuine positive-charge 127s, L22 for the number of unoriented genuine neutral 022 axes, and a7 for the number of unordered 018 line pairs with absolute dot seven.

| Fifth marker | N at least | A127 at least | a7 at least | Joint 022 excess at least |
|---|---:|---:|---:|---|
|020 (no 230)|2369|68283|9229|a7−2L22 ≥ 1088|
|230 (no 020)|2024|64115|62216|a7−6L22 ≥ 3816|

Thus some **single actual** neutral 022 line must admit at least three, respectively seven, distinct unordered 018-pair representations. More precisely, relative to the respective quotas two and six, the sum of positive excesses over the quotas is at least 1088 or 3816. Each 018 pair has just one acute alignment up to simultaneous reversal and hence one unoriented difference of norm 22; conversely for each splitting into genuine 018s, the center of norm 22 determines this pair. Norm 22 cannot have a double coordinate, since shifting it would give charge one below its minimum 21. This is a population lower bound, not a proof either five-family support exists or is empty.

**Verification.** Eight rational certificates use the original 221-coordinate first-entry cone, global marker prices and the physical split rows of the [marker-channel verifier](../2026-12-29-no026-marker-channels/README.md). The integer D=0 is forced; a common interval 0≤D≤12 in the inherited rows is a harmless relaxation. All native J=0,…,42 are covered. The supplemental 127 edge constraints are [the three-matching bound](../2026-12-29-genuine127-three-matching/README.md). The one inequality 2F≤4, used in the 230 joint price, follows directly from [the all-rank Fano intersection exclusions](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md): no 024 excludes Fano angles one and two; no 020 excludes four; three pairwise orthogonal Fano lines cannot coexist. The analogous 020 case has no 230 and also satisfies that bound.

For each missing 016/020/024/121/226/228/230 type the checker can add the actual signed pair and triple flags to its zero equality. It reconstructs the flags on the original station atlas, enumerating all positive/negative/zero labels on both edge types and on the four three-site graphs, without assuming that a flag involving a double vanishes on a populated shell. These particular missing types are unit-only: for neutral norm at most 24 a double would translate to charge one of norm at most 19, and genuine 121 is unit by the minimum-norm lemma. For positive-charge two of norm at most 30, a positive double translates to charge one of norm at most 17; a negative double translates to charge three of norm at most 33 with its own translated coordinate positive, impossible since the entire charge-three equality shell is nonpositive. Only 344U127 is used on the right for genuine 127; raw 127 is not identified with it.

Run `python3 -IB verify.py` in a repository checkout, or pass the same five upstream inputs as for the marker-channel verifier. No optimization library is used in the replay.
