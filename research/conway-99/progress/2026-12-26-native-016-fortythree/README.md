# Angle-three-free 016 inventory in any fixed maximal extension

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), fix any maximal marked extension, and take a subfamily of its eligible genuine unoriented 016 lines with no mutual ordinary absolute product three. **Its size is at most 43.** At rank 42 the sole extension sees the entire inventory, so, writing D and T for genuine unoriented 016 and 026 counts, **D≤43 when T=0; in general D≤min(86,43+T)**. This is not a bound of 43 on the union over different extensions at rank 38 or 40, nor an entire-rank exclusion.

## Why four buckets determine the real Gram

In the [determinant-49 extension](../../maximal-marked-lattice), the residues of eligible lines lie in the anisotropic plane over F7. The bilinear product in field coordinates reduces to its plane product; in basis diag(2,2) every norm-two residue up to sign has representative (1,0), (0,1), (2,2), (2,−2). Orient each physical field accordingly. Use the [unrestricted 016 angular bounds](../2026-12-26-rank38-angle-five-global-prices), including the [all-rank exclusion of absolute product six](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). The only allowed off-diagonal absolute products are 0,1,2,3,4. Removing mutual absolute-three pairs makes the ordinary product a single-valued lift of its residue: 0→0, ±1→±1, ±2→±2, ±3→∓4. Thus the four buckets have real constant matrix
```
C = [ 2  0  4  4
      0  2  4 -4
      4  4  2  0
      4 -4  0  2 ].
```
If Z is the zero-one bucket indicator, the ordinary Gram is G=14I+Z C Zᵀ. In particular each bucket of m vectors has m−1 independent contrast directions of eigenvalue 14; its pair differences are orthogonal to all external buckets. More generally the same contrast conclusion holds among any no-angle-three family in the **original** residue space at any rank: equal norm-two residues have identical products with a different residue by the unique lift. This last assertion does not require that all the residues lie in one extension.

## Exact obstruction to 44

Take any 44 of the eligible lines if possible. For occupied buckets I with positive sizes m_i, write k=|I| and V=diag(m_i). On their normalized means the Gram is 14I+√V C_I √V, similar to 14I+C_I V. Its other 44−k eigenvalues are 14. The proof enumerates **all 16,215 labelled** nonnegative quadruples of sum 44, testing all principal minors of the mean Gram as integers. Every one of the 376 positive-semidefinite cases is positive definite; singular possibilities are tested, not thrown away. Then the fields span the 44-dimensional real −4 eigenspace.

At each graph vertex take its signed row t in the matrix with these fields as columns. Its orthogonal projection value tᵀG⁻¹t is exactly 4/9, the diagonal of (3I−A+J/9)/7. Since t and adj(G) are integral, 9 divides det G. None of the 286 positive-semidefinite cases meeting both orthogonal bucket-pairs has this property. Of the remaining 90 cases, the 20 passing determinants are, modulo interchange, exactly (m,n)=(2,42),(6,38),(11,33),(15,29),(20,24) in a single orthogonal pair.

Write s,t for the absolute signed coordinate sums on the two buckets and h for the total number of nonzero evaluations at this vertex. Inversion of 14I+2J gives h=56/9+s²/(m+7)+t²/(n+7), with s+t≤h≤m−((m−s) mod 2)+n−((n−t) mod 2), and h≡s+t mod 2. The only rows from all five cases are (s,t,h)=(0,8,8),(0,28,28), both for (15,29). The sum of the 15 fields would vanish at every vertex, whereas its squared norm is 15(14+2·15)=660. This excludes 44.

## Restoring the missing angle and scope

By the [physical angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), orient an acute-angle-three pair u,v so the short difference u−v of square 26 is a genuine signed-unit field. The resulting unoriented 026 line determines its unordered 016 pair: choosing one orientation of the difference, a second pair would yield two decompositions into signed norm-16 fields, contrary to [016 uniqueness for any nonzero sum](../2026-12-24-all-016-sidon). Hence b₃≤T for unordered pairs. Remove one endpoint of each angular-three pair (repeated endpoints only help); the survivors have no such pair. This gives the stated restored bound, using the earlier unrestricted D≤86 at rank 42.

Reproduce with `python3 -IB verify.py`. The checker uses no optimizer or numerical eigenvalue calculations.

Independent cold replay: exact 16,215 labelled multiplicity charts, 376 positive-definite, zero singular, 20 determinant cases; all excluded by the stated diagonal test. Exit status 0.
