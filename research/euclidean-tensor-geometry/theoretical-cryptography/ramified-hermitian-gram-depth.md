# Exact Haar and the one-bit boundary of a ramified Hermitian Gram map

The usual differential test for a Gram map misses a leading quadratic diagonal digit in ramified residue characteristic two. For a supplied affine ball of tall matrices, we compute exactly when the entire Gram perturbation is Haar on the image of the differential. The threshold depends on the **different exponent minus twice the ambient norm valuation**. Exactly one step before that threshold, the law is either Haar or uniform on a concrete index-two subgroup; there is no intermediate loss. A characteristic linear functional of the ambient form decides which, and the exceptional probability for a uniform supplied frame is explicit.

This describes a known forward law under a specified random perturbation. It does not infer an unknown vector, construct an embedding with prescribed Gram matrix, or concern a particular cryptosystem.

## 1. Statement

Let \(K/F\) be a separable ramified quadratic extension of nonarchimedean local fields with finite residue field \(\kappa=\mathbb F_q\) of characteristic two. Write \(O_K,O_F\) for the rings of integers, \(\mathfrak P,\mathfrak p\) for their maximal ideals, \(d\) for the exponent of the relative different \(\mathfrak D_{K/F}=\mathfrak P^d\), and \(*\) for conjugate transpose. Fix \(\pi\) generating \(\mathfrak P\), and set \(p_0=N_{K/F}(\pi)\), a uniformizer of \(F\). Put
\[
        e_j=\left\lfloor\frac{j+d}{2}\right\rfloor \qquad(j\ge1).
\]
For \(n\ge1\), let \(\mathcal H_j\) be the additive subgroup of integral \(n\times n\) Hermitian matrices with their off-diagonal entries in \(\mathfrak P^j\) and their diagonal entries in \(\mathfrak p^{e_j}\).

Fix any integral \(m\times m\) Hermitian matrix \(J\), not necessarily unimodular, and an integral \(m\times n\) matrix \(A\) with \((A^*J)\bmod\mathfrak P\) of row rank \(n\). In particular \(1\le n\le m\). Let the finite integer \(\nu\ge0\) be the least \(F\)-valuation of \(u^*Ju\) for \(u\in O_K^m\). For \(k\ge1\) define the known random output
\[
      G_k=(A+\pi^k U)^*J(A+\pi^k U),\qquad
      U\text{ additive Haar on }O_K^{m\times n}.
\]
Let \(D=d-2\nu\) and put \(K_0=\max(1,D)\).

**Theorem (depth trichotomy).**

1. For every \(k\ge K_0\), \(G_k\) is exactly additive Haar on \(A^*JA+\mathcal H_k\).
2. If \(D\ge2\) and \(k=D-1\), define the nonzero characteristic functional \(\ell:\kappa^m\to\kappa\) by
   \[
          \ell(\widetilde u)^2
            =\bigl(p_0^{-\nu}u^*Ju\bmod\mathfrak p\bigr).
      \tag{1}
   \]
   Tildes denote entrywise residue reduction. The right side is well-defined by the class of \(u\), and its square root is \(\kappa\)-linear. If \(\ell\) is **not** in the row space of \(T=(A^*J)\bmod\mathfrak P\), \(G_k\) is still exactly Haar on \(A^*JA+\mathcal H_k\). Otherwise \(G_k\) is exactly Haar on a translate of an index-two subgroup of \(\mathcal H_k\) containing \(\mathcal H_{k+1}\). In particular its total variation distance to the tangent Haar law is exactly \(1/2\).
3. For every \(1\le k<D-1\),
   \[
      \Pr\{G_k\in A^*JA+\mathcal H_k\}\le q^{-n}.
      \tag{2}
   \]
   Its total variation distance to the tangent Haar law is at least \(1-q^{-n}\).

The subgroup in the exceptional case has a basis-independent scalar description. Use the unique nonzero \(c\in\kappa^n\) with \(\ell=c^{\mathsf T}T\), let \(\widehat c\in O_K^n\) be any lift, and put
\[
             b=\left( \frac{\operatorname{Tr}_{K/F}(\pi^k)}
                                  {p_0^{k+\nu}}\bmod \mathfrak p\right)
               \in\kappa^\times .
\]
For an increment \(H\in\mathcal H_k\), the one-bit support condition is
\[
  \operatorname{Tr}_{\kappa/\mathbb F_2}
     \left[b^{-2}\left(p_0^{-(k+\nu)}
                     \widehat c^* H\widehat c\bmod\mathfrak p\right)\right]
    =0 .                                                            \tag{3}
\]
The divided norm in (3) is integral and independent of the lift at the stated precision. Equivalently, write the first output digit as \(s_{ij}=H_{ij}/\pi^k\bmod\mathfrak P\) for \(i<j\) and \(z_i=H_{ii}/p_0^{k+\nu}\bmod\mathfrak p\). Condition (3) is the \(\mathbb F_2\)-hyperplane
\[
    \operatorname{Tr}_{\kappa/\mathbb F_2}
      \left[b^{-2}\sum_i c_i^2z_i+
                      b^{-1}\sum_{i<j}c_ic_j s_{ij}\right]=0.         \tag{4}
\]

