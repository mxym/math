# Recognizing hidden finite-field blocks in a two-cubic Fourier overlap

This note concerns exact uniform classical computation of one structured quantum amplitude. There is no field description or block decomposition in the input. Two tensors recover it jointly. The recognition conditions below are sufficient and testable; this is not an algorithm for all cubic Fourier overlaps and does not settle \(P\) versus \(BQP\).

## 1. Statement and input

Fix the integers \(D\geq 3\) and \(r_0\geq 3\). Given explicitly specified \(n\)-dimensional binary spaces \(V,W\), Boolean algebraic normal forms \(f,g\) of degree at most three, and an invertible binary matrix \(M\), put \(B(x,y)=x^{\mathsf T}My\). Consider
\[
 {\cal A}(f,g;B)=2^{-3n/2}\sum_{x\in V,\,y\in W}(-1)^{f(x)+g(y)+B(x,y)}.
\]
For \(M=I\) this is the usual real two-phase Forrelation amplitude. For general \(M\) the middle transform just includes an invertible linear Clifford. The input includes the dimensions in an explicit-coordinate model (in particular, an \(n\times n\) matrix encoding suffices). The case \(n=0\) is trivial.

Let \(T_f,T_g\) be the alternating third polarizations. A form \(T\) is *concise* if \(T(x,\cdot,\cdot)=0\) implies \(x=0\). Its centroid is
\[
 C(T)=\{A:T(Ax,y,z)=T(x,Ay,z)=T(x,y,Az)\text{ for all }x,y,z\}.
\]
For \(A\in\operatorname{End}V\) write \(A^*=M^{-1}A^{\mathsf T}M\), so \(B(Ax,y)=B(x,A^*y)\).

The recognizable class is specified by the following conditions.

1. Both polarizations are concise. \(C(T_f)\) is reduced (has no nonzero nilpotent) and \(C(T_g)=C(T_f)^*\).
2. For the primitive idempotents \(e_i\) of \(C(T_f)=\prod_i K_i\), let \(V_i=e_iV,\ W_i=e_i^*W\), with their induced \(K_i\)-module structures. Each \(V_i\) has \(K_i\)-dimension at most \(r_0\).
3. In these decompositions \(f=f(0)+\sum_i f_i,\ g=g(0)+\sum_i g_i\), with \(f_i=f|_{V_i}-f(0)\) and \(g_i=g|_{W_i}-g(0)\). Each \(f_i,g_i\), expressed in an arbitrary basis over the induced \(K_i\), is the absolute trace of an ordinary \(K_i\)-polynomial of total degree at most \(D\).

**Theorem.** The conditions can be recognized deterministically in polynomial bit time. On this class the amplitude can be computed exactly in deterministic polynomial bit time, as an integer times \(2^{-3n/2}\). There may be arbitrarily many fields, of different and unbounded binary extension degrees. A failure of recognition makes no claim about intractability, or about representations over a smaller ring than the full centroid.

## 2. Recovering and coordinatizing the fields

All tensor coefficients, the contraction radical and both centroid bases are obtained by binary linear algebra (one can write at most \(2n^3\) centroid equations on \(n^2\) entries). Here is the algebra argument for a concise trilinear form. For \(A,B\) in its centroid, one can move them from the first to the second slot successively to obtain
\[
 T(ABx,y,z)=T(Bx,Ay,z)=T(x,BAy,z).
\]
Moving \(A\) through the third slot instead gives
\[
 T(ABx,y,z)=T(Bx,y,Az)=T(x,By,Az)=T(x,ABy,z).
\]
Conciseness and symmetry of the alternating form in characteristic two imply \(AB=BA\); transferring to either slot then proves closure under products. Identity and linear closure are immediate. The adjoint takes products in reverse order, which is immaterial on these commutative algebras. Equality of the two represented centroid spaces is a linear membership test.

In this finite commutative binary algebra the squaring map \(F\) is linear and injective precisely when there are no nonzero nilpotents. In a reduced component \(eC\), \(\ker(F-I)\) is its space of idempotents. If the dimension exceeds one, choose an idempotent \(d\) other than \(0,e\) and split into \(dC\) and \((e+d)C\). If the dimension is one, the component is a field: any nonzero \(x\) has powers eventually repeating; some positive power in the eventual cycle is a nonzero idempotent, hence equals \(e\). (Take the exponent large and divisible by the eventual period.) Thus \(x\) is a unit. This gives the primitive factors via polynomially many linear solves, without factoring a polynomial of field-size degree.

