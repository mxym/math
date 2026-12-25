# Actual 018 triangles pay for all native buckets of 016 lines

Zhang, Yongxian

Write D,n,T for the numbers of unoriented genuine neutral 016,018,026 lines and B for the number of actual positive-charge 337 fields. Put M=B+T. Everything here is necessary for a hypothetical graph of rank 38. A missing symbol below means no **genuine** field of that type; a nonunit field of the same square is not removed.

| Scope | Necessary inventory |
|---|---|
| All four entries | M+32n≥55,301; M+400n≥57,865; M+1400n≥58,119; B+2T+31n≥64,859 |
| No true 026, whether or not 018 occurs | B+45n≥65,505; B+125n≥67,305; B+400n≥68,616; B+1600n≥69,283 |
| No true 018, whether or not 026 occurs | B+2T≥75,946. If B=0 then T≥70,875; if B≤10,000 then T≥55,748; if B≤40,000 then T≥21,329 |
| All four entries at low B | If B=0 then n+T≥2,853; if B≤10,000 then n+T≥2,246; if B≤40,000 then n+T≥870 |

The all-color M+32n, M+400n and M+1400n bounds were previously 55,069, 57,709 and 57,976. The previous no-018 lower bound on T when B=0 was 70,576. The known M≥59,985 when n=0 is retained. Where n=T=0 the complete fourth-branch proof, not these one-absence relaxations, gives B≥76,206. No broad branch is eliminated by these prices.

## A real triangle count, not a raw-shell multiplicity

Use the [published rank-38 native norm-two sphere and true 016 Sidon property](../2026-12-25-rank38-native016-tangent/README.md) (commit 48f8f5040b38ebf9c14378685653ccda6884eb78). Orient all true 016 lines over a single occupied projective point to have the identical finite residue v. Two different oriented sources in this bucket have ordinary product +2 or −5. Draw an edge for −5; let m be the number of vertices, e the number of edges, p=binom(m,2)−e. A triangle gives the real integral neutral field q=f+g+h of square 18, hence a true 018, with residue 3v. The same unoriented output cannot belong to two different buckets since its projective class determines that of v. Nor can an output reverse sign within the same oriented bucket, since 3v is nonzero in characteristic seven.

We claim e≤p+m/2+3u/2 where u counts *distinct unoriented outputs of triangles in this bucket*. Set δ=2e−m²/2. Nothing is required when δ≤0. Otherwise the norm-square of the sum of the m fields is 14m+2m²−14e≥0. For m≥10 this already prevents δ>0; at m=9 it gives e≤20. Thus a positive surplus is possible only for 3≤m≤8 and e≥m.

In a triangle, q has product 6 with each member. Any outside source also in another triangle with the same q must have product 6 with q; as its three products are either +2 or −5, all three must be +2. Two different triangles with the same output are therefore disjoint and have **no crossing edge**. A clique of four is impossible because the sum of four fields in a clique would have square 4, below the genuine neutral minimum 14. Thus if these two triangles exist, each remaining vertex sends at most four edges to the six triangle vertices, and e≤6+4(m−6)+binom(m−6,2) for 6≤m≤8. This is at most m²/4, a contradiction. So in every positive-surplus bucket all triangles have different actual outputs.

Finally summing |N(i)∩N(j)|≥d_i+d_j−m over edges gives 3u≥Σd_i²−me≥4e²/m−me=(2e/m)δ≥2δ. This proves the claim. Let z+,z− count all equal-bucket plus and minus pairs and let U=C028/2 count unoriented native 028 lines (can include nonunit). The unique actual 028 difference of each plus pair gives z+≤U. Summing proves the unconditional native estimate

    z− ≤ z+ + D/2 + 3n/2,     z+ + z− ≤ 2U + D/2 + 3n/2.

This replaces 7U/2 by 2U in the previous unconditional estimate without increasing the n coefficient. The independent Gram estimate 10z−≤16D+4U remains valid. The physical triangle argument does not require the exclusion of angle eight; the subsequent repricing uses [the independent all-rank angle-eight exclusion](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89).

## Reproducible original-coordinate verification

The checker reconstructs all 8,428 finite directions and four positive kernels, regenerates the 526 all-color, 525 no-genuine-026 and 514 no-genuine-018 scalar histograms, and replays fifteen exact rational identities in 221 coordinates. Only the required two degree-zero kernel resource caps are used. The on-disk b64 is compressed JSON with fully explicit multipliers; the optimizer is not needed. The low-B cutoff can also be released: the checker prints q and f for each unconditional supporting inequality n+T+qB≥f in the indicated scope. A bound with a smaller palette must not be applied to a bigger one.

    python -IBu verify.py ATLAS_DIRECTORY BASE_PY SOURCE_TAR_GZ ATLAS_PYTHON

Use the same source inputs as the cited native tangent proof. These lower bounds do not give a construction or a contrary upper bound.