**Random-frame consequence.** At the critical depth, let \(\widetilde A\) instead be uniform conditional on \(T\) having full row rank, and condition on the supplied \(A\) when comparing the two output laws. Write \(r=\operatorname{rank}(\widetilde J)\). If \(\ell\) does not vanish on \(\ker\widetilde J\), the exceptional fraction is zero. Otherwise it is
\[
                         \frac{q^n-1}{q^r-1}.
      \tag{5}
\]
Consequently the average of the **conditional** total variation distances is half of (5) in the latter case. This is not an assertion that the unconditioned output laws have the same distance.

## 2. Why deep lifts are uniformly linear

The trace-ideal identity is
\[
          \operatorname{Tr}_{K/F}(\mathfrak P^j)=\mathfrak p^{e_j}.
      \tag{6}
\]
Indeed its containment in \(\mathfrak p^s\) is equivalent to
\(\mathfrak p^{-s}\mathfrak P^j\subseteq\mathfrak D_{K/F}^{-1}\): the left ideal is stable under multiplication by \(O_K\), so testing integrality of all its traces is exactly testing the trace dual. Since the relative ramification index is two, the containment is \(j-2s\ge-d\).

The norm valuation \(\nu\) is finite: if all vector norms vanished, the identity involving \(u+av\), varied over \(a\in O_K\), would give the zero linear trace functional on \(O_K\) for every \(h(u,v)=u^*Jv\). Nondegenerate trace for the separable extension would imply \(J=0\), inconsistent with the rank assumption. In fact \(\nu\le\lfloor d/2\rfloor\). The rank assumption forces at least one unit entry of \(J\). A unit diagonal gives \(\nu=0\). If a unit is off-diagonal, the differences
\[
     h(e_i+ae_j,e_i+ae_j)-h(e_i,e_i)-N(a)h(e_j,e_j)
       =\operatorname{Tr}(a h(e_i,e_j))
\]
sweep the trace ideal \(\mathfrak p^{\lfloor d/2\rfloor}\) as \(a\) varies in \(O_K\); each is in the ambient norm ideal. Thus \(D\ge0\). More generally the ambient scale is read from the given entries:
\[
  \nu=\min\left\{\min_i v_F(J_{ii}),
                 \min_{i<j}\left\lfloor\frac{v_K(J_{ij})+d}{2}\right\rfloor\right\}.
      \tag{6a}
\]
Use \(+\infty\) for zero entries, or for a minimum over an empty set. The upper bounds follow from the diagonal vectors and the same off-diagonal trace differences with \(J_{ij}\) in place of the unit. The lower bound follows by expanding any norm as its diagonal terms and off-diagonal traces. Thus no minimization over an unbounded family of vectors is needed to determine this scale.

For any \(B\equiv A\bmod\mathfrak P\), the map \(B^*J:O_K^m\to O_K^n\) is onto, by lifting a unit minor. The first-order increment of the Gram map at \(B\) in direction \(\pi^jV\) is
\[
       \pi^jY+\overline{\pi}^{\,j}Y^*,\qquad Y=B^*JV .
      \tag{7}
\]
As \(Y\) is arbitrary, (7) ranges **exactly** over \(\mathcal H_j\): choose freely one variable for each upper-triangular entry, and use (6) on each diagonal. Moreover the induced residue map to \(\mathcal H_j/\mathcal H_{j+1}\) is onto, and every output digit has equally many preimages among \(V\bmod\mathfrak P\).

The actual increment differs from (7) by \(p_0^j V^*JV\). Its off-diagonals lie in \(\mathfrak P^{2j}\), and its diagonals lie in \(\mathfrak p^{j+\nu}\). Thus the entire quadratic term lands in \(\mathcal H_{j+1}\) when \(j\ge1\) and \(j+\nu\ge e_{j+1}\). This last inequality is exactly \(j\ge D\) at integer \(j\).

