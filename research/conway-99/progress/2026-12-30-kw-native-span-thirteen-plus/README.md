# The native-span strata of kw after dimension twelve

Zhang, Yongxian

In rank 38 let the genuine marker families be exactly 018,026,024,230 (kw). Let J count the original-native Hoffman sets, N the unoriented genuine 018 axes, and T the unoriented genuine 026 axes. For lower bounds on the real span of the centered native indicators, the following are necessary. They do not assert existence or exclude kw by themselves.

| native span at least | J at least | N at most | T at least |
|---:|---:|---:|---:|
| 13 |16|2,644|55,675|
| 14 |16|2,571|56,657|
| 15 |18|2,429|58,442|
| 16 |20|2,256|60,146|
| 17 |21|2,110|61,771|

The [dimension-twelve account](https://github.com/mxym/math/commit/5a6d9a55da4a0499b6ef06fdee86ad11c2afc4ad) supplies J≥15, N≤2,720, T≥54,724 and all of its original-coordinate rows. By [absence of 226 and the 018 span bound](https://github.com/mxym/math/commit/bf2fa124241d510fa548ae0a2a7ec833f2056ab5), the real normalized 018 directions lie on a sphere in dimension at most 44 minus the native span, and have span at least 27. If dimension is smaller than a stated upper bound, isometrically include it into the indicated dimension. The pre-existing dimension-32 inequalities therefore still apply in all these cases.

**Actual pairs and extra positive semidefinite rows.** Use the 16,856-point sphere of norm 4 in the known six-dimensional square-determinant space over F7. The four explicit relation weight rows in the verifier define symmetric matrices K on that sphere: order the relations as products 0,…,6, then identical, antipodal (the latter two separated from the equal-product bins). For each row, the verifier computes the entries of its square matrix K² for actual pair representatives by summing K(x,z)K(z,y) over all z. Isometric extension for one/two-dimensional subspaces shows the value depends only on the named relation: equality and antipodality are already separate, and otherwise the two labeled vectors are independent, even when the restricted form is degenerate. Thus K² is a finite positive semidefinite kernel, with the verified parity under either sign change. The construction needs no guessed eigenvalues and does not require these four kernels to be an exhaustive list.

Pull back the finite kernel under the actual residue map (retaining repeated residues), and multiply entrywise by the real normalized spherical harmonic kernel of the indicated degree. The signs cancel. Positivity of the quadratic form on the all-ones vector is exactly the row with diagonal N and doubled unoriented pair sum. At products 3,4,10 apply the already verified physical collinear correction rather than assuming distinct axes have distinct residues. Only the explicit rows used by the certificates are reconstructed. The 15 sparse rational identities contain 2,630 terms, with positive coefficients on inequalities and arbitrary signed coefficients only on equalities.

**Replay.** Run `python3 -IBu verify.py OLD_VERIFY [atlas base stock upper station flags]`, where OLD_VERIFY is the preceding dimension-twelve verifier and the optional six arguments are its published input paths. The program cold-replays that account first, then checks the full relation table and every coefficient in the original 221-dimensional space. Only the Python standard library is used.

The [fifteen-set theorem](https://github.com/mxym/math/commit/ad10590e50e9b53e8696fe55cbf334ec798cee7d) and the preceding unconditional J≥15 imply the first row throughout kw.
