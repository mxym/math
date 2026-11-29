# Determinant-only smoothing certificates for all archimedean cyclotomic ideal shapes

The product-of-widths smoothing check in [Peikert–Regev–Stephens-Davidowitz (PRSD), Lemma 6.9](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) is sufficient over any number field. For a cyclotomic ideal one can replace it by a computable determinant threshold that is much smaller in growing dyadic degree at inverse-polynomial or customary negligible error: the required **normalized** width at error \(\epsilon\) is of order \(\sqrt{\log(n/\epsilon)}\), uniformly over all ideal classes and all positive canonical place widths. There is no bounded eccentricity condition. This is an analytic condition used in the existing reduction, not a generator for its Gaussian stock or a decision, search, or quantum-circuit replacement.

## 1. The certificate

Use the canonical Euclidean embedding, counting both members of each complex conjugate pair. Let \(K=\mathbb Q(\zeta_M)\), \(n=[K:\mathbb Q]\), \(R=\mathbb Z[\zeta_M]\), and \(\Delta=|\operatorname{disc} K|\). Let \(I\) be any nonzero fractional \(R\)-ideal and \((r_i)_{1\le i\le n}\) be positive widths, with equal widths at conjugate coordinates. Write \(D=\operatorname{diag}(r_i)\) on the real canonical space and define
\[
  \Lambda=D\,\sigma(I^\vee),\qquad
  a=(\det\Lambda)^{1/n}
    =\frac{(\prod_i r_i)^{1/n}}{(N(I)\sqrt\Delta)^{1/n}}.                   \tag{1}
\]
When \(I^\vee\) denotes the trace dual rather than the Euclidean dual, complex conjugation interchanges them; it commutes with the paired positive widths and does not change any determinant or Gaussian mass below. The Gaussian parameter is the width convention \(\rho_s(x)=\exp(-\pi\|x\|^2/s^2)\). At all positive widths,
\[
   \rho_1(\Lambda)-1
      \ \le\ \bigl(1-e^{-a^2/(2e)}\bigr)^{-n}-1.                         \tag{2}
\]
In particular \(a^2\ge 2e\log(4n/\epsilon)\) certifies \(\rho_1(\Lambda)-1\le\epsilon\) for \(0<\epsilon\le1\). An exactly rational test for that sufficient bound is as follows. With \(u_i=r_i^2\) supplied as positive rationals, set \(L_0=\lceil\log_2(4n/\epsilon)\rceil\), using a rational \(\epsilon\), and check
\[
       \prod_i u_i\ \ge\ (4L_0)^n\,N(I)^2\Delta .                         \tag{3}
\]
Here \(4>2e\log 2\), and taking an \(n\)-th root is unnecessary. Arithmetic in (3) takes polynomial bit time in the explicit ideal, widths and accuracy data. The ideal norm is a rational basis determinant, and \(\Delta\) is a field discriminant, not a norm optimization. Neither \(\eta_\epsilon(I)\) nor a shortest vector nor any sublattice basis must be supplied for this **sufficient** test. It does not decide whether an input below the certified width already smooths.

For a smaller \(\epsilon\le1/2\) there is also the sufficient bound
\[
      a^2\ \ge\ 2e\log(8n)+\frac{\Delta^{1/n}}{\pi n}\log\frac{1}{2\epsilon}.
                                                                            \tag{4}
\]
One may use either bound. The family-wide determinant order cannot be improved: on the ordinary dyadic codifferent with equal widths, \(\Lambda=a\mathbb Z^n\) up to rotation, and \(\rho_1(\Lambda)-1\ge2n e^{-\pi a^2}\). Thus a universal sufficient determinant threshold must allow \(a^2\) at least \(\pi^{-1}\log(2n/\epsilon)\) in these dimensions. There is no assertion that the constant \(2e\) is optimal, or that a single determinant exactly determines the smoothing parameter.

## 2. The exact underlying density parameter

