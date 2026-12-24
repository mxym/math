# Without the two neutral shells there are at least 12,406 actual 337s

Zhang, Yongxian

At modular rank 38 suppose only the raw G016 and G026 vanish. **B=G337≥12406**, where the charged markings are counted with their actual positive-charge orientation once, not divided or multiplied by two. This strengthens the [three-absences contradiction](https://github.com/mxym/math/commit/7658ba2c5f0a6715a0249a114ea5cbf5b983f16c); no bound on G018 from the B=0 face is carried across.

Use the same 162 coordinates, retaining all true 018 pairs and their actual finite residues with multiplicity. The true number of unoriented 022 lines is now
```
L022=4G018−28294−7G014/4−7G020/4−G024/4−G333−G335/2+B/2.
```
Indeed the general scalar row 2U=16A+2D+W−1316−56f−7S−V per maximal extension (average in [this calculation](https://github.com/mxym/math/commit/7dca05b6)) has W counting the eligible 026 lines plus true 337s. Every nonisotropic marking is eligible on 400 of the 17,200 extensions. Keeping W instead of setting it to zero therefore adds B/2 to L022 in this face. Equivalently use the full original scalar theta relation; for general G016,G026 there are also the terms G016/2+G026/4. The verifier asserts that the price does **not** use G337 as a signed equality. All 138 atlas equalities it does use are unrestricted color incidence equalities, besides G016=G026=0.

Use the 162-coordinate proof, multiplicities and finite test vectors defined in [the preceding manuscript](https://github.com/mxym/math/commit/7658ba2c5f0a6715a0249a114ea5cbf5b983f16c). The only extra types of input are:
1. For each genuine 024, at most twelve different finite half-split directions and at most eight genuinely distinct tangent neighbors on a fixed direction give E6²≤12(G024/2)(E6+2T0), 2T1≤8(E6+2T0) [independently verified here](https://github.com/mxym/math/commit/42f4245ad57878dc522c37d7c14b9fa7b661419b), with B unrestricted. Tangency at 15 yields the implemented affine q12/15 row.
2. The genuine 020 private-site price 8E8≤395G020+D1 [is here](https://github.com/mxym/math/commit/b9e152c0f8dc35af8691bec62646aa03b10b35c0). The true duplicate-stock ceiling D1≤90(G123−C123)−378G014 is in the [all-axis seven-split proof](https://github.com/mxym/math/commit/eba42de4cd9d88a7ff16f090424641a4cbaa5ecd). The 020 tangent-neighbor price uses only the genuine 018 pairs and both physical box stocks, with no 337 fields in its proof: fix a true 020 split and orient every tangent partner to have half-product −1. Every native neighbor and each of the eight sets in one regulus is a simplex of norm-13 vectors at mutual product −1, hence size ≤14 including the original. Each native neighbor occurs on all eight generators, each nonnative on one; summing the real degrees gives 16T0+2T1≤104E8. This is exactly the geometric derivation in [the tangent-neighbor paper](../2026-12-24-rank38-tangent-neighbor-price/README.md).
3. The tangible 028 count used here is the alternative a4−c4≤3(G028−C028)/2+T1/2, i.e. m≤3+b/2 for each nonnative norm-28 axis. This follows from the same actual mixed-box lower counts (0,0,0,2,4,8,15) at split degrees 1 through 7 used in the previous proof. Other changed tangent positions on the same mass and sphere inequalities are noted in the script. Its finite feature kernels are summed on actual pairs exactly as before (even probes on both norm 0 and 3; odd norm-3 probes include v=(1,0,0)).

There is no inventory interval, branch split or conjectural hypothesis. The exact 52 nonnegative and 53 signed row prices give the affine vector
```
B − 64732520590969996505/5218092629760164.
```
All 162 entries are checked, and this fraction lies strictly between 12405 and 12406. Use `python -I verify.py INPUT_DIR` with the same pinned public atlas and unrestricted rows as before, and sphere.py plus price.json beside the verifier. This is a necessary positive population lower bound, not exclusion of the entire region with raw G016=G026=0.


Independent cold replay passed all 162 rational coordinates and the stated strict constant; the verifier checks that G337 is not used as an equality. Exit 0.