For completeness one can put each computed field \(K_i\) of binary dimension \(a_i\) in irreducible-polynomial representation in deterministic polynomial time. Its maximal proper subfields are \(\ker(F^{a_i/\ell}-I)\) for the distinct primes \(\ell\mid a_i\), found by trial division on \(a_i\), not on the field size. Count elements outside their union in any binary coordinate prefix by inclusion-exclusion. Each intersection count is either zero or a power of two given by an affine rank, and \(2^{\omega(a_i)}\leq a_i\) for \(a_i\geq 2\). The complement is nonempty (the multiplicative group of a finite field is cyclic). Greedily extend a prefix with a nonempty complement, yielding a field generator. Its powers form a binary basis and its first relation is the required irreducible polynomial. When \(a_i=1\), use the field itself. Independent module vectors are found greedily, adjoining their products by the computed binary basis of the field and testing binary rank. All of these operations work with the actual matrices, not generative promises about input coordinates.

## 3. Pairing and phase tests

For \(i\ne j\), balanced adjoints give
\(B(e_ix,e_j^*y)=B(x,e_i^*e_j^*y)=0\).
It follows from nondegeneracy of \(B\) that its restriction to a matching pair \(V_i,W_i\) is nondegenerate, so the binary and hence the field dimensions match. Furthermore the restricted pairing is balanced under \(K_i\). There is a unique \(K_i\)-bilinear pairing \(\beta_i\) with
\[
 \operatorname{Tr}_{K_i/\mathbb F_2}(\lambda\beta_i(x,y))=B(\lambda x,y)
 \qquad(\lambda\in K_i).
\]
This follows from nondegeneracy of the finite-field trace form; balance gives linearity in the second argument and the formula gives linearity in the first. A binary trace-dual linear solve on each pair of module basis vectors computes its matrix. In particular \(B(x_i,y_i)=\operatorname{Tr}(\beta_i(x_i,y_i))\).

The top degree already separates across blocks: if \(x\in V_i,y\in V_j\) and \(i\ne j\), transferring \(e_i\) from \(x\) to \(y\) shows \(T_f(x,y,z)=0\). This does not force the quadratic part to separate. We check the full condition by substituting the adapted binary basis into the input ANF and testing for mixed monomials. The substitution uses only terms of degree at most three; constants are recorded once globally.

For each block, form a general \(K_i\)-polynomial \(P(z)\) of ordinary degree at most \(D\) in at most \(r_0\) variables. A trace of each field monomial with a field basis coefficient, expanded in the new binary coordinates, has a Boolean ANF of degree at most \(D\). Use precomputed binary structure constants for multiplication, and reduce \(x_j^2=x_j\); this is polynomially many monomials for fixed \(D\). Thus \(\operatorname{Tr}P=f_i\) or \(g_i\) is a binary linear system on the unknown field coefficient bits. Its equality includes zero coefficients in all higher grades. This tests equality as a function, not merely equality of its third polarizations. It is invariant under changes of module basis, since ordinary total degree does not grow under field-linear substitution. There is no assumption that residual Boolean quadratics become field quadratics; for example, terms \(z_j^2z_k\) can contribute binary quadratics, whereas some other binary quadratics fail the fixed-degree test.

## 4. Exact evaluation

Write \(P_i,Q_i\) for the two polynomials found in each block. The unnormalized signed sum is exactly
\[
 (-1)^{f(0)+g(0)}
 \prod_i \sum_{z,w \in K_i^{r_i}}
  (-1)^{\operatorname{Tr}(P_i(z)+Q_i(w)+\beta_i(z,w))}.
\]
Indeed the two coordinate maps are bijections, the phases separate, and the bilinear pairing has no off-block terms. Denote \(q_i=|K_i|\) and the field exponent polynomial by \(H_i(z,w)\). The sum in block \(i\) equals
\[
 \#\{(z,w,u)\in K_i^{2r_i+1}:u^2+u=H_i(z,w)\}-q_i^{2r_i}.
\]
The equation has exactly two solutions when the trace of \(H_i\) is zero and none otherwise. The variable count, degree and characteristic are fixed, so the deterministic point-counting bound of Lauder and Wan applies with cost polynomial in \(a_i\) in the given field model. Every exact intermediate integer in the block products has \(O(n)\) bits (and the final answer is in \(\mathbb Q(\sqrt 2)\) with polynomial bit size). No probability, numerical accuracy parameter or field-coordinate advice is used.

