# A paid, whole-rank joint marking inequality: with at most one 016, zero 337 forces at least 102 unoriented raw 026 lines

Zhang, Yongxian

Here “inventory lines” means distinct actual vectors up to antipodal sign, **not** linearly independent vectors. Write \(D=G_{016}/2,\ F=G_{026}/2,\ B=G_{337}\). These are raw ordinary populations; \(B\) counts the positive-charge fields once. On every rank-38 Conway candidate the following hold:
* if \(D\le1,\ F\le1\), then \(B\ge5080\);
* if \(D\le1\) and \(B=0\), then \(F\ge102\), i.e. the raw directed population \(G_{026}\ge204\).
Both defect shells are allowed to occur. The formula below applies even for \(D>1\), but no claim that this proves the graph impossible is being made.

### Parameterized consequence of a single rational certificate

Let \(p_k\) denote the positive multiplier of row \(k\) in the supplied price.json. Put
\[
 c=44480368441814519723906127828372155547851/
 8756253034015497092440740220569582000,\quad
 a=p_{\text{budget26}},\quad b=p_{\text{Pmax}}+p_{\text{q26q26}} .
\]
The rigorous constant satisfies \(5079<c<5080\). Let \(L_s=G_{0s}/2\), \(H_0=C_{028}/2\), and \(z_0\) the number of native 028 center incidences in real \((16,28,28)\) boxes, as in the thirteen-type theorem. With \(D,F\) *arbitrary* define
\[
\begin{aligned}
 Q={}&p_{\rm budget16}+3p_{\rm X3}L_{24}+p_{\rm w1}L_{22}
   +p_{\rm zlim0}H_0+p_{\rm z0T}z_0/2\\
  &+6p_{\rm r16r16}D+4p_{\rm r16q20}L_{20}+p_{\rm r16q26}F .
\end{aligned}
\]
Then the certified, common-population relation on the **entire rank-38 domain** is
\[
       B+(D-1)Q+(F-1)a+\binom{F}{2}b \ \ge\ c.                 \tag{1}
\]
It uses exactly the same actual 016 fields and physical four-corner boxes in every term. For \(D\le1\) the \(Q\) term is nonpositive, so it may be discarded to obtain a necessary lower bound on \(B\). For \(0\le F\le101\) the right lower bound decreases with integer \(F\); at \(F=101\) it is strictly between 36 and 37. Thus \(B=0\) really implies \(F\ge102\). No numerical optimizer is required to verify (1) or its rounding.

### Building rows from genuine fields

