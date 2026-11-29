# Full-precision Haar comparison for unramified Hermitian Gram matrices

Let \(F\) be a nonarchimedean local field with residue field \(\mathbb F_q\), and let \(K/F\) be its unramified quadratic extension. Use \(\mathcal O_F,\mathcal O_K\) for the integer rings, a common uniformizer \(\pi\), and the nontrivial involution as conjugation. For \(n,m\ge1\), \(A\) is a supplied forward random matrix of shape \(m\times n\) with independent normalized additive Haar entries in \(\mathcal O_K\). We compare \(G=A^*A\) to additive Haar \(H_n\) on the integral Hermitian matrices. This is a statement about the law of a fully specified forward generator. No inverse problem or concrete scheme is considered.

Write \(s=m-n\). A positive Smith age is a positive valuation of an invariant factor, with \(\infty\) for a zero factor. Delete the zero ages, retaining the others sorted. At cap \(e\ge1\) truncate each age to \(e\); cap \(\infty\) gives the original sequence. For any cap, the total variation distance of the matrices equals that of these Smith lists.

**Theorem.**

1. For each fixed integer \(s\), the whole uncapped list of \(G\) converges in total variation at rate \(O_{q,s}(q^{-n})\) to the low-dimensional mixture in §2. Consequently all precision-capped total variation comparisons to \(H_n\) are given by the corresponding caps of two specified limit laws, with error \(O_{q,s}(q^{-n})\) **uniformly in the cap**, including full precision.
2. If \(s\ge1\), for every \(e\in\mathbb N\cup\{\infty\}\),
   \[
   \left|d_{\mathrm{TV}}(G_e,(H_n)_e)
    -\frac{q^{-s}}{2(q+1)}
       \mathbb E\left|(-1)^{n-C_n}q^{C_n}-q^{-n}\right|\right|
    \le q^{-2s},                                             \tag{1}
   \]
   where \(C_n\) is the nullity of a uniform \(n\times n\) Hermitian matrix over \(\mathbb F_{q^2}/\mathbb F_q\). In particular when \(s,n\to\infty\), uniformly in the cap,
   \[
     q^s d_{\mathrm{TV}}(G_e,(H_n)_e)
     \longrightarrow
       \frac1{q+1}
       \frac{\prod_{j\ge1}(1+q^{-2j})}
            {\prod_{j\ge1}(1+q^{-(2j-1)})}.                    \tag{2}
   \]
3. At fixed \(s=0\), the limiting total variation at cap \(3\) is **strictly greater** than the limiting total variation at cap \(1\). Thus in the fixed-width comparison the residue alone can lose information, although it captures the leading term at diverging positive width.

## 1. Unramified linear algebra and the exact finite reduction

Hermitian matrices over the residue field have the same congruence class if and only if their ranks coincide. Indeed a nonzero Hermitian form has a vector of nonzero norm: if it has no nonzero diagonal, an off-diagonal entry gives a nonzero trace functional of a scalar times that entry. Then pivot, eliminate, and use surjectivity of the residue field norm. The same argument over \(\mathcal O_K\), after scaling off a common power of \(\pi\), gives unit pivots and a diagonal form with entries powers of \(\pi\) and zeros. Surjectivity of the norm on integral units follows from the residue norm and lifting: the correction \(1+\pi^jz\) changes a norm at level \(j\ge1\) by the residue trace of \(z\), which is onto. All these statements also hold in residue characteristic two by trace nondegeneracy. The resulting diagonal powers are Smith ages, unique by the ordinary Smith invariant. At finite cap any Hermitian matrix lifts to an integral Hermitian matrix by lifting its diagonal over \(\mathcal O_F\) and choosing each upper off-diagonal lift freely. Hence the capped list classifies congruence at that cap as well.

