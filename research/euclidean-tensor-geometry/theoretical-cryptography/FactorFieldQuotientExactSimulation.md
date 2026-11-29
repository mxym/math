# Exact p-adic simulation with a bounded nonlinear field quotient

Fix a prime \(p\), a polynomial degree bound \(D\), and a nonnegative integer \(b\). Work over the supplied finite field \(K=\mathbb F_{p^a}\) in a polynomial basis, with \(a\) variable. A basis label of one field register is an element of \(K\), encoded by \(a\) \(p\)-level digits. Let \(\chi(x)=\exp(2\pi i\,\operatorname{Tr}_{K/\mathbb F_p}(x)/p)\).

Consider circuits with explicit invertible \(K\)-affine basis permutations, field Fourier gates \(q^{-1/2}\chi(xy)\) (and their inverses) on single field registers, and diagonal phases \(\chi(P(x))\) for supplied ordinary \(K\)-polynomials of degree at most \(D\). Gate count, number of field registers and number of Fourier gates are unrestricted within the explicit input. The affine path representation below collects the phase as a polynomial \(R(t)\) in all path choices. The certificate is
\[
       R(t)=R_2(t)+H(Lt),\qquad \deg R_2\le2,\quad
                \operatorname{rank}_{K} L\le b,\quad \deg H\le D,
\tag{1}
\]
an **ordinary field-polynomial identity**, not a Boolean ANF after arbitrary bit changes. Under this certificate there are deterministic polynomial-bit-time exact algorithms for a specified basis amplitude and any specified affine **whole-field label** output event. For normalized trace the certificate includes the input basis word as additional variables and the same result applies. The output can be represented in the fixed number field \(\mathbb Q(\zeta_p,\sqrt p)\).

This is a classical simulation theorem for a specified field-compatible class. It is not a bound on the number of ordinary Hadamard gates, not general weak sampling, and not a resolution of \(\mathsf P\) versus \(\mathsf{BQP}\). Over \(p=2\), a single field Fourier spans \(a\) ordinary Hadamard digits up to known basis conversion, and its joint phase may have linearly large Boolean third-derivative complexity.

## 1. Path representation and a locally verifiable sufficient condition

Write \(q=p^a\). At every field Fourier gate on a register with old label \(u\), introduce an independent choice \(v\in K\) for the new label, add \(uv\) (or \(-uv\) for the inverse transform) to the phase, and multiply the common normalization by \(q^{-1/2}\). An affine basis permutation updates all current labels as affine functions of the introduced variables. At a diagonal gate substitute these current affine forms into its provided \(P\) and add the resulting polynomial. Thus with \(h\) Fourier gates and fixed input, the output word is a \(K\)-affine map \(F(t)\) of \(t\in K^h\), with the ordinary degree of \(R\) at most \(\max(D,2)\). The amplitude at label \(y\) is
\[
                 q^{-h/2}\sum_{t:\,F(t)=y}\chi(R(t)).
\tag{2}
\]
All formal coefficients can be collected in polynomial bit time for fixed degree: there are \(O((h+\text{register count}+1)^{\max(D,2)})\) potential monomials. For normalized trace take the initial word \(x\) as additional independent field variables, enforce \(F(x,t)=x\), and include \(q^{-\text{register count}}\) in (2).

A convenient sufficient certificate can be checked at the gate level. Suppose each diagonal phase is provided as a field quadratic plus an ordinary degree-\(D\) polynomial of designated field-linear forms of the state at that gate. Pull those forms back along the affine path labels. If their linear parts span a subspace of dimension at most \(b\) in the common path coordinate space, choose a basis \(L\) of their rows, substitute the corresponding linear combinations and constants into \(H\), and obtain (1). This test avoids guessing a nonlinear path decomposition or relying on polynomial cancellations. One can also verify a supplied (1) directly by coefficient comparison.

In large characteristic \(p>D\) the smallest *formal* quotient dimension in (1) is found without advice. Let \(R_j\) be the degree-\(j\) homogeneous part for each \(j\ge3\). Solve the linear equations \(\partial_v R_j=0\) in a direction \(v\). In coordinates adapted to the common kernel, each \(R_j\) is independent of the kernel coordinates, because all nonzero exponents through \(D\) are invertible in the characteristic. Conversely any direction in \(\ker L\) annihilates those homogeneous parts. This gives the minimum rank and a decomposition by substitution. This argument is **not** invoked in small characteristic: derivatives of \(p\)-th powers can vanish without formal independence there. For \(p=2\), verification of the supplied quotient remains polynomial.

