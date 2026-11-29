# Exact reuse classes for cyclotomic Gaussian width stock

The one-place widenings of [Peikert–Regev–Stephens-Davidowitz](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) (PRSD), Definition 6.4, can sometimes be supplied from one representative sampler by exact additive changes of variables, even when the given ideal is not Galois invariant. We give a deterministic polynomial-bit test for **all** such reuse classes, not just for relabelings proposed in the input. The proof also identifies the precise smaller field that governs the equivalence of two arbitrary rational archimedean weight profiles. Both ideals and profiles are fully supplied.

## 1. Model and theorem

Let \(K=\mathbb Q(\zeta_M)\) be a CM cyclotomic field of degree \(n=2m\), \(F=K^+\), \(G=\operatorname{Gal}(F/\mathbb Q)\), and \(R=\mathcal O_K\). A bar denotes complex conjugation. Fix the reference embedding \(K\subset\mathbb C\), so the real embeddings of \(F\) are indexed by \(G\). Write
\[
 b_g(x,y)=g(x\bar y+\bar x y),\qquad
 B_0=\sum_{g\in G}b_g,\qquad
 B_w=\sum_{g\in G}w(g)b_g .
\]
Thus the complex absolute-value square at a place contributes twice; \(w(g)>0\) is a **precision** weight, not a width. Let \(I,J\subset K\) be supplied nonzero fractional \(R\)-ideals, and let \(w,v:G\to\mathbb Q_{>0}\) be explicit arrays. Put \(a_w=m^{-1}\sum_gw(g)\), \(a_v=m^{-1}\sum_gv(g)\), \(\widetilde w=w/a_w\), \(\widetilde v=v/a_v\), and \(\lambda=a_w/a_v\). An exact additive transport of the given centered laws is a \(\mathbb Z\)-linear bijection \(T:I\to J\) carrying the distribution proportional to \(e^{-\pi B_w(x,x)}\) to the distribution proportional to \(e^{-\pi B_v(y,y)}\).

