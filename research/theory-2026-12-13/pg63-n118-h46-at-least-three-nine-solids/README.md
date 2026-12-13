# Two solids cannot cover the marked companions

Author: Zhang, Yongxian.

## Conditional result

Use the same setting as mxym/math dd903552ed064fddc001ee87423de68637dcf1f3. A putative 118-cap in PG(6,3) has all hyperplane widths ≤46 and four-space widths ≤19. Every hyperplane of width ≥45 contains at most eight cap points in any solid. Every pencil on a 19-point four-space has widths 46,43,43,43. At infinity H the 46 points have one of the three literal models Δ mask 9196161154, Γ mask 10813063441 and Γ mask 17735882888 of bb4c686e98ef462296001ee55142e3e71d99908f. The sum T of the 72 exterior labels is nonzero.

Consider **all** width-44 companions on true 18-cuts of H. There are at least six by cb468a8bd4347fab154fecd62c67af3d30d4e01a. Each contains a solid with exactly nine cap points by cf732d2b2e56e1a2a91fdbcfdee26b98bb137152. We prove that one cannot cover them with two such solids: **any assignment of one nine-point solid to each companion uses at least three distinct solids**. This imposes no restriction on the multiplicity of a particular solid except as a consequence of the proof below. It does not rule out the models or a 118-cap. We do not assume every width-44 hyperplane is on one of the designated 18-cuts.

## The two subspaces must be complementary

Write the 90 normalized true 18-cut normals as V in H*, the six-dimensional dual of the vector space for H. Each active normal p in V corresponds to exactly one width-44 companion. Write S for the set of active normals. From the common-point test in dd903552:

* If the span of S has dimension ≤5, there is a common point in H, so |S| is 20 or 32. This uses the stronger support table there, not just the final ambient rank bound.
* In all cases, S is the exact support of the odd correction o, with o_p=1 or 2 at each active position. On W (the twenty 19-cuts) all corrections vanish. The necessary odd check is
       
      H_O[:,V] o = −H_O b_O = t.

Here H_O has 54 rows, and t is the target for the fixed model and quadratic class l=0,1,2 of the centered lift. The odd matrices and targets come from bb4c686e and are recomputed from the actual models. The target is zero on the middle model, and on the other two models it is zero for l=0 and one common nonzero target for l=1 and l=2 **within each model**. No sign or coordinate change between the two halves is made. We do not need the even check again after the preceding support bound.

If J is a nine-point solid, it cannot be contained in H. Its intersection with H is a projective plane. The space A_J in H* annihilating that plane has vector dimension three. Every companion containing J has normal p in A_J, because its trace on H contains that plane. The converse is not required. Each three-dimensional subspace of H* contains at most seven members of V, by the direct count below.

If all companions are covered by J and J′, then |S|≤14. The cited support bound implies rank S=6. Consequently A_J and A_{J′} are complementary: otherwise their sum has dimension at most five. This also excludes overlapping or identical dual planes and covers the possibility of a single solid. The active normals split into two disjoint parts, each spanning its full three-dimensional subspace. In particular the all-zero solution of a homogeneous odd check is irrelevant. Each part of the split may be **any spanning subset** of V in its subspace, not necessarily every eligible normal. For a genuine split its two signed syndromes must sum to t.

## Exact generation

For all three models the verifier enumerates every reduced row echelon 3 by 6 matrix of rank three over F₃, choosing the three pivot columns and entering all trits in nonpivot positions to the right of the pivot in each row. The 13 projectively normalized coefficient triples give the points of its row span; the leading nonzero coordinate remains 1 because the pivot columns increase. The 33,880 planes are checked distinct by their full sorted point sets. The counts by number of eligible V positions are:

| Model | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Δ 9196161154 | 1855 | 2646 | 5454 | 9390 | 8325 | 3780 | 2034 | 396 |
| Γ 10813063441 | 1855 | 2610 | 5670 | 8850 | 9045 | 3240 | 2250 | 360 |
| Γ 17735882888 | 1855 | 2646 | 5454 | 9390 | 8325 | 3780 | 2034 | 396 |

For each plane and each eligible point retain the global column index in V and a 13-bit mask of the projective lines containing it, obtained by all 13 normalized linear forms on its coefficient triple. In planes.cpp choose independently 0,+1,−1 times the point's **global** column, once each. Intersect the line masks of nonzero choices, starting with all 13 bits. A word spans the plane exactly when this intersection is empty: every proper subspace is contained in some projective line. Thus the test includes all spanning supports and their literal signs. The identifier has the plane number as quotient by 2187 and the base-three word as remainder (3⁷=2187).

The syndrome x occupies two disjoint 54-bit lanes for its coordinates of values 1 and 2. Addition and negation use the F₃ truth table checked in the program. Index each word by min(x,t−x) in lexicographic lane order, marking which side it is on or that it is fixed under x↦t−x. Within each bucket check all pairs on opposite sides, or all pairs of fixed words, from distinct planes. This is exact for x+y=t because the map is an involution. We do not require the planes to be complementary at this final step, only distinct, so the check is a relaxation that cannot omit a genuine pair.

| Model | t | Spanning signed halves | Buckets | Complementary pairs from distinct planes |
|---|---|---:|---:|---:|
| Δ 9196161154 | zero | 3217632 | 1608816 | 0 |
| Δ 9196161154 | nonzero | 3217632 | 3217632 | 0 |
| Γ 10813063441 | zero | 3210720 | 1605360 | 0 |
| Γ 17735882888 | zero | 3217632 | 1608816 | 0 |
| Γ 17735882888 | nonzero | 3217632 | 3217632 | 0 |

The negative of a word in the homogeneous case stays on the same plane. It cannot be the other part of a true split. No pair from different planes survives. Therefore no two solids can have covered the companions.

## Replay

From a clean unpacking directory, with CPython 3.10+ (assertions enabled) and g++ supporting C++17, run

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

The unchanged centers.py and certificate.json reproduce the centered-lift inputs. The new script regenerates the plane incidence data and odd columns, checks the complete native input hash, compiles with g++ -std=c++17 -O3, and checks the full five-case output byte for byte. The cited geometric companion statements and common-point support table are not rerun here.

[Original archive](planes14.tar.gz), SHA-256 `fedba26a7c3875bb264e648e08bfa5f093e86b008c34a0c23d44d99561207a92`. [Separate full replay](root-replay.log) matched the original terminal evidence.