Both input laws on Hermitian matrices are invariant under \(G\mapsto V^*GV\), \(V\in\mathrm{GL}_n(\mathcal O_K)\). For \(G\) use right invariance of the law of \(A\); for \(H_n\) use invertible additive transport of Haar. Averaging any bounded test over that compact group yields a function of the age list by the congruence classification. Thus total variation equals the distance on age lists at every cap. This also treats the full precision case directly, since the group acts transitively on each list's orbit.

Here is the small-state reduction. Reduce \(\bar A\) modulo \(\pi\), let \(W=\operatorname{im}\bar A\), and set
\[
 a=n-\dim W,\quad b=\dim(W\cap W^\perp),\quad
 c=s+a=m-\dim W,\quad d=a+b,\quad h=c+b.
\]
We claim that, conditional on \(\bar A\), the age list of \(G\) is exactly the positive-age list of the \(d\times d\) Gram
\[
                 [Z,\pi U]^*[Z,\pi U]                        \tag{3}
\]
in the standard unimodular host \(\mathcal O_K^h\). Here \(Z\) consists of independent uniform lifts of any fixed ordered independent totally isotropic residue \(b\)-frame, and \(U\) is independent unrestricted Haar of shape \(h\times a\). Equivalently the frame has Gram zero modulo \(\pi\), not necessarily exactly zero over the local field. If \(d=0\), (3) is the empty matrix. Since \(b\le c\), the host has room for the frame.

To prove (3), choose a residue basis of the domain which sends the first \(n-a-b\) columns onto a nondegenerate complement to the radical of \(W\), the next \(b\) onto its radical, and the last \(a\) to zero. Lift the change of basis. Conditional on \(\bar A\), the columns after the change are independent Haar lifts of the displayed residues, because invertible integral right multiplication preserves the Haar lift in the given residue coset. Take the first \(n-a-b\) columns. Their Gram has unit determinant, so their span is an orthogonal integral summand and the complement is unimodular of rank \(h\). Schur congruence for that invertible block removes exactly \(n-a-b\) unit factors and takes the Gram of the projections of the remaining columns. Conditional on the first columns these projections preserve the Haar lifts of the projected residues, as the projections are surjective onto a free complement. The last \(a\) columns are unrestricted Haar there multiplied by \(\pi\); the next \(b\) lift an independent totally isotropic frame.

The unimodular complement can be identified with a standard host independently of its originating summand by the unit-pivot argument. All ordered independent isotropic frames of size \(b\) are equivalent under the finite unitary group: choose a dual frame with cross matrix \(I\), and adjust this dual frame by a linear combination of the original isotropic columns to kill its Gram. The needed equation \(C+C^*=D\) has solutions by choosing one off-diagonal entry of each pair and using the trace on the diagonal. This gives \(b\) hyperbolic pairs, and the nondegenerate residual complement is classified by rank. The finite isometry lifts to the integral unitary group: take an invertible lift \(V\), and at each level \(j\ge1\) correct \(V^*V-I\) by right multiplication by \(I+\pi^jC\), using the same linear equation modulo \(\pi\). The product of corrections converges. Thus (3) is independent of the original frame. It has exactly \(d\) positive ages because all its residual entries are zero modulo \(\pi\).

For comparison, let \(C_n\) be the nullity of \(\overline{H_n}\). Conditional on its residue matrix, congruence and an invertible-block Schur subtraction leave \(\pi H_{C_n}\), independently Haar before scaling. Indeed the trailing block is independent uniform in its residue coset given the other blocks, and subtracting the known Schur shift preserves this uniform law. This treats both distributions at uncapped precision.

## 2. Fixed signed width and the small-state mixture

