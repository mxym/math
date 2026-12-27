# At the selected physical price E=212, only two single-copy classes remain

Zhang, Yongxian

This ledger is restricted throughout to the selected rank-42, determinant-49, no-Fano, N333=412 and (M,S)=(0,1) physical frame. Write u for the number of nonzero residue stations, m for the number of actual copies of the unique extra norm-23 column s, n for the number of exceptional stations, and r=rank_R K. Here the physical total E is fixed at **212**. The rank of the 99-graph being examined (42) is not the small defect rank r. Combining the published exclusions, every remaining graph in this stratum must be in one of the following two classes:

| radial C | u | m | n | real defect rank r |
|--:|--:|--:|--:|--:|
|212|35|1|36|6|
|212|35|1|36|7|

These are **remaining cases, not examples or an assertion of existence**. The full E=212 stratum and the larger rank-42 problem remain open.

**Latest change.** The [earlier ledger](https://github.com/mxym/math/commit/45754170ab3b6d29705801187c6351dd48d832dc) also retained (35,2,37,6). That entire double-copy row is now [excluded by the signed joint-field proof](https://github.com/mxym/math/commit/984dd1391876b52b4d42520b582138d4524542af): zero or one exterior common neighbor is impossible, and with two exterior common neighbors the last seven transferred histograms give 5,642 joint sign inventories, 5,469 empty colors plus 173 strict integer separations over 238,271 row columns. This is a complete exclusion of that physical row only, not of either single-copy row or the whole stratum.

**Inputs and deductions.**
- The [physical rank study](https://github.com/mxym/math/commit/ea657b0b6ebac779190b05771d9c3fbaa5afe519) gives r∈{5,6,7}; the [last rank-five proof](https://github.com/mxym/math/commit/1ef8ccced5891ba38203db542243e4541f40f8e9) excludes r=5. The [last C198 proof](https://github.com/mxym/math/commit/792c8fbc1e05d540db3325328d49383bec44e1ff), together with its cited lower radial layers, forces C=212 when E=212.
- By the [physical support and repetition theorem](https://github.com/mxym/math/commit/33b34b6a09ec2ba053653aa906b2e8046defbf6f), m≤2. At E=C every local nonnegative surcharge is zero. The only exceptional sites are then the u positive-price sites and the m copies of s: nonmutual sources and positive-price zero-residue sites would cost a surcharge. Therefore n=u+m. Each nonzero residue costs at least six, whence u≤floor(212/6)=35.
- [Every such physical defect requires at least 35 sites](https://github.com/mxym/math/commit/bbcb44fa670baada9167668f1896300b4ac46a71). At n=35 the same [35-site rank-six proof](https://github.com/mxym/math/commit/792c8fbc1e05d540db3325328d49383bec44e1ff) eliminates r=6 regardless of C.
- When m=2 the equality of the two true columns puts a native station difference in the range of K. This forces support ≥37 at [r=6](https://github.com/mxym/math/commit/7e4a800dea88d62bf8093a3daa28bcd07321743b) and ≥39 at [r=7](https://github.com/mxym/math/commit/1095a4559940e80b85732df8da0ab908588afe0b).
- The only cases with n=35 and m≤1 are [u35,m0,r7](https://github.com/mxym/math/commit/3890ab07b1c964c43d5d9d746c069247f16f05df) and [u34,m1,r7](https://github.com/mxym/math/commit/db3aee19ea039b35aa480b0bdc2afefaaab1064e); both are now excluded. If m=2 and u≤34 then n≤36 violates the repeated-site support bound. Consequently all u≤34 are excluded. The table is obtained by direct integer elimination, not by dropping a residual branch.

For u=35 the 35 nonzero stations necessarily consist of 34 tariff-six points and one tariff-eight point: the minimum 210 leaves exactly two excess units. Both remaining rows have that same multiset.

Run `python3 -I -B verify.py` for the complete index ledger. The heavy preceding physical proofs are cited above; this checker only verifies their intersection.