For a full Euclidean lattice \(L\) let
\[
   \eta_{\rm dens}(L)=\max_{0\ne J\subseteq L^*}
                       (\det J)^{-1/\operatorname{rank}J}.
\]
This is the quantity \(\eta_{\det}(L^*)\) in the notation of [Regev–Stephens-Davidowitz, A Reverse Minkowski Theorem, §1](https://annals.math.princeton.edu/2024/199-1/p01). The maximum includes every rank, in particular the full dual. This is a geometric parameter and not the actual Gaussian smoothing width. For any cyclotomic fractional ideal \(I\), with any real positive diagonal metric in the canonical places, it has the exact value \((\det L)^{1/n}\) on the resulting lattice \(L\). The same applies to its dual with the dual metric. The reason is the following exact stability property:
\[
              \det J \ \ge\ (\det L)^{\operatorname{rank}J/n}
                     \qquad(0\ne J\subseteq L).                         \tag{5}
\]
This includes ideals that do not have a short known basis or an orthogonal chart.

Here are self-contained details of this use of the classical maximal-slope argument. For any Euclidean lattice the quantity
\(\mu=\min_{J\ne0}(\det J)^{1/\operatorname{rank}J}\) is attained. At each fixed rank the wedge of an integral basis of \(J\) is a vector of the exterior lattice and has length \(\det J\); this gives only finitely many candidates with bounded volume for primitive \(J\). Passing to the saturation can only decrease \(\det J\). For primitive sublattices \(J_1,J_2\), with the zero sublattice assigned determinant one,
\[
    \det(J_1\cap J_2)\det(J_1+J_2)\le \det(J_1)\det(J_2).                 \tag{6}
\]
For example, take the orthogonal quotient by the real span of their intersection; the remaining volumes multiply up to the volume loss on projecting one complementary span perpendicular to the other. The intersection is primitive in each summand and in their sum, so this volume calculation has no missing index. If the intersection is zero, equality holds precisely when their spans are orthogonal. The rational-span intersection has exactly the rank of the lattice intersection. By (6) and rank additivity the sum of two minimizers is again a minimizer. Therefore the unique maximal-rank minimizer is saturated, contains every minimizing sublattice, and is fixed by every lattice isometry. This is the familiar canonical destabilizer, included to fix the exact quantifiers.

Multiplication by \(\zeta_M\) is an integral isometry in every conjugate-paired positive canonical width, because it is a rotation at each complex place (or an ordinary sign in the trivial real case). Its action on \(I\otimes\mathbb Q\) is rationally irreducible: a nonzero rational invariant subspace is a module over \(\mathbb Q[\zeta_M]=K\), of which the ambient space is one-dimensional. Thus the maximal-rank minimizer is full, and by saturation must be all of \(L\). This proves (5), including for \(D\sigma(I^\vee)\), and computes the exact determinant parameter. The general canonical filtration and its isometry invariance are classical; see [Coulangeon–Nebe, Slopes of Hermitian lattices, tensor product and group actions, §§1–2](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/slopesproduct.pdf). We do not claim a new filtration theorem.

### Equality structure and rational inputs

There is more information than the minimum in (5). Normalize \(L\) to determinant one. A sublattice is critical if it has determinant one in that normalization; such a sublattice is primitive by (5). Choose a critical sublattice of minimum positive rank and take its orbit under the root rotation. Distinct members of this orbit have zero intersection: otherwise (6) and stability force an intersection of determinant one, which contradicts minimum rank unless the two sublattices coincide. They are then perpendicular by equality in (6). Their orthogonal sum has determinant one and full rank by irreducibility, hence equals the lattice. Moreover any critical sublattice intersects each orbit block either in that whole block (itself saturated), or in zero, in which case it is orthogonal to the block. It is exactly the sum of the included blocks. Conversely all sums of blocks are critical, and the blocks cannot split further: a nontrivial orthogonal split would have determinant one on both pieces by stability and contradict minimum rank. Thus **all ties in the determinant certificate** are precisely sums of the finest orthogonal factors. Orthogonal decomposability is equivalent to having a proper nonzero critical sublattice here.

There is one transitive cycle of \(b\) finest blocks. If \(F=\mathbb Q(\zeta_M^b)\), one block is an \(F\)-line over \(\mathbb Q\). In fact its rational span is \(F\)-linear since it is fixed by \(\zeta_M^b\), and has dimension \(n/b\). The inequality \([K:F]\le b\) from \(X^b-\zeta_M^b\), together with \([F:\mathbb Q]\le n/b\), forces equality on both sides. The cycle length divides \(M\), and \(\varphi(M)/\varphi(M/b)=b\) then implies \(b\mid M/\operatorname{rad}M\). In particular **squarefree root order is strictly stable** for every such ideal and every real archimedean shape: no proper nonzero normalized sublattice has determinant one. For an exact rational trace metric, the earlier [classical orthogonal-factor algorithm](https://github.com/mxym/math/blob/5a6403cd846e849a7dd24b09dba06d527d314351/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-cyclotomic-ideal-orthogonal-decomposition.md) computes those blocks and thus a description of all the ties; the structural cycle restriction was already available there. The new consequence here is classification of the determinant minimizers, not a new algorithm for the orthogonal split. It is a description by subsets, not an assertion that an exponentially long list can be written out in polynomial time.

An elementary bit gap is available under any exactly rational Gram matrix \(G\) for \(L\). Choose an integer \(c>0\) clearing denominators, write \(A=cG\) and \(D_0=\det A\in\mathbb Z_{>0}\). For a rank-\(k\) sublattice represented by integer columns \(E\), the normalized squared determinant is \(m/D_0^{k/n}\) with \(m=\det(E^t A E)\in\mathbb Z_{>0}\). If it is not critical, \(m^n\ge D_0^k+1\), so the normalized determinant itself is at least \(1+1/(4n D_0^k)\), by the derivative bound for \((1+x)^{1/(2n)}\) at \(0\le x\le1\). The gap can be tiny, but its bit precision is polynomial and no separation is promised for arbitrary nonalgebraic metrics.

## 3. Proof of the smoothing bound and its strength

The normalized \(\Lambda/a\) in (1) is stable by (5). Use [Letwin–Reis–Rothvoss, Strongly log-concave measures and lattices, proof of Theorem 1.7, p. 18](https://arxiv.org/pdf/2610.29238v1), the spectral reverse-Minkowski inequality
\[
          \rho_s(L_0)\le\bigl(1-e^{-1/(2e s^2)}\bigr)^{-n}
\]
for a weakly stable lattice \(L_0\). The full spectral inequality, not just their fixed-error Theorem 1.7, gives every \(\epsilon\) in (2). It uses the lift with strong log-concavity \(2\pi/e\) on the dual torus and oscillator spectral comparison. This powerful result is used as a cited theorem, not reproved or claimed here. For dimension one the same bound follows by pairing indices \(2j-1,2j\) of the geometric series: \(2e^{-\pi a^2j^2}\le e^{-a^2(2j-1)/(2e)}+e^{-a^2(2j)/(2e)}\) for \(j\ge1\). Substitute \(L_0=\Lambda/a\), \(s=1/a\). If \(x=e^{-a^2/(2e)}\) and \(nx\le1/4\), the elementary estimates \(-\log(1-x)\le4x/3\) and \(e^{4nx/3}-1\le4nx\) prove the stated accuracy. Checking a public width needs only (3), not computation of the log-concave lift.

For (4), first at \(a_*^2=2e\log(8n)\) the nonzero mass is at most \(1/2\). For \(0\ne y\in I^\vee\), the arithmetic-geometric mean inequality applied across the places gives
\[
 \|D\sigma(y)\|^2
   \ \ge\ n(\textstyle\prod_i r_i)^{2/n}|N(y)|^{2/n}
   \ \ge\ n(\textstyle\prod_i r_i)^{2/n}N(I^\vee)^{2/n}.
\]
Indeed \((y)\subseteq I^\vee\), so its absolute norm is at least that ideal norm even for fractional ideals. The normalized lattice has shortest squared length at least \(n/\Delta^{1/n}\). At the larger \(a\), peeling the extra factor \(\exp[-\pi(a^2-a_*^2)n/\Delta^{1/n}]\) from every nonzero contribution gives (4). In the dyadic example \(I=R^\vee\) and \(I^\vee=R\), whose power-basis trace Gram is \(nI_n\). This gives the lower bound from its \(2n\) shortest points.

**Exact extreme-width refinement.** The older [Regev–Stephens-Davidowitz, Theorem 1.6](https://arxiv.org/pdf/1611.05979v6) implies that, when \(a^2\ge(n+2)/(2\pi)\), the right side of (2) may instead be replaced by
\[
  \left(1+2\sum_{j\ge1}e^{-\pi a^2j^2}\right)^n-1.                \tag{8}
\]
Here we are applying their sharp bound for weakly stable lattices at width \(1/a\), not proving a new general maximizer. In a dyadic degree the cube attains (8) for this family. If \(\epsilon\le 2n e^{-(n+2)/2}\), the exact worst-case determinant threshold in that degree therefore occurs at the unique cube crossing with (8) equal to \(\epsilon\); no smaller \(a\) can work because of the cube itself. This crossing satisfies \(a^2=\pi^{-1}\log(2n/\epsilon)+O(\epsilon)\) as \(\epsilon\to0\), uniformly in that range: put \(x=e^{-\pi a^2}\), bound the scalar tail after the first shell by \(2x^4/(1-x^5)\), and use \(nx\le\epsilon/2\) at the crossing. It is a high-accuracy refinement, not an optimum at the general fixed-error \(\log n\) window.

This method is not valid for an arbitrary number field or arbitrary covariance. A concrete distinction is the ordinary quadratic ring of discriminant five: its unit \(1\) has length \(\sqrt2\) below the normalized determinant scale prior to rescaling, \(\Delta^{1/4}=5^{1/4}\). The lattice is not stable after determinant normalization. The cyclotomic proof requires a rationally irreducible **isometry**, not just an irreducible multiplication table. Arbitrary metric matrices that do not commute with it need not preserve the conclusion.

## 4. Exact connection with the earlier Ring-LWE proof

The definition used in PRSD Lemma 6.9 is
\[
        c_{\rm PRSD}=(\textstyle\prod_i r_i)^{1/n}(N(I)\Delta)^{-1/n}
                  = a\,\Delta^{-1/(2n)}.
\]
Their packing proof supplies error \(e^{-c_{\rm PRSD}^2 n}\) when \(c_{\rm PRSD}\ge1\) over all number fields. On every full cyclotomic field (2) is an alternative replacement **for this lemma**, and certifies \(c_{\rm PRSD}\ge\sqrt{2e\log(4n/\epsilon)}/\Delta^{1/(2n)}\) for the prescribed error. In dyadic fields \(\Delta^{1/(2n)}=\sqrt n\), so at any inverse-polynomial error the sufficient level drops from \(1\) to \(O(\sqrt{\log n/n})\), and at \(\epsilon=2^{-\lceil\log_2 n\rceil^2}\) it is \(O(\log n/\sqrt n)\). This is a comparison at specified \(\epsilon\), not a refutation of their stronger \(e^{-n}\) error at \(c_{\rm PRSD}=1\). The dyadic example shows the correct determinant order at each such target. In the equal-width case on any supplied \(I\), this gives the public prescription
\[
       \eta_\epsilon(I)\ \le\ (\det\sigma(I))^{1/n}
                           \sqrt{2e\log(4n/\epsilon)}.                   \tag{7}
\]
One can use a conservatively rounded rational bound from (3) in the hypothesis \(r\ge\sqrt2\,q\eta(I)\) of PRSD Lemma 6.6. Equation (7) avoids a computational invocation of the instance's actual smoothing parameter but may choose a wider baseline than necessary. It does not provide the samples at that width. Neither their oracle nor the quantum step in Lemma 6.7 is affected.

For uses involving a torus, Poisson summation bounds the wrapped density deviation from Haar pointwise by \(\rho_1(\Lambda)-1\), so the same check holds uniformly over all translated centers. The product TV bound then applies to any requested \(\ell\) independent outputs, by taking one-row error at most \(2\delta/\ell\) (or any smaller valid accuracy) for target TV \(\delta\). If widths share a latent value but the certificate holds uniformly under conditioning on that value, averaging the product bound is valid. In particular the analytic plateau comparison with Haar in §6.1, which uses \(I=R^\vee\) in Lemma 6.9 and changes one canonical place, can use this narrower determinant criterion; it does not follow that their full oracle protocol may shorten its schedule or change its other hypotheses. If a declared single place of real dimension \(d\) is broadened by \(\exp(t)\), \(a\) grows by \(\exp(dt/n)\), exactly as in (1). This gives an explicit sufficient enlargement at the indicated error; no unknown data are estimated here.

The Gaussian maximum theorems in the earlier [dyadic](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md) and [cyclotomic](https://github.com/mxym/math/blob/0c4bed951d45c1d6681328bfca4bb11a1dab9a4d/research/euclidean-tensor-geometry/theoretical-cryptography/cyclotomic-arakelov-global.md) notes compare normalized theta to the trivial ideal at larger stated heat under their own hypotheses. The present statement is not a new maximizing lattice, and does not replace their equality claims. Its new content is the explicit determinant-only input for the PRSD-style smoothing check at the \(\log(n/\epsilon)\) squared-width scale, and the precise orbit-block interpretation of determinant ties. We have not found this combination in the cited proof or the preceding notes; neither the slope lemma nor the spectral reverse-Minkowski theorem is new. The exact finite verifier checks determinant scales, rational tie arithmetic and synthetic shape fixtures, not the spectral theorem.