Now on an input cylinder \(B+\mathfrak P^jO_K^{m\times n}\) with \(j\ge K_0\), its \(q^{mn}\) equal-measure depth-\((j+1)\) children hit each of the permitted next output digits with equal multiplicity. Deeper changes stay in the child's output coset. Iterate, keeping the same full-rank condition at every child. Uniformity on every finite quotient \(\mathcal H_j/\mathcal H_L\), \(L>j\), proves the assertion about the full distribution on the compact group. More explicitly the number of children for each next output digit is
\[
       q^{mn-n(n-1)/2-n(e_{j+1}-e_j)} .
      \tag{8}
\]
This is an exact conditional statement on every prescribed input cylinder, not an asymptotic smoothness argument.

## 3. The boundary digit: one Artin–Schreier relation, or none

Assume \(D\ge2\). Then \(\nu<\lfloor d/2\rfloor\). To prove (1), changing \(u\) by \(\pi v\) changes \(h(u,u)\) by a trace in \(\mathfrak p^{\lfloor(1+d)/2\rfloor}\) and \(p_0h(v,v)\in\mathfrak p^{\nu+1}\). The trace of a cross term in \(h(u+v,u+v)\) lies in \(\mathfrak p^{\lfloor d/2\rfloor}\), so the divided residual norm is additive. Scaling \(u\) by a lifted scalar scales it by the square of that scalar's residue, since conjugation is trivial on \(\kappa\). The unique square root therefore makes it linear. It is nonzero by the definition of \(\nu\).

At \(k=D-1\ge1\), we have \(e_k=k+\nu\) and \(e_{k+1}=k+\nu+1\). The off-diagonal quadratic terms still vanish in the first output digit, but the diagonals need not. The trace map
\(v\mapsto \operatorname{Tr}(\pi^k v)/p_0^{k+\nu}\bmod\mathfrak p\)
factors through \(O_K/\mathfrak P\), by (6) at \(k+1\), and is nonzero, by (6) at \(k\). Its coefficient is \(b\). The residue of \(\bar\pi/\pi\) is one: conjugation acts trivially on the residue field, and this residue equals its own multiplicative inverse, so it is one in characteristic two.

Writing \(u_i\) for the \(i\)-th residue input column, set \(Y=T\widetilde U\). At the critical first digit the **exact** map is
\[
           s_{ij}=Y_{ij}+Y_{ji},\qquad
           z_i=bY_{ii}+\ell(u_i)^2 .                                \tag{9}
\]
Every map here is additive over \(\mathbb F_2\), including the square. If \(\ell\) is outside the row span of \(T\), the map on each column to \((Tu_i,\ell(u_i))\) is onto \(\kappa^{n+1}\). In particular choose all \(\ell(u_i)=0\), then choose \(Y\) to attain arbitrary \(s_{ij}\) and \(z_i\). Uniform input gives uniform output.

If \(\ell=c^{\mathsf T}T\), \(Y\) still ranges uniformly over all \(\kappa^{n\times n}\). To determine **all** additive relations on (9), use the nondegenerate finite-field trace pairing. A candidate relation has coefficients \(d_i\) on the \(z_i\)'s and \(a_{ij}\) on the \(s_{ij}\)'s inside this trace. Put \(x_i=\sqrt{d_i}\); moving squares across the trace in (9) gives, by varying \(Y_{ii}\),
\[
                 b d_i+c_i x_i=0 .
\]
Thus \(x_i=0\) or \(c_i/b\), and is zero if \(c_i=0\). Comparing the coefficients of \(Y_{ij}\) and \(Y_{ji}\) gives
\[
               a_{ij}=c_i x_j=c_j x_i .
\]
Accordingly all nonzero coordinates of \(c\) make the same binary choice of \(x_i\): they are either all zero or all \(c_i/b\). The nonzero relation is precisely (4). It is one independent bit even over residue fields larger than \(\mathbb F_2\). It follows that the image is the entire hyperplane and that all its first-digit fibers have equal sizes. Formula (3) follows by expanding \(\widehat c^*H\widehat c\): diagonal contributions are \(c_i^2 z_i\), and off-diagonal pairs are traces with coefficient \(b c_i c_j\). This expansion, using (6), also establishes the independence of the lift and insensitivity to \(H\) modulo \(\mathcal H_{k+1}\).

After this first digit, every depth-\((k+1)\) input child is in the Haar regime already proved. Thus the first-digit statement gives the **entire** law on the tangent coset or its index-two subgroup. Where the image is a hyperplane, its density relative to tangent Haar is two on this subgroup and zero on the other half, giving total variation \(1/2\).