**Theorem.** If such a transport exists, there is a translation \(\delta\in G\) with
\[
                 \widetilde w(g)=\widetilde v(g\delta)
                 \qquad(g\in G).                                  \tag{1}
\]
Let \(H=\{h\in G:\widetilde v(gh)=\widetilde v(g)\ \forall g\}\) and \(E=F^H\). Choose any one solution \(\delta\) of (1) and any lift \(\gamma\in\operatorname{Gal}(K/\mathbb Q)\) of \(\delta^{-1}\). All the transports are exactly
\[
 \begin{split}
   T&=U\gamma, \qquad U\in\operatorname{GL}_{E}(K), \qquad
                  U(\gamma(I))=J,\\
   \operatorname{Tr}_{K/E}(Ux\,\overline{Uy})
      &=\lambda \operatorname{Tr}_{K/E}(x\bar y)
                      \qquad(x,y\in K).                            \tag{2}
 \end{split}
\]
In particular, if \(H=1\), the full test from arbitrary additive bijections is **deterministic polynomial bit time**. It suffices to test the two lifts \(\gamma'\) of the unique \(\delta^{-1}\): for each, ask whether
\[
                  J=u\gamma'(I),\qquad u\bar u=\lambda              \tag{3}
\]
for \(u\in K^\times\). The algorithm also gives an exact transporter when one exists. When \(H\ne1\), (2) is a structural reduction to rank \(2|H|\) over \(E\); it does not claim a polynomial algorithm for that remaining lattice-isometry question.

**PRSD specialization.** For \(m\ge2\), take \(I=J\), one rational precision value \(0<t<1\) at a single marked place and precision 1 elsewhere. Let \(S_I\) be the image in \(G\) of
\[
    \{\gamma'\in\operatorname{Gal}(K/\mathbb Q):
          \exists u\in K^\times,\ u\bar u=1,\ I=u\gamma'(I)\}.
                                                                  \tag{4}
\]
For every such \(t\) the exact reuse classes of marked places are the cosets of \(S_I\), independent of \(t\). The subgroup, all the classes, and explicit transports are deterministic polynomial-bit computations from the ideal basis alone. The same result holds with any common positive spherical width factored out of the two profile forms. Two distinct \(t\)'s at that same baseline cannot be transported into one another. Every subgroup of \(G\) is realized as \(S_I\) for some fractional ideal of this field, and full reuse can occur even for ideals that are not Galois invariant.

## 2. Why one exact comparison forces all conjugate comparisons

A lattice bijection extends uniquely to an invertible \(\mathbb Q\)-linear map \(T:K\to K\). The ratios of masses at \(x\) and 0 cancel normalization, so the law equality implies \(B_w(x,x)=B_v(Tx,Tx)\) for every \(x\in I\). Scaling by a common integer denominator and polarizing show that
\[
                         B_w=T^*B_v                              \tag{5}
\]
as forms, with \(T^*B_v(x,y)=B_v(Tx,Ty)\). Conversely (5) and a lattice bijection give exact equality, including the constants.

In any fixed rational basis the entries of \(B_w,B_v\) are in \(F\). Entrywise application of \(h\in G\) carries \(b_g\) to \(b_{hg}\) and fixes the matrix of \(T\) and the rational weights. Averaging the conjugates of (5) yields \(a_w B_0=a_vT^*B_0\). For all \(h\in G\), let \(D_w^h\) be the real self-adjoint operator which acts on place \(g\) by the scalar \(\widetilde w(h^{-1}g)\). The real canonical space here is a direct sum of two-real-dimensional place planes. Define \(D_v^h\) the same way. The full conjugate equalities, after the averaged identity is used to cancel the common scale, read
\[
                    D_v^h T=T D_w^h,\qquad h\in G.                 \tag{6}
\]
This extraction of the spherical similarity uses just a single marked form equality, not an additional assumption that the two maps agree on spherical samples.

If the real block of \(T\) from input place \(i\) to output place \(j\) is nonzero, (6) gives \(\widetilde w(h^{-1}i)=\widetilde v(h^{-1}j)\) for every \(h\). With \(g=h^{-1}i\) this is (1) for \(\delta=i^{-1}j\). Invertibility ensures there is a nonzero block. All possible translations are \(\delta H\), and every such block satisfies \(j\in i\delta H\). The action of \(\gamma\) defined above sends input plane \(i\) to output plane \(i\delta\), since output embedding \(j\) acts on \(\gamma(x)\) through \(j\gamma|_F\). Consequently \(U=T\gamma^{-1}\) acts inside each place block indexed by a coset of \(H\). These are precisely the fibers of the embeddings restricted to \(E\), so \(U\) commutes with multiplication by every \(e\in E\). This criterion is valid over the rational space \(K\), because \(U\) is rational and the canonical extension is faithful.

We also have \(B_0(Ux,Uy)=\lambda B_0(x,y)\), since \(\gamma\) is a spherical isometry. Applying that equality to \((ex,y)\) for every \(e\in E\), and using the nondegeneracy of the \(E/\mathbb Q\) trace pairing, gives (2). Conversely an \(E\)-linear \(U\) obeying (2) has the spherical similarity and does not mix distinct \(E\)-places. Thus it respects each of the scalars of \(D_v^h\), which are constant on those fibers. With (1), \(T=U\gamma\) obeys (6) and then (5). The algebra works even when profiles are constant or repeated; in particular merely equal multisets of the rational weights do not suffice in general.

When \(H=1\), \(U\) is \(F\)-linear. The diagonal of (2) is \(Ux\,\overline{Ux}=\lambda x\bar x\), since the relative trace on \(F\) is multiplication by 2. Set \(u=U(1)\). The map \(u^{-1}U\) is a norm isometry fixing 1; it preserves the trace-zero \(F\)-line by polarization against 1. Its action on that line is multiplication by an element of \(F\) whose square is 1. It is therefore the identity or conjugation. Absorb this last choice into the two lifts in (3). This proves necessity without assuming ring-linearity outright.

## 3. Bit computation and sharp examples

For a lift \(\gamma'\), compute \(D=J\gamma'(I)^{-1}\) by exact fractional ideal arithmetic. First test \(D\overline D=\lambda R\); failure rules out (3). With equality, [Lenstra–Silverberg, Testing Isomorphism of Lattices over CM-orders, Theorem 1.3](https://www.math.uci.edu/~asilverb/bibliography/CMorders.pdf) applies to the CM order \(R\) and the strictly totally positive element \(\lambda\), returning a generator of the specified norm if there is one. It is their norm-constrained principal-ideal algorithm that is used here; no ordinary principal-ideal solver and no ideal factorization is assumed. Verify the claimed generator norm and ideal equality exactly. If all transports in this case are desired, for each successful lift multiply the returned \(u\) by the roots of unity in \(K\): the ratio of any two generators of the same ideal is a unit, and relative norm 1 means all conjugates have absolute value 1, hence it is a root of unity.

All profile comparisons are rational. In a cyclotomic power basis the automorphisms are explicit substitutions \(\zeta_M\mapsto\zeta_M^a\) for \(a\in(\mathbb Z/M)^\times\). Enumeration up to \(M\) is polynomial in the given rank: \(\varphi(M)^2/M\ge1/2\), as is seen by multiplying the factors \(p^{e-2}(p-1)^2\), only one of which can be below 1. Products, inverses, conjugations and equality of full fractional ideals use HNF and rational linear equations. For instance an inverse lattice is defined by the simultaneous linear conditions \(x b_i\in R\) on the supplied nonzero basis elements \(b_i\); rewrite each as \(x\in b_i^{-1}R\) and intersect those lattices. This and the CM-order multiplication table have polynomial bit sizes. The single-shape test needs at most two Lenstra–Silverberg calls after the translated arrays have been compared; computing the single-mark reuse group over all automorphisms needs at most \(n\) such calls.

In the single-mark case (1) forces the exceptional places to correspond. Their ratio to the largest normalized weight determines \(t\), so shapes with different \(t\)'s are inequivalent at the common baseline. For fixed \(t\), \(\lambda=1\), and the composition and inverse of norm-one semilinear maps are again such maps. Thus the image \(S_I\) in (4) is a subgroup, and the classification gives exactly its cosets, not just a sufficient covering set.

For every subgroup \(A\le G\), choose a rational prime splitting completely in \(K\) and one prime \(P\) above it. Such primes exist, for example by primes \(1\bmod M\). Let \(\widetilde A\) be the full preimage of \(A\) in \(\operatorname{Gal}(K/\mathbb Q)\) and
\[
               I=\prod_{\gamma'\in\widetilde A}\gamma'(P).
\]
The action on these split prime ideals is regular, so the stabilizer of \(I\) is exactly \(\widetilde A\); and \(\bar I=I\) since conjugation belongs to \(\widetilde A\). A candidate of norm 1 forces \(I\bar I=\gamma'(I\bar I)\). Here \(I\bar I=I^2\), so unique ideal factorization shows that no candidate can add an automorphism outside \(\widetilde A\). Those inside work with \(u=1\). Thus \(S_I=A\). In particular the full-sampling worst case in this comparison class includes ideals for which every marked place has a different reuse class.

In contrast, for any \(a\in K^\times\) and \(b=a/\bar a\), let \(I=bR\). Every \(\gamma'\) in (4) works with \(u=b/\gamma'(b)\), regardless of stability of \(I\). For example in \(\mathbb Q(\zeta_8)\) take \(a=2+\zeta_8\), whose norm is 17. The prime \(aR\) is distinct from its conjugate and from the two primes obtained by \(\zeta_8\mapsto-\zeta_8\); reducing \(\zeta_8\) to \(-2\bmod17\) verifies these distinctions. The prime exponents of \(bR\) are not invariant under that automorphism. Therefore the exact algorithm is stronger than merely checking that the ideal itself is Galois stable.

Two limitations help locate the theorem. First, in \(\mathbb Q(\zeta_{32})=\bigoplus_{j=0}^3\zeta_{32}^j\mathbb Q(\zeta_8)\), a profile constant on fibers over \(\mathbb Q(\sqrt2)\), with values 1 and 2 on its two real places, is periodic. The relative blocks in that display are orthogonal for this profile (use the sum over the four relative conjugates of \(\zeta_{32}\)). Negating just the \(j=2\) block preserves the ring and the form. It fixes \(1,\zeta_{32}\) but not \(\zeta_{32}^2\), so is not \(u\gamma'\). Thus the intermediate-field clause is needed. Second, arbitrary real weights cannot replace rational ones in the statement: over \(\mathbb Q(\zeta_8)\) take \(I=R\), \(J=(2+\zeta_8)R\), \(v=1\), and \(w(g)=g((2+\zeta_8)\overline{(2+\zeta_8)})\). Multiplication by \(2+\zeta_8\) gives exact transport, although the nonconstant profile \(w\) is not a normalized translate of \(v\). The rational Galois averaging step distinguishes these cases.

## 4. Relation to existing results and to the actual sample input

Classical weighted ideal-lattice theory already supplies semilinear **sufficient** isometries, including Galois transport of the weights and multiplication with compensating relative norm; see [Bayer-Fluckiger–Suarez, Modular Lattices over Cyclotomic Fields, §§1, 4–5](https://doi.org/10.1016/j.jnt.2004.10.005). The exact norm-constrained ideal test is the Lenstra–Silverberg theorem cited above. We do not claim these known ingredients. The addition here is the necessity argument from **one form with rational archimedean profile** and an arbitrary additive bijection, the resulting intermediate-field classification, and the exact reuse classes for the PRSD family. This is different from [orthogonal block recognition](ring-lwe-cyclotomic-ideal-orthogonal-decomposition.md): that result detects product factors of a lattice, and a one-place change in general destroys such a common product chart. An isometry of two entire indecomposable laws need not be a product chart.

In PRSD Definition 6.4 the common width is \(r\) and at the marked place the width is \(r(1+\zeta)^j\). Choose their permitted grid parameter \(\zeta\) rational and positive (an inverse polynomial suffices). After factoring out \(r^{-2}\), the precision profile has \(t=(1+\zeta)^{-2j}\) for \(j>0\). The class theorem applies at the **original** width and on the entire given ideal, with no extra norm penalty or assumption of Galois invariance. The \(j=0\) law is one common spherical law. For \(m=1\) there is already only one place. Consequently for \(m\ge2\), the number of different sampler specifications for Definition 6.4 is \(1+T[G:S_I]\), rather than \(1+Tm\), within exact additive transport. Read \(T\) here as the integer grid limit in Definition 6.4.

For every requested draw one uses a fresh independent representative draw and transports it by its exact ideal bijection. This reuses a sampler specification, **not** a realized sample. Total variation is unchanged by the bijection, and the error for a batch of separately generated draws is at most the sum of their individual errors. Matrices in the explicit ideal bases are exact integral maps of polynomial bit size, so no numerical integration or approximation is needed for the transport itself. The argument supplies no way to produce a representative draw if that law is unavailable. The lower statement about distinct classes applies only to exact additive lattice transports, not to randomized or nonlinear algorithms. Nothing changes the origin of the representative Gaussian samples, PRSD's decision oracle, its outer quantum step, or the absence here of a general classical search or decision algorithm.

The companion code checks finite profile-signature identities, exact form pullbacks, and small split-prime label patterns. It is not an implementation of the Lenstra–Silverberg algorithm or a sampler.