Take the [unrestricted rank-38 colored counting rows](../2026-12-21-rank38-unrestricted-colored-cover) and their 138-coordinate atlas, with only identified unconditional ordinary nonnegative rows and colored equalities. Do **not** set any of \(G_{016},G_{026},G_{337}\) to zero in the certificate. Add ten \(a_t\) for all unordered pairs of unoriented actual 018s at absolute real angle \(t=0,1,2,3,4,5,6,7,8,10\); three subsets \(c_3,c_4,c_{10}\) for pairs with coincident projective residue; seventeen variables for the [thirteen true box types and all native-028 distinctions](https://github.com/mxym/math/commit/67846254ab010b53a1be8be5b7b7d2cfa396fde0); and the count \(P\) of actual 026 antipodal pairs of lines having absolute real product 14. There are **169 affine coordinates**, counting the constant once. Equal residues of different lines are possible only for \(t=3,4,10\), with oriented residue signs respectively minus, plus, minus when the ordinary dot is nonnegative. The total true 018 line count is \(N=G_{018}/2\).

The six global angle rows are real Gram kernels times actual finite \(\mathbf F_7^6\) probe kernels, exactly as in [the previous 018 angle certificate](https://github.com/mxym/math/commit/7658ba2c5f0a6715a0249a114ea5cbf5b983f16c), now summing the two additional actual angle types and their coincident correction. For probe costs \(u\), weights \(w\) and degree \(d\), enumerate all six-coordinate probes of cost \(u\) over \(\mathbf F_7\) and weight the two dot products by the same even/odd test vector. The resulting kernel and its product with \(1,t/18,(44(t/18)^2-1)/43\) for \(d=0,1,2\) are positive semidefinite; orienting a field differently does not change their product. Include the diagonal \(N\) times. The verifier recomputes these kernels (including the independent degenerate and dependent-pair cases) without fetching any tables.

For a fixed-cost \(q\) with \(s=16,20,22,24,26\), the sum of the number \(n_q\) of its physical splits is \(a_{(36-s)/2}\). Every unordered box contributes to \(\sum n_q(n_q-1)\) **twice per axis of that cost**. For \(g=18-s/4\), its half-products have absolute magnitude \(t\), one quarter of the difference of its other two costs. The rows called mass are the nonnegative sums of \((n_q-k)^2\) for integer \(k\). The real degree-two rows use the traceless Gram kernel \((43(t/g)^2-1)/42\) in the 43-dimensional real hyperplane of the \(-4\) space. For \(s=20,22,24,26\), \(g\) is nonzero mod seven; the exact finite five-sphere positive kernels from [the four-shelf proof](https://github.com/mxym/math/commit/236930d2f7afa3cb378fa5bef28af852f411d848) apply at all the actual angles. The normalized finite form on \(q^\perp\) is square type at the first three costs, nonsquare type at 26, by the determinant. An equal normalized projective line of two different splits is counted with the kernel's diagonal coefficient, not its tangent coefficient: equality is exactly having a zero-residue 028 among the two other axes. For no other one of these two axes is its cost divisible by seven. At \(s=16\) the split residue is singular; the verifier deliberately uses only the ordinary mass and real 43-dimensional row, not a finite norm-one kernel.

The paid-022 and paid-024 quadratic rows use the [preserved physical subset after deletion](https://github.com/mxym/math/commit/b8cc76819c46cc2911380d2f0a519b55f03d9364) and the thirteen-type theorem above. For example \(A^2\le L\,K\) with \(A=(E-C)_+\) implies \(K-2k(E-C)+k^2L\ge0\) for every \(k\ge0\), also when the undeleted expression is negative. The 028 supply rows cnMore, a4non and z0T use the literal small-016 box incidences from the thirteen-type theorem. The two short-axis reverse bounds \(r16r16,r16q20\) are the four-dimensional exact sphere caps 12 and 4 from the accompanying weighted-twenty proof. The row \(r16q26\) is just uniqueness of a fixed perpendicular 016/026 pair of axes (cost sum \(42>40\)); \(q26q26\) uses uniqueness for two distinct 026 axes (sum 52). All positive multipliers actually used in price.json are independently reconstructed, component by component. No rounding is used in generating their exact sum.

### Why the price is valid without the two thresholds

On the subdomain \(D\le1,\ F\le1\), use the at-most-one formulas from the cited physical prices and the two budget rows \(1-D,1-F\). The ordinary Farkas identity is
\[
 \textstyle\sum p_i R_i+\sum e_j H_j=B-c
\]
in all 169 coordinates; the verifier checks exactly 97 positive and 54 signed zero-row multipliers. To lift it to arbitrary \(D,F\), replace the two budget rows by zero, the \(P\) price by \(\binom F2-P\), and the 026/026 price by \(\binom F2-W_{20,26,26}\). The other replacements use
\[
 X\le3D L_{24},\quad W_{16,22,34}\le D L_{22},\quad
 z_0\le D H_0,\quad T_0+U_0\le21H_0+(D+11)z_0/2,
\]
\[
 W_{16,16,40}\le6D(D-1),\quad
 W_{16,20,36}\le4D L_{20},\quad W_{16,26,30}\le D F.
\]
All are simultaneous true-box counts. The differences of the changed rows are precisely the two polynomial corrections in (1), including the signed \(D-1\) or \(F-1\) when an inventory is zero. No other used row depends on these thresholds. This proves (1) with no assumption on any shell. Raw 026, including possible nonunit vectors, is intended; this need not force 102 distinct **unit** sign patterns.

### Reproduction

Put verify.py and price.json together. Run \`python -I verify.py INPUT_DIR\` on the same atlas.json.gz and unres.json.gz as the preceding three-absent proof. Both original uncompressed input hashes are verified, followed by the exact finite/physical rows and the rational dual identity. The proof is a strict population necessity, not a construction and not a full rank-38 exclusion.

Independent cold replay of the standard-library companion exited 0 and reproduced the stated complete finite counts or exact coordinate identities.