## 2. Eliminate all quadratic fiber variables exactly

First solve any affine constraints on the path variables by field Gaussian elimination. Pullback preserves (1); constants can be absorbed into \(H\). Choose affine coordinates \((u,v)\) on the resulting path space with \(u\) containing at most \(b\) free quotient coordinates and \(H\) depending only on \(u\). The remaining quadratic can be written
\[
        Q_0(u)+Q_V(v)+\ell(u)^\top v,
\]
where its coefficients of degree two in \(v\) are fixed, and \(\ell(u)\) is affine. The following exact operation replaces the sum over an arbitrarily large number of \(v\) variables by a scalar and a quadratic correction in \(u\), with additional affine constraints on \(u\).

For \(p\) odd, diagonalize \(Q_V\) by symmetric Gaussian elimination over \(K\). The kernel variables require their associated affine coefficients of \(\ell(u)\) to vanish, and multiply the sum by \(q\) each when the constraint holds. Each nonzero diagonal \(c\) contributes
\[
  \sum_{z\in K}\chi(cz^2+\lambda(u)z)
       =\chi(-\lambda(u)^2/(4c))\sum_{z\in K}\chi(cz^2).
\]
The univariate constants on the right are computed exactly by the fixed-dimensional character-sum algorithm in Section 3, avoiding any choice of a Gauss square-root sign.

In characteristic two, absorb each square \(c v_i^2\) in the trace into \(c^{q/2}v_i\), using \(\operatorname{Tr}(w^2)=\operatorname{Tr}(w)\). Reduce the remaining alternating polar form into nondegenerate pairs and a radical by binary-symplectic-style elimination **over \(K\)**. Squares created by that linear basis change can again be absorbed into the linear coefficients. A nondegenerate pair contributes
\[
      \sum_{z,w\in K}\chi(czw+\lambda(u)z+\mu(u)w)
                  =q\,\chi(-\lambda(u)\mu(u)/c),
                  \qquad c\ne0 ,
\]
and each radical variable again enforces a linear condition. These formulas are the exact additive-character orthogonality computation, not a bound by rank. Thus the remaining sum has at most \(b\) field variables, ordinary degree at most \(\max(D,2)\), and known affine restrictions. All factors obtained by the elimination have polynomial bit descriptions. No promise of large bias or well-conditioned scaling is needed.