## 5. A concrete recognition example and boundaries

On \(K^3\), \(T(x,y,z)=\operatorname{Tr}\det(x,y,z)\) is concise, and its binary centroid consists of exactly the \(K\)-scalars. In fact, if \(y\in Kx\), then \(T(Ax,y,z)=T(x,y,Az)=0\) for every \(z\). Varying \(z\) and using trace nondegeneracy shows \(Ax\in Kx\) for \(x\ne0\). A binary-linear map preserving every \(K\)-line is scalar: compare two independent vectors and their sum, then compare collinear vectors with any independent third vector. The converse is immediate. This tensor is the polarization of \(x\mapsto\operatorname{Tr}(x_1x_2x_3)\). For a direct sum of concise forms the centroid preserves each block: for \(x\) in one block and \(y,z\) in a different one, transfer \(A\) from \(x\) to \(y\); the right side vanishes, and conciseness in the other block rules out leakage. Therefore direct sums of these phases (with permitted lower terms), paired by any invertible trace-bilinear form on each block, meet the hypotheses. Independent arbitrary binary changes of coordinates on the two sides do not affect recognition.

Conversely, an alternating binary trilinear form, after quotient by its radical, is a trace of a determinant on \(K^3\) for some field \(K\) exactly when its concise centroid is a field \(K\) and its dimension over \(K\) is three. The forward implication is the preceding argument. For the reverse implication recover \(t\) from
\(\operatorname{Tr}(\lambda t(x,y,z))=T(\lambda x,y,z)\) for all \(\lambda\). Balance gives field trilinearity. To test alternation with two repeated arguments, transfer \(\lambda\) to the third slot (or, in any repeated-slot pair, to the slot not repeated); trace duality now gives zero. The nonzero alternating field form in dimension three is a scalar volume form. This auxiliary criterion is for the polarization only: it does not automatically extend the amplitude theorem to arbitrary radicals.

The tests for a reduced centroid, adjoint alignment, absence of off-block quadratic phase terms and bounded field degree are distinct. For example the dual-number analogue of the determinant polarization has a nonzero square-zero centroid operator. Adjoining a mixed binary quadratic to otherwise separated phases leaves the centroids unchanged, but leaves the stated class. This is not a black-box query result or a claim about arbitrary explicit cubic phases.

The companion Python checker reconstructs centroids, idempotents, field modules, trace-polynomial lifts and pairing entries on seven finite examples, some with repeated factors, different field sizes or independent binary coordinate scrambles. It compares the reconstructed block products with whole binary Walsh sums. Four checks address nonreducedness, failed alignment, a mixed quadratic, and a field-degree obstruction. It uses enumeration for the small finite-field tests; it does not implement the point-counting oracle or validate it empirically.

### Sources and relation to earlier work

- Huang, Lu, Ye and Zhang, [Centers of multilinear forms and applications](https://doi.org/10.1016/j.laa.2023.05.012), develop the centroid, its commutative algebra structure and direct-sum decomposition. See also First, Maglione and Wilson, [A spectral theory for transverse tensor operators](https://arxiv.org/abs/1911.02518). Centroid recovery and splitting themselves are not new here.
- Lauder and Wan, [Counting points on varieties over finite fields of small characteristic](https://arxiv.org/abs/math/0612147), supply the fixed-parameter point count; see also the use with supplied field coordinates in [the earlier field-quotient note](FactorFieldQuotientExactSimulation.md). The distinguishing step here is recognizing paired field actions from explicit binary phases and testing the lower-degree terms before evaluating the amplitude.
- Aaronson and Ambainis, [Forrelation](https://doi.org/10.1137/15M1050902), study oracle/query complexity. Bravyi, Gosset, Grier and Schaeffer, [Classical algorithms for Forrelation](https://arxiv.org/abs/2102.06963), derive general exponential-time and structured graph-based algorithms; the structural certificate here concerns a different input family.
