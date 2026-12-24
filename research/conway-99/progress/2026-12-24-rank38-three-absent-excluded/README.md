# Rank 38: at least one of 016, 026 and 337 must occur

Zhang, Yongxian

**Theorem.** A Conway 99-graph of modular rank 38 cannot have all three raw inventories G016=G026=G337=0. No constraint at all is placed on the other inventories (in particular 018, native or nonnative 028, and 022). This eliminates the *whole* formerly open population band G018=7952…12978 on that face, not just either endpoint. It does not preclude positive 337 with both neutral types absent, does not settle other rank-38 faces or other ranks, and is not a solution of the full graph problem.

## Count the actual 018 lines only once

Let n=G018/2. Choose one representative on each antipodal pair of actual norm-18 fields. An unordered pair of distinct lines has absolute real product t in {0,1,2,3,4,6,7,8}: the known general bound is ten (9f9132db5b9b66960ab7e454562da1a9de362627), ten and five would give neutral integer differences of norms 16 and 26 after orienting the pair together, and nine is excluded at every rank (bae7f7c414e2ed78ac92581b54b116fcf463504d). The counts for t=6,7,8 are exactly the already used physical E6,E7,E8, since the difference field gives the corresponding split, with no orientation factor. For t=0,…,4 call the unordered counts a0,…,a4. The total of the eight counts is n(n−1)/2. In particular, for every integer k twice their sum is ≥(2k−1)n−k². Only k=5200 and 5250 are needed; no assumption that n is near either one is required.

The rank-38 residue space is the nondegenerate six-dimensional F7 space of square determinant used in the [public four-shelf proof](https://github.com/mxym/math/commit/236930d2f7afa3cb378fa5bef28af852f411d848). Its isometry class is the sum of six squares. Reduction preserves inner products modulo seven. All genuine 018 fields have norm 4 mod 7, so none maps to zero. **Multiple genuine lines can map to a single residue line.** Let c3 and c4 be the subsets of a3 and a4 with the same projective residue. Those are the only possible coincident residues for two distinct lines, since their finite product must be ±4 mod 7.

Every t=4 pair supplies exactly one split of its norm-28 difference after orienting to product +4. That difference has zero residue precisely for the c4 pairs (if residues are equal up to sign, actual dot +4 requires them to agree). Thus c4 counts all splits of native axes, and a4−c4 counts all splits of nonnative axes, across the very same T,U box inventories. On a native axis with m≤7 splits, m≤6+C(m,2)/21 and C(m,2) is the number of mixed or complementary boxes on it. Hence c4≤3C028+(T0+U0)/21. On a nonnative axis the [finite split census](https://github.com/mxym/math/commit/2b989bcb62b507a1c90108153c503f7aaece8c42), combined with the [seven-split bound](https://github.com/mxym/math/commit/eba42de4cd9d88a7ff16f090424641a4cbaa5ecd), gives m≤(34+b)/7, where b counts *mixed* boxes: its lower b sequence for m=1,…,7 is 0,0,0,2,4,8,15 (and m=0 is immediate). Summing yields a4−c4≤17(G028−C028)/7+T1/7. These are the rows cnMore and a4top.

## Six positive kernels on the full population

Normalize each real vector to a unit vector in the real 44-dimensional −4-eigenspace. For d=0,1,2 define H0(t)=1, H1(t)=t/18 and H2(t)=(44(t/18)²−1)/43. These are PSD Gram kernels: the constant, the vectors themselves, and the traceless symmetric tensors of degree two. For z in F7 write |z| for its least absolute residue, and choose sign positive on 1,2,3 and negative on 4,5,6. An even test vector v of length 4 defines f(z)=v[|z|]. An odd test vector v of length 3 defines f(0)=0 and f(z)=sgn(z)v[|z|−1] otherwise. Use parity d mod 2. For probe norm h=0 or 3 put
```
P(x,y) = sum_{w in F7^6, w·w=h} f(x·w) f(y·w).
```
The zero probe at h=0 is included. P is a Gram kernel by construction. Hence H_d(t)P(x,y) is positive semidefinite (the product of the two feature maps is their tensor product), and the sum over all ordered pairs of our n true fields, including the diagonal, is nonnegative. Because the two factors have the same parity, changing the sign of either real representative does not change the product.

For distinct physical lines orient so t≥0. If the residue vectors x,y are independent, their Gram matrix is determined by t mod 7: Witt's extension theorem identifies any two such ordered pairs with the same Gram, including the case of degenerate two-dimensional span. In the dependent cases the ordered residues are (x,−x) for t=3 and (x,x) for t=4, not the independent representatives at those values. Denote the independent P-values by P_j, and the parallel values by P_±. The actual row is
```
n P_+ + 2 sum_t count(t) H_d(t) P_(t mod 7)
      + 2 c3 H_d(3)(P_-−P_3) + 2 c4 H_d(4)(P_+−P_4) ≥ 0.
```
The six (d,h,v) used are (0,3,(0,0,1,−1)), (0,3,(0,1,−1,0)), (0,3,(6,−1,−1,−1)), (1,0,(0,1,1)), (1,3,(1,0,−1)), (2,0,(1,1,1,1)). The last is simply the ordinary real quadratic Gram counted over the full line population, up to the number of probes. No floating eigenvalues, finite-code caps, or formal combinations standing in for real fields are used. The Python code computes each needed integer P by an exhaustive six-coordinate convolution on three F7 sums (norm, dot with x, dot with y). Each table counts exactly 117649 probes before restricting the norm.

## Rational contradiction and reproduction

Start with the publicly archived 138 affine atlas. Extend its coordinates by the same 17 genuine mixed-box variables in the four-shelf proof and then the seven a0,a1,a2,a3,a4,c3,c4 above, so including the constant there are 162 coordinates. In addition to the just-proved rows, we use precisely:
* the four-shelf zonal and real quadratic Gram rows, the exact full mass rows on 020/024, and the native seven-split cap shared by mixed and complementary boxes, all in [the four-shelf paper](https://github.com/mxym/math/commit/236930d2f7afa3cb378fa5bef28af852f411d848);
* the true 020 tangent-neighbor bound 16T0+2T1≤104E8 from [the tangent-neighbor price](../2026-12-24-rank38-tangent-neighbor-price/README.md);
* the [38-sphere price](https://github.com/mxym/math/commit/394810f9803970032b6c9910e8bdc3b178fc61a4) 1444L022−38E7+152U0≥0 and the genuine absence of 018 splits, which makes x4,y3,z7 zero as in [the preceding bound](https://github.com/mxym/math/commit/8163b13676f80b3e95424a769bdefb7f75c8bd18).

The 37 nonnegative and 72 signed multipliers in price.json produce the vector (0,…,0,−1) exactly, contradicting nonnegativity. Neither the provisional finite sphere ≤17 nor even the stronger later ≤12 cap is needed. No finite branch split, numerical infeasibility verdict, or conjectured inventory bound is needed.

Put verify.py, sphere.py (unchanged previous public source), and price.json in the same directory. Run `python -I sphere.py` for the inherited finite zonal positivity check, then `python -I verify.py INPUT_DIR` with the same public atlas.json.gz and unres.json.gz used and pinned by SHA-256 in the preceding paper. The second command checks this entire contradiction with exact integer and rational arithmetic using only the Python standard library. Output: `PASS None None coordinates 162 nonnegative prices 37 signed 72 constant -1`.


Independent cold replay reproduced every nonempty principal-minor test of the two inherited finite projectors and the exact 162-coordinate contradiction, with 37 nonnegative and 72 signed prices and constant −1. Both programs exited 0.
