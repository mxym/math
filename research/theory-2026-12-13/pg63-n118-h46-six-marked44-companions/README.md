# In the three nonzero-sum sections the required width-44 companions must be marked

Author: Zhang, Yongxian.

## Claim and scope

Assume exactly the setting of *The three nonzero-sum sections need six distinct width-44 companions*, mxym/math cb468a8bd4347fab154fecd62c67af3d30d4e01a. Namely:

* a 118-cap of PG(6,3), every hyperplane of width at most 46, every four-space of width at most 19;
* every hyperplane of width at least 45 has at most eight points on any solid;
* every pencil on a true 19-cut has widths 46,43,43,43;
* H is one of the three explicit 46-sections of the centered-lift note bb4c686e98ef462296001ee55142e3e71d99908f, with nonzero vector sum T of its 72 normalized affine labels outside H.

On every true 18-cut of H with a width-44 companion, that companion contains a solid with **exactly nine** cap points. Thus there must be at least six distinct such marked hyperplanes, not necessarily with different solids. This does not exclude a marked companion, a whole section or an ambient 118-cap. No assertion of an improved overall bound is made.

The preceding result gives the lower bound of six different width-44 companions and shows that at each one the other two widths are either 39,43 or 40,42. A solid J with at least nine points cannot lie in a 19-cut: that cut has a width-46 incident hyperplane by balance, violating the solid hypothesis inside it. Thus the thirteen four-spaces through J all have width at most 18. They partition points off J, so their total is 118+12|J|≤234. This rules out |J|≥10. It remains to exclude unmarked companions.

## Geometry used only under the unmarked assumption

Suppose the width-44 companion H′ has at most eight points in every solid. Then both H and H′ lie in Hill parents by *Local Hill containment down to 44 under the eight-point solid bound* (mxym/math add49445486c2b428dcb3683525174fd72d747e7, hill44 archive SHA256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490). Use its **two-puncture** conclusion. The common four-space contains the actual set K of 18 points. Its two Hill completions must have width twenty there, since the other possible parent width is eleven. The program also checks directly on each retained cut that the only points adjoinable individually to K while preserving the cap and solid bounds are the two holes of this 20-set D. Thus both parents have exactly the same directions D there; the full Hill parent is not asserted unique. The local intact classifier in those coordinates gives the second bank in a signed translate of the same 36-list A. Neither hole is used as an actual cap point.

Use the exact atlas and transfers from cb468a8bd4347fab154fecd62c67af3d30d4e01a; see its physical representatives section. The first and third input charts represent the same actual 46-set upon undoing the chart maps. Their common set of 90 true 18-cuts is partitioned as 36+36+18; the second chart contributes another 90. The replay checks actual projective matrices transporting whole point sets, holes and cut normals. No symmetry is used to discard a specific right bank once the representative is fixed.

Fix H on the ray e with U⊂A of size 28. Adjust the other transverse vector f by a sign and shear to put the 26 labels of H′ into A. Their set B is obtained by deleting ten labels. No 19-cut can occur in H′ because 44 never occurs in a balanced 19-pencil; no larger cut is possible by assumption. Each of the 308 full-parent 20-cut normals must therefore lose at least two points, counting incidences with D∖K and the ten deleted labels. Width-eleven normals require no condition. In gate.cpp only mode two is used: when a demand remains, branch on the smallest selected future deletion in the deficient mask, forbidding all earlier candidates in that mask. If its available count or the remaining deletions are insufficient the branch is impossible. If there is no demand, branch freely in increasing order. This visits every valid bank once. No linear-rank filter or single-puncture width-19 quota enters the test.

## Opposite ray and replay

For the other two rays e+f and e−f the possible lists are contained in F₃⁵∖(U+B) and F₃⁵∖(U−B), respectively, by collinearity. The ordered targets are (21,25), (22,24) and their reverses. In particular the **sum** ray needs at least 21 labels regardless of orientation. Each list must avoid differences with projective direction in the actual K and affine triples of zero sum. On the current candidates form a graph joining forbidden pairs, including pairs that would complete a triple with a previously chosen vertex. A partition into cliques bounds the independent-set size by the number of cliques. Otherwise either discard a maximum-degree vertex or select it, delete its neighbors and add the forbidden pairs for that choice. If a node limit is reached the verifier raises rather than discarding the branch.

| Section group | Representative normal | Deletion masks | Four orders | Sum-ray search nodes |
|---|---:|---:|---:|---:|
| First and third | 2 | 772 | 3,088 | 46,299 |
| First and third | 6 | 772 | 3,088 | 24,465 |
| First and third | 11 | 792 | 3,168 | 16,115 |
| Second | 1 | 772 | 3,088 | 31,281 |

All 3,108 assignments already fail at sum-ray target 21. Monotonicity covers larger targets; some are rejected by raw cardinality alone. The 12,432 ordered cases are therefore accounted for, **not** 12,432 independent full searches. No difference-ray search was needed, and the conclusion does not depend on combining two separately feasible banks.

Use CPython 3.10+ with assertions and GNU C++17 with POPCNT in full mode.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short command regenerates the geometric certificates, checks the original logs including each candidate against the complete 308 demands, and executes the opposite-bank tests. Full mode also rebuilds and repeats all four native bank enumerations and requires the original outputs byte for byte. Each TEST line lists section index, representative normal, ordered cases, search nodes for sum and difference respectively, and number of successful individual searches. The log VERIFICATION.txt records the short command.

[Original archive](markforced14.tar.gz), SHA-256 `67b91b2eb70f7987480f427104209e04ea85e04b581ebd15f57a68a4a423a06d`. The [separate full replay](root-replay.log) regenerated all four bank lists, the physical transfers and the sum-ray checks.