For the probability of a terminal affine field-label event \(E\), expand the absolute square and sum the common final word. Two independent paths \(t,t'\) contribute only if \(F(t)=F(t')\in E\), a \(K\)-affine constraint. Their phase is \(R(t)-R(t')\); its nonlinear quotient has rank at most \(2b\) from the two copies of \(L\). Repeating the same elimination then computes the probability exactly with prefactor \(q^{-h}\). More generally one can include a fixed number of bounded-degree field polynomial equations on additional **designated active output forms**. Their pullbacks must be included in the active-rank bound; they do not participate in the quadratic fiber elimination and are retained as equations on the final bounded-dimensional quotient. We make no claim about unconstrained predicates on individual binary digits of field labels.

## 3. Exact Artin--Schreier counting on the active variables

For an ordinary field polynomial \(J(u)\) of fixed degree in at most a fixed number of variables, let \(N_j\) count \(u\) with \(\operatorname{Tr}(J(u))=j\in\mathbb F_p\). After affine restriction, if any, choose \(\eta\in K\) of trace one. Such an element is found by inspecting the traces of basis elements (one must be nonzero by the nondegenerate trace pairing) and rescaling; \(\operatorname{Tr}(1)\) need not be nonzero. The additive map \(w\mapsto w^p-w\) has kernel \(\mathbb F_p\) and image exactly the trace-zero hyperplane, by telescoping trace and cardinality. Consequently
\[
     p N_j =
     \#\{(u,w)\in K^{\dim u+1}: w^p-w=J(u)-j\eta\}.
\tag{3}
\]
If extra active equations were provided, retain them when counting the right side. [Lauder--Wan, Theorem 1 and its fixed-equation-count extension](https://people.maths.ox.ac.uk/lauder/papers/LWZetaOct26MSRI.pdf) give deterministic polynomial bit time in \(\log q\) for the exact field point count with fixed characteristic, number of variables, degree and number of equations, using the supplied irreducible polynomial for \(K\). Count can be read from the first coefficient of the zeta function, or use their direct point-count proposition. The bound requires **bounded quotient dimension**; it is not a generic polynomial-time algorithm for degree-three polynomials on an arbitrary growing number of binary variables. Compute the \(p\) numbers (3) and the exact character sum \(\sum_j N_j\zeta_p^j\). This also supplies the univariate quadratic constants used above. Together with all normalization powers and Gaussian factors, it proves the claimed exact bit algorithms.

The use of signed or rooted path sums is standard (e.g. [Montanaro](https://arxiv.org/abs/1607.08473)); the use of Artin--Schreier covers and the point-count algorithm is classical. The simulation combination here uses their bounded dimension **after exact joint Gaussian elimination**, which is why many extra field Fourier coordinates can be present. It would not follow by feeding all original path variables into a fixed-dimensional algorithm, or from only a low degree bound on a Boolean phase.

## 4. A high-Boolean-rank test family

For \(p=2\), consider \(K^3\mapsto K^3\) with the quadratic involution
\[
                     Q(a_1,a_2,a_3)=(a_1,a_2,a_3+a_1 a_2).
\]
On six independent field registers \((s,x)\), use the phase
\[
                f(s,x)=(-1)^{\operatorname{Tr}(s^\top Q(x))}.
\]
The paired Fourier-dual phase on labels \((u,v)\) is
\(g(u,v)=(-1)^{\operatorname{Tr}(v^\top Q^{-1}(u))}\).
Fourier summation over \(s\) enforces \(Q(x)=u\); hence the normalized six-register phase states have signed Forrelation one. Multiplying \(g\) by any nontrivial field-linear sign produces a pair with overlap zero. The duality is the standard Maiorana--McFarland calculation, not a new relation construction (compare [Girish--Servedio](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2026.72)).

What matters for the certificate is that the binary third-derivative complexity is not small. The cubic part is \(\operatorname{Tr}(s_3 x_1 x_2)\) on three active field coordinates and its third polarization is the binary trilinear form \(\operatorname{Tr}(\det(U,V,W))\) on \(K^3\); the other three coordinates are spectators. If \(U\ne0\), the bilinear form in \(V,W\) has radical exactly the \(K\)-line \(KU\). Indeed a nonproportional \(V\) gives a nonzero field-linear determinant functional in \(W\), which has nonzero absolute trace for some \(W\). Thus its binary symplectic quotient has rank \(2a\). Any binary subspace on which the third form vanishes projects to a subspace of \(K^3\) that is isotropic for this form for any nonzero projected \(U\) in it, of dimension at most \(2a\); a field plane attains this. Including spectators, the minimum binary codimension for a quadratic restriction is exactly \(a\). Also
\[
 \|f\|_{U^3}^{8}
   =\Pr_{U,V}[\operatorname{Tr}(\det(U,V,\cdot))=0]
   =q^{-3}+(1-q^{-3})q^{-2}.
\]
The same quantities hold for \(g\) and its linear perturbation, by permuting registers or cancelling the third derivative. Thus the field quotient certificate differs mathematically from an upper bound on the Boolean null-slice codimension, or a high individual Gowers-norm condition. The p-adic route covers arbitrary ordinary higher motions on any fixed number of such field forms, not just this separately calculable involution.

## 5. Reproduction and limits

Run normal Python 3:
~~~sh
python3 verify_field_quotient_exact_simulation.py
~~~
The checker independently verifies path normalization, quadratic fiber elimination, the trace-one Artin--Schreier counts, and the determinant-tensor example on small fields by exact enumeration. The normal replay covers five small fields, 312 quadratic slices, 48 Artin--Schreier counts, 266,304 polar pairs and 4,160 Fourier coefficients. It does not implement or claim to benchmark the published p-adic algorithm. General binary circuit descriptions, arbitrary nonaffine coordinate updates, arbitrary bit-prefix measurements, and growing nonlinear field quotient rank are outside the proof.
