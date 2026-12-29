# A 146-support ledger for the first rank-38 entrance

Zhang, Yongxian

Assume a genuine 018 exists and a genuine 026 does not, in rank 38. A genuine 337 is already required. Only **146 out of the 512 formal assignments** of the other nine distinct marker families are left by the following necessary conditions. The surviving counts, by total number of genuinely present families, are: 6:16, 7:45, 8:49, 9:27, 10:8, 11:1. They are counts of not-yet-excluded assignments, not graphs or feasible supports.

Here d,l,k,g,a,u,c,v,w denote, in order, ordinary 016, genuine 020,024,121,125,127,226,228,230. Apply the [eleven positive-stock clauses](https://github.com/mxym/math/commit/2eca0c6a239eb2051626ce94a620cd89b6153f72) to the nine Booleans. The eleven lists printed in the verifier are disjunctions, not lists of simultaneous requirements. They exclude 342 of 512. The [repaired L exclusion](https://github.com/mxym/math/commit/c1e0e0805f1774661e194eda99df91797e1f4c26) uniquely eliminates the surviving subset of lau; the [W and W+228 exclusion](https://github.com/mxym/math/commit/05e2705c131424a84d8180f565c67d2fb3af5f42) removes both surviving subsets of auvw. The [native Mantel price](https://github.com/mxym/math/commit/72a6444d80979399cc278dba115364d7e8a2eb47) gives the clause gacvw, excluding dlku as well. This leaves 166 assignments before the following implication.

For any actual oriented 016 with positive shore P and negative shore Q the map
$
b=A1_P-3\,1_Q-\mathbf{1}.
$
gives a true 127. Its positive vertices are the eight exterior sites seeing two vertices in each shore; its negative vertices are P and the eleven exterior sites seeing neither shore. Thus it has eight positives, nineteen negatives, charge one and cost 27. The adjacency equation follows from $A^2+A=12I+2J$. The [published source, section “Every oriented norm-16 vector gives a different unit labeling of type (1,27)”](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md) proves the stronger injectivity; only $d\Rightarrow u$ is used here. This all-rank construction does not require the absence of 018 or any other marker. It removes 20 more assignments, all with at least seven present families. No unresolved 226 hat-type upper bound is used.

Run `python3 -IB verify.py` (standard library) to enumerate all 512 and print the sixteen surviving six-family assignments. No part of this ledger asserts nonexistence in the entire first entrance or the other main entrances.
