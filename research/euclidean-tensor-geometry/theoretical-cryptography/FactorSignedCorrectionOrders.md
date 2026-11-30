# Signed correction orders for certified echo contraction

The [signed cut compressor](FactorSignedCutCompression.md) drops entries only after their signs have already been computed at its partial interface. A triangle-inequality bound can lose more cancellation higher in the tree. This note restores selected **orders of the dropped signed tables**, with a rigorous output error for the remaining terms and for optional sparsification of the corrections. It remains a conditional efficient simulator, not a generic bound on successful list sizes.

## 1. An exact correction polynomial

For a tree node \(S\), write \(M_S(u,v)\) for the bilinear merge on its two children. As a linear map on their tensor product, its \(2\)-norm is \(m_S=\sqrt{b_S}\), computable from two binary ranks as in the companion note. Let \(\widetilde U_S\) be the original kept table and \(D_S\) the table *actually dropped* at that node. This latter table is known explicitly: before clipping, it is computed from the two kept child tables, not from the unknown exact children. At an internal node
\[
 \widetilde U_S=M_S(\widetilde U_L,\widetilde U_R)-D_S.
\]
At a leaf the true table is \(\widetilde U_S+D_S\). Define vector-valued polynomials by
\[
 U_S(t)=
 \begin{cases}
 \widetilde U_S+tD_S&\text{at a leaf},\\
 M_S(U_L(t),U_R(t))-(1-t)D_S&\text{otherwise}.
 \end{cases}                                                    \tag{1}
\]
Induction proves \(U_S(0)=\widetilde U_S\) and \(U_S(1)\) equals the true table. This is a polynomial identity, not an asymptotic expansion. Degree is at most the number of leaves under the node. With a separate \(t_S\) per dropped table, the higher-degree monomials are multi-affine and only involve antichains of tree nodes: a local \(t_SD_S\) term contains no child variable, and products only merge disjoint child trees. A single common variable groups them by correction order.

Let \(C_{S,j}=[t^j]U_S(t)\). In particular \(C_{S,0}=\widetilde U_S\); at any internal node, for \(j\ge1\),
\[
 C_{S,j}=1_{j=1}D_S+\sum_{i=0}^{j} M_S(C_{L,i},C_{R,j-i}).       \tag{2}
\]
Compute low orders using their **actual signs**. Even a large norm \(\|D_S\|\) can produce zero first-order effect when paired with its exterior signed environment. A higher-order correction can remain nonzero even when all first-order contributions sum to zero.

## 2. Tail and approximate-coefficient certificates in physical units

Let \(A_S\) be a scalar polynomial with nonnegative coefficients, constant zero, and coefficient bounds \([t^j]A_S\ge\|C_{S,j}\|_2\) for \(j\ge1\). At a leaf start with \(t\|D_S\|_2\). At each internal node, (2) validates the recurrence
\[
 A_S(t)=t\|D_S\|_2
   +m_S\big(\|\widetilde U_R\|_2 A_L(t)
            +\|\widetilde U_L\|_2 A_R(t)+A_L(t)A_R(t)\big).        \tag{3}
\]
The norm factors may be rigorous dyadic upper bounds. Degrees remain at most the leaf count, so scalar polynomials are readily computed exactly using rational upper bounds. Each genuinely approximated low-degree coefficient can further tighten its scalar bound to \(\min([t^j]A_S,\|W_{S,j}\|_2+e_{S,j})\) before processing ancestors.

For explicit approximate coefficient tables \(W_{S,j}\) and certified errors \(e_{S,j}\), combine as (2) and then discard a vector of known norm upper bound \(d_{S,j}\). Set \(W_{S,0}=\widetilde U_S,\ e_{S,0}=0\). A valid propagated error is
\[
 e_{S,j}\ \le\ d_{S,j}+m_S\sum_{i=0}^{j}
 \left(e_{L,i}\|W_{R,j-i}\|_2+
        \|W_{L,i}\|_2e_{R,j-i}+e_{L,i}e_{R,j-i}\right).           \tag{4}
\]
Here the right side defines a *computed upper bound* for the actual error; at a leaf only the local coefficient discard matters. Equation (4) is the same tensor bilinearity used for one table, now only at a fixed correction order. Orders above the cutoff never affect lower coefficients. All computations cost polynomial time in the degree cutoff, the explicitly retained list sizes, and phase input size. Sizes of the not-generated exact coefficient tables are irrelevant to verification.

If the physical bias was \(\beta=\gamma U_{\rm root}(1)\) on the scalar root, order \(k\) produces
\[
 \widehat\beta_k=\gamma\sum_{j=0}^{k} W_{{\rm root},j},\qquad
 |\beta-\widehat\beta_k|
 \le |\gamma|\left(\sum_{j=0}^{k}e_{{\rm root},j}
                    + \sum_{j>k}[t^j]A_{\rm root}\right).        \tag{5}
\]
This uses precisely the physical scale left by [Clifford elimination](FactorLocalKernelCancellation.md). A cutoff controlling ordinary unscaled bias need not control the right side of (5). The order-zero construction with unrefined \(A(1)\) is the original absolute-error bound. With exact coefficients through the full degree, the result is exact but may be expensive. With small lists the resulting error bound may or may not certify a decision gap; no universal successful cutoff or list policy is proved.

## 3. Elementary signed regressions and replay

Take the one-bit by one-bit character matrix \(H=\left[\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right]\) and work with unnormalized raw tables (the final \(2^{-|S|}\) is then applied separately). Let true left and right tables be \((1,-1)\), \((1,1)\), arising from the Boolean phase \(x+xy\). Dropping only the second left entry has a positive norm certificate at order zero, but its exact first-order contraction with the full right table vanishes. The one-hole proof certifies **zero error**. Dropping both second entries gives the correction polynomial \(1+0t+t^2\): the two first-order terms cancel, and the second-order term supplies the difference. This warns against treating zero first-order effect as a proof that the total error vanishes.

The method is a specialized polynomial use of multilinearity in a known signed contraction tree. It does not claim to introduce tensor truncation, approximate environments, or general low-width simulation. See [Markov–Shi](https://doi.org/10.1137/050644756) for simulation by contraction and [Vidal](https://doi.org/10.1103/PhysRevLett.91.147902) for bounded-entanglement simulation. The present certificate differs from using the unsigned \(L_1\) of deleted physical terms, or assuming that a small unscaled contraction error has the right decision units.

`python3 verify_factor_signed_correction_orders.py` with the two neighboring exact helpers compares 700 bounds to brute-force signed sums on random affine cells; it checks both nonzero signed corrections and strictly improved bounds, including the one-hole and two-hole examples. In those tests the internal vectors are unnormalized integers, so the final factor \(2^{-n}\gamma\) converts the same certified errors to physical units.
