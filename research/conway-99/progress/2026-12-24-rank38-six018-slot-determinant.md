# Six 018 records avoiding norm-16 differences: determinant and equality classification

Zhang, Yongxian

Assume Seidel rank 38 over F7. Take six oriented 018 fields in the same slot (p,Q) with no product ten **among these six**. No family is assumed missing in the whole graph. They have pair products seven or eight. Let J7 denote the simple graph on the six actual fields joining pairs of product seven. The unrestricted six-group integer bound (3ceba65b) gives at most three edges.

**Finite quadratic space input.** The public proof at `research/conway-99/progress/2026-12-20-rank38-337-seven-common-pair.md`, pinned 498f04129aefbe50781c8a2d1261e4c7864321ec, paragraph beginning “Let E be the integral −4 eigenspace”, proves the statement for the physical eigenspace, not merely for an abstract six-space. Locally at seven the integral E has decomposition U orthogonal 7V, with unimodular blocks U,V of ranks 6,38. As explained there, the rank-38 Gauss sign in `2026-12-20-rank38-original-fano/README.md` makes the determinant of V inverse (and of V) square mod 7. Also det(E)=9·7^38, so det U times det V is in the square unit class of 9. Thus det U is square. A nonsingular six-field Gram modulo seven therefore must have square determinant, since its six images form a basis of U modulo seven; the square of a change-of-basis determinant is the sole factor. No inference from just the order of the discriminant group is needed or sufficient.

The actual Gram is 3I+J−A(J7) modulo seven, where J is all ones. All simple graphs with at most three edges, isolated vertices suppressed, have the following determinants of this integer lift (and residues):
```
empty                 2187 3
K2                    2160 4
P3                    2187 3
2K2                   2112 5
K1,3                  2268 0
K3                    2160 4
P4                    2211 6
P3 disjoint K2        2112 5
3K2                   2048 4
```
This list is complete by the number of edges and the maximal connected component. Residues 3,5,6 are nonsquares. Hence the actual graph, up to reindexing, must have one edge or be one of K1,3, K3, 3K2. In particular no six 018 records in one arbitrary slot can have all pair products eight. Joining products ten **or** seven in the whole slot and using Turán gives, without an absence assumption,
`sum_slots beta(m,5) <= C16 + C22 <= 43 L16 + 22 L22,0 + 12 L22,1 + 2 L22,2`
in the ordinary unoriented-line conventions (the C terms count the corresponding rooted pair tickets). This is in addition to `sum beta(m,6)<=43L16`, not their sum.

**Three-edge equality.** Here the six-block squared norm bound with k=3 is attained. Write F for the sum of the six fields. The strict coefficient 2 on excess A−24 forces A=24, so each field has exactly four occupied QQ labels. In the sum the six QQ label values must be 3 or 4, hence all four by A=24. The other groups QM,QU,MM,MU,UU respectively have allowed values (1,2),(0,1),(0,1),(−1,0),(−2,−1). Each field has four nonroot positive singleton sites beyond its four QQ sites: the twelve contacts to Q comprise four QQ counted twice plus the four singleton contacts. In particular it has no positive MM site; thus F vanishes on MM. Each field misses two of the six QQ labels, and each label is missed by exactly two fields. No two fields can miss the identical pair since they would share p, all Q and four labels, exceeding product eight (no opposite overlaps since differences are unit-entry). Consequently their six missing pairs form a simple 2-regular graph on the six label vertices, hence either a 6-cycle or two triangles.

If two fields' missing pairs share a label, their supports already share the five root/neighbor sites plus three positive labels, so they have product eight and overlap nowhere else. For disjoint missed pairs the basic overlap is seven: exactly three of those nine disjoint pairs have no other common site, and each of the remaining six shares exactly one. Only a QM positive or a UU negative can provide the extra site, because in all other far groups there is no repeated nonzero coordinate outside QQ. No such extra site belongs to more than two fields. If D is the total QM sum, D−12 of the extra sites are repeated positive and 18−D repeated negative, thus 12<=D<=18. No rank or graph existence is asserted for the four survivors.

The nine determinant values were also independently reproduced by direct exact integer Laplace expansion on the six-by-six Gram lifts.