For \(1\le k<D-1\), \(e_k\ge k+\nu+1\). Again the linear diagonal correction lies in \(\mathfrak p^{e_k}\), while the first normalized quadratic diagonal residue is \(\ell(u_i)^2\). Attaining the tangent coset would force \(\ell(u_i)=0\) on every column. The independent uniform residue columns hit these kernels with probability exactly \(q^{-n}\), proving (2). This argument does not claim that the remaining shallow output digits are Haar under a different scaling.

Finally, \(\operatorname{row}(T)\) is an \(n\)-dimensional subspace of \((\ker\widetilde J)^\perp\) in the ordinary row-column pairing. Under a uniform \(\widetilde A\) conditioned on full row rank, its rows are a uniformly sampled ordered independent frame of this \(r\)-dimensional dual space: before conditioning every row of \(\widetilde A^{\mathsf T}\widetilde J\) has uniform image and equal-sized fibers. A fixed nonzero row in that space belongs to a uniform \(n\)-subspace with probability (5) by double counting. If \(\ell\) is not in that dual space the probability is zero.

**Visibility under any prescribed finite additive readout.** In the exceptional case let \(\lambda:\mathcal H_k\to\mathbb F_2\) denote (3), and let \(\Phi:\mathcal H_k\to Q\) be a continuous homomorphism to a finite group. If \(\lambda\) is nonzero on \(\ker\Phi\), then the actual and tangent Haar laws have identical pushed-forward laws: one can change the bit within each fiber and \(\Phi(\ker\lambda)=\Phi(\mathcal H_k)\). Otherwise the bit descends to \(\Phi(\mathcal H_k)\) and the pushed-forward laws still have distance \(1/2\). This is an exact visibility criterion for the known Gram readout, not a statement about an inferred frame.

## 4. Scope, examples, and nearby results

For \(F=\mathbb Q_2,\ K=\mathbb Q_2(i)\) choose \(\pi=1+i\), so \(d=2\), \(p_0=2\). With \(J=I_m\) one has \(\nu=0\) and \(\ell(x)=\sum_jx_j\). At \(k=1\), the one-column centers \((1,0)^{\mathsf T}\) and \((1,1)^{\mathsf T}\) for \(m=2\) have the **same** rank condition but differ in whether the first norm increment digit is unrestricted or zero. At \(k=2\) both become Haar on the tangent coset. For a rectangular frame the probability in the identity host is \((q^n-1)/(q^m-1)\), not a claim that all primitive frames are equivalently distributed close to the threshold.

The result includes cases where \(\nu>0\) still leaves a critical layer. For instance, over \(F=\kappa((t))\) let \(\pi\) solve \(\pi^2+t^3\pi+t=0\). This is Eisenstein and separable, with \(d=6\) from the derivative and \(N(\pi)=t\). For \(J=\begin{pmatrix}t&1\\1&0\end{pmatrix}\) the scaled norm valuation is \(\nu=1\) and \(\ell(x_1,x_2)=x_1\); the critical depth is \(3\), not \(5\). The formula is also compatible with degenerate residual \(J\): adjoining a scalar block \((t)\) to a standard hyperbolic plane in this extension makes \(\ell\) nonzero on the residual radical, so every permitted critical frame then has full tangent Haar.

The one-dimensional unit case of the critical bit is the classical norm-on-principal-units phenomenon, see [Serre, *Local Fields*, chapter V](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf). [Cho, Part I](https://arxiv.org/abs/1210.7894) and [Part II](https://arxiv.org/abs/1806.00726) use smooth integral models to compute local densities for ramified dyadic Hermitian lattices. The norm ideals and ordinary representation problem are treated by [Jacobowitz](https://doi.org/10.2307/2372982) and [Hu–Lourdeaux, §4.4](https://arxiv.org/html/2610.38831v1#S4.SS4). The repository's [primitive-embedding result](ramified-primitive-hermitian-rank.md) uses the characteristic vector and trace filtration for an existence theorem at different exponent two and residue field \(\mathbb F_2\). The present assertion is instead a conditional forward law on **every specified positive-depth input cylinder**, with the ambient norm-scale shift, the full boundary image for arbitrary \(\kappa\), and exact digit fiber multiplicities. It asserts no priority for the underlying trace identity, norm-unit obstruction, or general \(p\)-adic lifting method.

## Exact replay

Run `node verify-ramified-hermitian-gram-depth.js`. The dependency-free verifier checks 147280 boundary digit tuples over F₂, F₄ and F₈, 265753 full-rank residue frames for the incidence probability, and 126888 exact local lifts in 153 fixtures. The latter include both mixed characteristic quadratic types over Q₂ and equal-characteristic Eisenstein examples over F₂ and F₄, with 28 critical cases (16 have the one-bit defect). Finite checks cover one or two successive digits, shifted norm valuation and residual radical controls; the proof gives all positive depths.