Put
\[
 W_j=\prod_{i=1}^{j}(1-q^{-2i}),\qquad
 U_j=\prod_{i=1}^{j}(1-(-q)^{-i}),\qquad W_0=U_0=1.
\]
Let \(P_{l}(b)\), \(0\le b\le l\), denote the nullity law of a uniform Hermitian \(l\times l\) residue matrix. For \(l=0\) it is concentrated at zero. The exact formulas and limits needed here are
\[
\begin{split}
  \Pr(a=j)&=
       \frac{q^{-2j(s+j)}W_nW_{n+s}}{W_j W_{s+j}W_{n-j}},
 &R_s(j)&=\frac{q^{-2j(s+j)}W_\infty}{W_jW_{s+j}}
        &&(j\ge\max(0,-s)),\\
  P_l(b)&=\frac{q^{-b^2}W_l}{W_b U_{l-b}},
 &P_\infty(b)&=\frac{q^{-b^2}W_\infty}{W_b U_\infty}
        &&(b\ge0).                                         \tag{4}
\end{split}
\]
The first formula is the count of rank-\(n-j\) rectangular matrices over the residue extension field (e.g. factor by two full-rank matrices and divide by \(\mathrm{GL}_{n-j}\)). For the second, choose the radical subspace by the Gaussian binomial coefficient over \(\mathbb F_{q^2}\) and a nondegenerate form on the quotient. For rank \(r\) the latter count is \(|\mathrm{GL}_r(q^2)|/|\mathrm{U}_r(q)|\). The group order \(|\mathrm U_r(q)|=q^{r^2}U_r\) follows by choosing a unit-norm first vector and recursively choosing an orthonormal frame in its nondegenerate complement: the number of unit-norm vectors in dimension \(r\) is \(q^{r-1}(q^r-(-1)^r)\), by the one-variable finite norm sum used below or the norm character orthogonality relation. This proves (4) in every characteristic. For background and equivalent finite-field formulas, see [Fulman–Goldstein, §3 and §7](https://arxiv.org/pdf/1211.0504); our derivation does not require their choice of odd-characteristic residue coordinates.

The limiting Gram mixture is the following probability law:
- draw \(a\) from \(R_s\);
- given \(a\), draw \(b\) from \(P_{s+a}\);
- produce the positive age list of (3) with \(h=s+a+b,\ d=a+b\).

The limiting reference law draws \(C\) from \(P_\infty\) and outputs the age list of \(\pi H_C\). For a given cap, cap the two limit lists and take their TV. This is the formula in part 1 of the theorem. The mixtures only involve finite-dimensional states and exponentially decaying (in fact \(q^{-\Theta(a^2)}\)) outer tails.

Here are the convergence bounds. From (4), the law of \(a\) differs from \(R_s\) in TV by \(O_{q,s}(q^{-2n})\): for \(j\le n\) the ratio differs from one by \(O_{q,s}(q^{-2(n-j)})\), and the \(R_s\)-weighted expectation of \(q^{2j}\) is finite. The missing \(j>n\) tail is smaller. The same estimate with \(q^{-n}\) holds for \(P_n\) versus \(P_\infty\), using the \(U\) tail \(O_q(q^{-(n-b)})\). The product limits are positive; the resulting limit masses sum to one by domination.

Conditional on \(a\), \(W\) is uniform of its dimension in \(\mathbb F_{q^2}^m\). Then \(W^\perp\) is uniform of dimension \(c=s+a\), and its radical has dimension \(b\). To generate such a subspace, take an independent uniform \(m\times c\) matrix over the residue extension field conditioned to have full column rank. Before conditioning, its Gram is \(O_q(q^{-(m-c)})\) in TV from a uniform \(c\times c\) Hermitian matrix by the Fourier estimate in §3, when \(m-c\ge1\). The conditioning changes the law by \(O_q(q^{-2(m-c)})\) using the standard full-rank product probability. When \(m=c\), the trivial distance bound suffices. Consequently the conditional law of \(b\) differs from \(P_c\) by \(O_q(q^{-n+a})\) uniformly over all \(a\le n\); for \(c=0\) it is exactly equal. The same tail and a bounded \(q^a\) moment give \(O_{q,s}(q^{-n})\) averaged over \(a\). Applying (3), a common downstream probability kernel given \(a,b\), cannot increase the distance. This proves the uncapped convergence and, by contraction under deterministic capping, all the uniform comparisons in part 1.

## 3. A uniform Fourier estimate and its leading term

Choose an additive character \(\psi:F\to\mathbb C^\times\) of conductor \(\mathcal O_F\) (trivial on \(\mathcal O_F\), nontrivial on \(\pi^{-1}\mathcal O_F\)). At cap \(e\) the characters of the Hermitian matrix group are indexed by
\[
     C\in \pi^{-e}\operatorname{Herm}_n(\mathcal O_K)/
                         \operatorname{Herm}_n(\mathcal O_K),
 \qquad \chi_C(B)=\psi(\operatorname{tr}(CB)).
\]
This pairing is perfect: off the diagonal it is the unramified trace pairing over \(\mathcal O_F\), and on the diagonal the ordinary scalar pairing. The union over finite caps gives the full compact-group dual. The ordinary trace of the product of two Hermitian matrices is in \(F\), since conjugation exchanges the order in the trace.

By fractional congruence diagonalization, a frequency class is represented up to integral congruence by powers \(\pi^{-a_1},\ldots,\pi^{-a_j}\), \(a_i\ge1\), and zeros. The exponent partition is unique: it is the type of the finite image of the map \(C:\mathcal O_K^n\to (K/\mathcal O_K)^n\); adding an integral matrix does not change the map. Put \(v=\sum_i a_i\). For a single Haar vector, diagonalization gives the product of elementary sums
\[
  \int_{\mathcal O_K}\psi(\pi^{-k}x\bar x)\,dx
               =(-1)^k q^{-k}\qquad(k\ge1).                   \tag{5}
\]
For \(k=1\) use the \(q+1\) preimages of each nonzero residue norm and the zero norm's sole preimage. For \(k\ge2\), summing the last residue digits kills every unit contribution: the trace of \(\bar x\) times that digit is onto for \(x\) a unit, while the quadratic digit term has nonnegative valuation after multiplication by \(\pi^{-k}\). The nonunit part has mass \(q^{-2}\) and reduces to \(k-2\). This proves (5) starting with the zero-level integral 1. Thus \(m\) independent rows have Fourier coefficient \((-1)^{mv}q^{-mv}\).

For clarity, the number of classes with exponent sum \(v\) is at most \(p(v)q^{2nv}\), where \(p(v)\) is the number of integer partitions of \(v\). For a fixed partition, diagonalization expresses the frequency as a sum of matrices \(\pi^{-a_i}u_i u_i^*\) by an integral congruence. For each \(i\), only \(u_i\bmod\pi^{a_i}\) matters, with at most \(q^{2na_i}\) choices. This overcount is sufficient and is independent of the cap. Hence for \(s=m-n\ge1\), the nontrivial Fourier coefficients are square summable even at full precision. One may work at each finite cap and pass to the limit, or obtain the full density by the \(L^2\) Fourier series; it represents the same law since it matches all finite-level cylinder integrals.

The \(L^2\) norm of the contribution of \(v\ge2\) is at most \(2q^{-2s}\), since \(p(v)\le2^{v-1}\) and
\[
       \sum_{v\ge2}p(v)q^{-2sv}\le
            \frac{2q^{-4s}}{1-2q^{-2s}}\le4q^{-4s}.
\]
It changes the half-\(L^1\) distance by at most \(q^{-2s}\). The \(v=1\) contribution is supported at residue precision exactly. Let the target residue matrix \(B\) have nullity \(c\). Every rank-one Hermitian residue frequency is \(uu^*\) with exactly \(q+1\) vector representatives \(u\ne0\) (a norm-one scalar multiple). Therefore
\[
 \sum_{\operatorname{rank}\bar C=1}\chi_{\pi^{-1}\bar C}(B)
  =\frac{1}{q+1}\sum_{u\ne0}\psi\!\left(\pi^{-1}u^*Bu\right)
  =\frac{(-1)^{n-c}q^{n+c}-1}{q+1}.
\]
The last scalar computation uses (5) for the nonzero pivots and \(q^{2c}\) for the radical. Replacing characters by conjugates leaves this real sum unchanged. Multiplying by \((-1)^m q^{-m}\), taking the absolute value and its half expectation under the Haar target prove (1). This also gives \(O_q(q^{-s})\) uniformly in \(n,e\) from (4) and \(\sup_n\mathbb E q^{C_n}<\infty\), as used in §2.

Finally (4) gives \(\mathbb E q^{C_n}\to\mathbb E q^C\), by the \(q^{-b^2}\) majorant. The Euler product
\[
  \sum_{b\ge0} \frac{q^{-b(b-1)}}{W_b}
        = 2\prod_{j\ge1}(1+q^{-2j})
\]
follows, e.g. by expanding \(\prod_{j\ge0}(1+zq^{-2j})\) and solving its coefficient recurrence from the identity \(F(z)=(1+z)F(q^{-2}z)\), then setting \(z=1\). Combining this with \(W_\infty/U_\infty=\prod_{j\ge1}(1+q^{-(2j-1)})^{-1}\) establishes (2).

## 4. Strict precision effect for square matrices

Take \(s=0\). In the limit Gram mixture, a residue nullity of one is possible only at \(a=1,b=0\): \(a=0\) makes \(c=0,b=0\). The sole residual age then belongs to the scalar Gram \(\pi^2\bar U U\) with one unrestricted entry \(U\). It is never one. Under the limit uniform target, the residue-nullity-one stratum has probability \(P_\infty(1)>0\) and an age one with positive probability \(1-q^{-1}\) conditional on that stratum.

At age exactly two in that same stratum, the limiting masses satisfy
\[
 \frac{\Pr_G(d=1,\ {\rm age}=2)}
      {\Pr_H(d=1,\ {\rm age}=2)}
 = \frac{R_0(1)(1-q^{-1})(1-q^{-2})}
         {P_\infty(1)q^{-1}(1-q^{-1})}
 = U_\infty>1.
\]
The two factors in the numerator are \(P_1(0)\) and the probability that \(U\) is a unit; the denominator is the scalar Haar age-two probability after multiplication by \(\pi\). To see the last strict inequality, pair factors in \(U_\infty\):
\[
 (1+q^{-(2j-1)})(1-q^{-2j})
 =1+(q-1)q^{-2j}-q^{1-4j}>1
\]
for each \(j\ge1\). Ages one and two are distinguishable at cap three. Thus this residue stratum contains signed mass of both signs, so coarsening to a single residue-nullity-one value strictly decreases TV. No strictness claim at cap two is needed.

## Context and replay

Representation densities of unramified Hermitian forms have a classical theory; in particular [Hironaka, *Spherical functions and local densities on hermitian forms*](https://www.jstage.jst.go.jp/article/jmath1948/51/3/51_3_553/_pdf/-char/ja) computes local and primitive densities (Theorems 6–7); the defining normalized congruence count is exactly a finite-cap likelihood ratio in the full-rank \(m\ge n\) setting, for a fixed integral nondegenerate target in characteristic zero. Our claims here concern the signed-width limit of an explicitly normalized probability law on full Smith lists and its all-cap TV comparison, not new finite-level representation-density formulas in general. The uniform reference rank facts are classical, and [Lee, *Universality of the cokernels of random p-adic Hermitian matrices*](https://arxiv.org/abs/2205.09368) studies such reference ensembles. Neither additive Haar nor the residue-level rank of the input rectangular matrix alone specifies the Gram law at fixed width: both conditional residue dimensions in (3) and the remaining full-precision conditional law enter. We do not address ramified extensions, non-Haar inputs, or any hardness claim.

Run `python3 verify_unramified_hermitian_gram_tv.py`. The standalone checker exhausts several small synthetic finite-ring instances, verifies the conditional reduction by exact histogram comparisons, and tests the scalar norm sums and TV estimate. It is not a substitute for the asymptotic proof.
