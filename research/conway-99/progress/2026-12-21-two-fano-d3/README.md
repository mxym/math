# Three private-zero components force at most fifteen eligible cocliques

Zhang, Yongxian

We rule out d=3, B=16 in the preceding two-Fano setting. If B=16 then n=12 and the rank-42 mod-seven ambient space is filled by the 28 independent zero marks, two orthogonal Fanos, and twelve residual coclique vectors. Each unoccupied corner would give an additional orthogonal norm-two vector, impossible even modulo seven, so all four are occupied and form four isolated A2 pairs. The remaining four labels split into Cartan blocks of sizes 1111,112,13,22.

Fix any one signed shore of a Fano. Its two corners each see exactly one of the two opposite-shore corners, by the induced matching of corners. The two opposite-shore corners have four neighbors each on the chosen shore and exactly two in common (the Fano cross design). Hence the five single sites on the chosen shore have numbers j=0,1,1,2,2 of neighbors among the two opposite corners.

The physical norm of a single site mark s is 28/9. Its projection onto f,g consumes 1/2, since just one Fano entry is ±1. Its projection onto zero marks is computed on the three ten-site components K. Each component gets exactly one zero neighbor of s, as the component sizes are equal and component constant relations force equal counts. The vector of its pairings with zero marks is (1/9)1 minus those three indicators. Its sum is 1/3 so the constant direction contributes 1/900: the zero Gram on 1 has eigenvalue 30/9, giving (1/3)²/[30·(30/9)]. On each component, with L=3I−A_K, the zero-sum part of the pairing vector is 1/10−e_i, whose contribution is the diagonal of the Moore–Penrose inverse (L+J/10)^{-1}−J/10, equal to 227/660 at all ten sites. (K is vertex transitive; the checker inverts the explicit rational matrix.) Thus after the zero/Fano projection the squared norm is R=28/9−1/2−1/900−3·227/660=434/275.

For each corner x with its A2 labels a,b, y_a+y_b=−w_x. At a single on the same signed shore as x this reads 2/5−(1_a+1_b)=2/5, so neither label occurs. For x on the opposite signed shore it reads 1_a+1_b=1−A_xs, using the corner residual formula. Thus at the single, exactly 2−j of the four corner A2 pairs have one listed label containing it, and the others have none. An empty pair contributes (1/5,1/5) C(A2)^{-1} (1/5,1/5)^t=2/25 to the projection norm; one membership gives 26/75. The sum is 8/25+(4/15)(2−j).

For the remaining four labels with binary membership indicators b, subtract also the quadratic form of C^{-1} on 1/5−b, with C a direct sum of the listed four-vertex path partitions. The result must be nonnegative over the reals and zero modulo seven: the orthogonal complement after all projections is in the radical of U modulo seven, and the 42-dimensional sum has a seven-unit Gram determinant. Each remaining label avoids every corner and hence meets this five-site part exactly once. Enumerate the 16 masks and require the five rows to yield column sums one. The row-mask counts for j=0,1,2 and joint shore assignment counts are:

| partition | masks at j=0 | j=1 | j=2 | feasible shore assignments |
|:---|---:|---:|---:|---:|
|1111|1|0|4|0|
|112|4|1|2|0|
|13|1|3|1|0|
|22|0|1|4|0|

The standard-library checker uses exact rational arithmetic and the path formula (C(A_l)^{-1})_ij=min(i,j)(l+1−max(i,j))/(l+1). Therefore B≤15 for d=3. The other components remain subject to the universal two-Fano bound B≤16, not yet sharpened by this calculation.


Run `python3 verify.py`.
