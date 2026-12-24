# The actual singular 016 shelf: two raw lines per defect force at least 911 positive 337 fields

Zhang, Yongxian

For a hypothetical rank-38 graph let \(D=G_{016}/2,\ F=G_{026}/2\) count all unoriented raw vectors on these two genuine shells, and let \(B=G_{337}\) count positive-charge 337 fields. Then
\[
 D,F\le2\ \Longrightarrow\ B\ge911,\qquad
 D\le2,\ B=0\ \Longrightarrow\ F\ge38.
\]
In particular at most two unoriented 016 lines and zero 337 force at least 76 *directed* raw 026 vectors. This is neither a graph exclusion nor a bound for arbitrarily populous defect shells. The signed polynomial price below does however hold over the whole rank.

### Filling the missing singular shelf

Use the 169 affine coordinates of the [previous genuine thirteen-type counting certificate](https://github.com/mxym/math/commit/6b46fc5c07a22a81522a0edc30344ea61febafef), with the same raw atlas and unconditional equalities. No 016, 026, or 337 is set to zero. In that proof fixed 016 half-splits were tested only by ordinary real Gram and mass; no norm-one chart is valid on this singular residue sphere.

Fix an orientation of any real \(q\) of squared length 16. An unordered split is the pair \(q/2\pm w\) of actual 018s. Thus \(w\perp q,\ w^2=14\). The halves belong to the 43-dimensional real perpendicular space. In the rank-38 six-dimensional square-determinant residue space mod 7, \(q\) is nonsingular of square norm 2. Its perpendicular complement has square determinant and is isometric to the standard dot product on \(\mathbf F_7^5\). Reduce the halves using \(1/2=4\) there; \(\bar w\) has norm **zero**, and can actually be the zero vector.

Sum positive kernels over all genuine splits of each \(q\), then over all \(q\) lines. For a parity-\(d\) signed/even function \(f\) of the finite scalar product and a test norm \(h\), the finite kernel is
\[
 P(x,y)=\sum_{z\in\mathbf F_7^5,\ z^2=h} f(x\cdot z) f(y\cdot z).
\]
It is a Gram kernel, including at \(x=0\). Multiply it entrywise by the real positive spherical harmonic kernel \(H_d(w\cdot w'/14)\) for dimension 43; \(H_1(x)=x,\ H_2(x)=(43x^2-1)/42\) are the only degrees receiving positive price. Both factors change by the same sign when a half is negated. Orient the pair to ordinary dot \(t\ge0\).

For \(t=1,2,3,4,6\) the two singular residues must be independent (dependent singular vectors pair to 0). Witt extension therefore reduces their finite kernel to the representative pair with dot \(t\bmod7\). For \(t=0\) the underlying box is \((16,28,28)\). If \(j\) of its two 028 axes are native, then exactly \(j\) of \(\bar w\pm\bar w'\) vanish:
* \(j=2\): both halves reduce to zero;
* \(j=1\): they are nonzero and equal up to sign;
* \(j=0\): independent perpendicular, exactly one is zero, or both are nonzero on one line with ratio \(\pm2,\pm3\).

Take the maximum of the product \(H_d(0)P(x,y)\) across these alternatives, **after multiplication**, to upper bound a sum known nonnegative. Reversing scalar signs is immaterial at \(t=0\), either by even parity or because \(H_d(0)=0\). The verifier independently enumerates the coordinate dot distributions by convolution on the five coordinates; the 12 base classes include the diagonal zero-zero, mixed zero, three proportional nonzero classes, and seven independent classes. The two directions of a mixed-zero pair agree by symmetry.

On the diagonal, \(\sum_q n_q=a_{10}\) as before. Exactly \(c_{10}\) halves in this sum reduce to zero: orient the two 018s \(f,g\) to dot 10, so \(q=f-g,\ w=(f+g)/2\); coincident projective residues here must have sign minus as \(10\equiv-18\pmod7\). This is **the same** \(c_{10}\) as the global angular census. The finite diagonal contributions are \(c_{10}P(0,0)+(a_{10}-c_{10})P(x,x)\) for nonzero singular \(x\); \(H_d(1)=1\). Each off-diagonal genuine box contributes twice per 016 axis: in particular type \((16,16,40)\) supplies four terms, not two. The other five box terms and ordinary half-products are determined by \(t=|s'-s''|/4\) for the two companion axis costs. These facts prove each full16 price row without any deletion or numerical assumption.

### A whole-rank-38 price and the two bounds

Write \(p_k\) for the multiplier of row \(k\) in price.json. Put
\[
 c=\frac{21780938834965532543705803855706821}{23913111066719795892955269559350},
 \quad b=p_{\rm Pmax}+p_{\rm q26q26},\quad a=p_{\rm budget26}.
\]
Here \(910<c<911\). With the preceding 169-coordinate normalization, \(H_0=C_{028}/2\), \(z_0\) is the number of native 028 center incidences of actual \((16,28,28)\) boxes, and \(L_{20}=G_{020}/2\). Define
\[
 Q=p_{\rm budget16}+p_{\rm zlim0}H_0+\tfrac12p_{\rm z0T}z_0+
       6p_{\rm r16r16}D+4p_{\rm r16q20}L_{20}+p_{\rm r16q26}F.
\]
Then for **all** \(D,F\),
\[
       B+(D-2)Q+(F-2)a+\tfrac12F(F-2)b\ge c.
\]
Indeed the independent exact verifier reconstructs 70 nonnegative rows and 50 vanishing rows at thresholds \(D,F\le2\), whose positive/signed rational combination is exactly \(B-c\) in all 169 coordinates. The three finite singular rows are new. To remove the thresholds replace \(2-D,2-F\) by zero; replace each upper-bound \(F/2\) on \(P\) or the 026-pair boxes by the true \(\binom F2\). In the other changed rows replace the assumed 016 cap 2 by the actual \(D\), using \(z_0\le DH_0,\ T_0+U_0\le21H_0+(D+11)z_0/2,\ W_{16,16,40}\le6D(D-1),\ W_{16,20,36}\le4DL_{20},\ W_{16,26,30}\le DF\). The corrections are exactly the displayed polynomial; see the preceding counting proof for the true-box justifications. No other positively priced row depends on an upper bound on \(D\) or \(F\). In particular all three new singular Gram rows are unconditional.

When \(D\le2\), the negative or zero correction \((D-2)Q\) may be discarded. The lower bound \(c-(F-2)a-F(F-2)b/2\) is decreasing at integers \(0\le F\le38\); at \(F=37\) it is strictly between 24 and 25. This proves both stated integral necessities even when one of the two raw shells is empty.

Run **python -I verify.py INPUT_DIR** next to price.json, on the same atlas.json.gz and unres.json.gz as the preceding proof. Only the Python standard library is used; both decompressed source hashes are checked.

Independent cold replay reproduced all twelve singular pair classes, thirteen physical axis types, and all 169 coordinates with 70 positive and 50 signed prices, including the integer thresholds. Exit 0.
