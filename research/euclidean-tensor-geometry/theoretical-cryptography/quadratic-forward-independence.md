# Exact independence of quadratic readouts: polar images, rank-one obstructions, and a scalar algorithm

A known quadratic readout of a uniform finite source need not split into functions of disjoint linear input coordinates in order to be statistically independent of another readout. The correct linear-algebra test is on **one character from each block at a time**. This test does not need phases of Gauss sums, even in characteristic two. It gives a sharp distinction: for a fixed finite field, exact independence is coNP-complete for vector outputs even if one block is only one field element and all coordinates are bilinear. But for **two scalar affine quadratic** outputs over a supplied odd finite field, one can decide it deterministically in polynomial bit time even if the field is exponentially large.

All tests here take explicitly supplied forward functions and a uniform source. There are no observations, inferred data, secret parameters, or assertions about concrete systems.

## 1. The character-by-character rule on arbitrary finite abelian groups

Let \(X\) be uniform on a finite abelian group \(V\), written additively. Let \(Q_i:V\to W_i\), \(i=1,2\), be known maps to finite abelian groups whose cross differences
\[
      Q_i(x+y)-Q_i(x)-Q_i(y)+Q_i(0)
\]
are additive in each variable. Discard the constant terms, which do not affect independence. Identify complex characters with additive characters into \(\mathbb Q/\mathbb Z\). For characters \(\alpha\in\widehat W_1,\ \beta\in\widehat W_2\), let \(f=\alpha Q_1\), \(g=\beta Q_2\), quadratic functions into \(\mathbb Q/\mathbb Z\). Let \(T_f:V\to\widehat V\) and \(T_g:V\to\widehat V\) be their polar maps, and write \(R_h=\ker T_h\), \(I_h=\operatorname{im}T_h\). Call a character pair's scalar \(h\) **live** if \(h|_{R_h}=0\), where the restriction is additive.

**Theorem A.** The readouts \(Q_1(X),Q_2(X)\) are independent exactly when every character pair satisfies the applicable condition:
\[
\begin{array}{ll}
 f,g\text{ both live}: & I_f\cap I_g=\{0\};\\
 f\text{ or }g\text{ not live}: & f+g\text{ not live}.
\end{array}                                                        \tag{1}
\]
In particular, for odd-order \(V\) and homogeneous quadratic maps (here \(Q_i(-x)=Q_i(x)\)), only the first line is needed. If in that homogeneous case \(W_1,W_2\) are cyclic, checking one **generating character** of each suffices. The theorem also applies when the marginals are not homogeneous and the source is of even order.

For comparison, the two-scalar real Gaussian criterion \(AB=0\) concerns orthogonal Gaussian directions and is not (1). Here the image intersection, not its position in any Euclidean scalar product, is what matters. And for vector outputs, intersecting the spans of all images, instead of checking pairs, can give a false negative.

**Proof.** Put \(M(h)=|V|^{-1}\sum_x \exp(2\pi i h(x))\). Squaring its absolute value and replacing \(x\) by \(y+u\) gives
\[
 |M(h)|^2=\frac1{|V|}\sum_{u\in R_h}\exp(2\pi i h(u))
        =
       \begin{cases}
          1/|I_h|,&h\text{ live},\\
          0,&\text{otherwise}.
       \end{cases}                                                 \tag{2}
\]
The inner average over \(y\) is zero unless the polarization at \(u\) is the zero character. On the radical \(h\) is additive, which gives the last equality.

Independence means \(M(f+g)=M(f)M(g)\) at every pair of characters. If either marginal vanishes, (2) proves the second line of (1). Otherwise equality requires \(|I_{f+g}|=|I_f||I_g|\). Since \(I_{f+g}\subseteq I_f+I_g\), the first line is necessary. To show it is sufficient, symmetry of the polar maps gives
\[
                      I_h=R_h^\perp\subseteq\widehat V .
\]
Indeed inclusion follows by symmetry, and both have size \(|V|/|R_h|\). Thus disjoint \(I_f,I_g\) means \(R_f+R_g=V\), and the joint quotient map \(V\to V/R_f\times V/R_g\) is onto with equal fibers. The live phases \(f\) and \(g\) factor through the corresponding quotients, so the full complex equality follows, not just its absolute value. On odd-order \(V\), an additive restriction invariant under \(u\mapsto-u\) is zero. For cyclic outputs every image at a multiple of a generating character is contained in that at the generator, proving the last simplification.

For explicit coefficient lists of affine polynomials of degree at most two over a fixed finite field, a failing pair of characters is a polynomial-length certificate of dependence: each is represented by a field coefficient vector followed by the absolute trace. Use prime-field linear algebra to get all radicals and image intersections, and check each scalar restriction on a prime-field basis of its radical. In particular, squares in characteristic two are not dropped. This proves the coNP bound without computing a single complex number.

## 2. One vector bilinear output and one scalar are already coNP-complete

Here the field \(\mathbb F_q\) is arbitrary and fixed. Identify a space \(U=\mathbb F_q^{b\times k}\) with \(\mathbb F_q^b\otimes\mathbb F_q^k\), let \(S\le U\) be any supplied linear subspace with basis map \(C:\mathbb F_q^s\to S\), and let \(X\in U^*,Y\in\mathbb F_q^b,Z\in\mathbb F_q^s\) be independently uniform. The first readout \(F\in\mathbb F_q^k\) and the second \(G\in\mathbb F_q\) have the formulas
\[
         F_i=X(Y\otimes e_i)\quad(1\le i\le k),\qquad
         G=X(CZ).                                                   \tag{3}
\]
Thus all coordinates are bilinear. For any nonzero coefficient vector \(t\) of \(F\), put \(U_t=\mathbb F_q^b\otimes t\). Average the character of \(t^{\mathsf T} F\) over \(Y\), and that of a nonzero multiple of \(G\) over \(Z\). The two averages are the indicators that \(X\) kills \(U_t\) and \(S\), respectively. This uses the nondegeneracy of the field trace against all field scalars. The joint Fourier coefficient is therefore \(q^{-\dim(U_t+S)}\), whereas the corresponding product is \(q^{-b-s}\). It follows that
\[
       F\ \text{and}\ G\ \text{independent}
       \quad\Longleftrightarrow\quad
       S\text{ contains no nonzero matrix of rank one}.
      \tag{4}
\]
No cancellation or Gauss-sum phase is involved. Each \(U_t\) can be disjoint from \(S\) even when \(S\) is nonzero and the \(U_t\)'s span all of \(U\).

For completeness, deciding the existence of a nonzero rank-one matrix in a supplied linear space is NP-hard in precisely the homogeneous formulation needed here. Start with a Boolean circuit using AND and NOT gates, introduce variables for all its wires, and a homogenizing coordinate \(w\). Require \(x_i^2=w x_i\) for every wire, \(w z=xy\) for an AND gate, \(w z=w^2-w x\) for a NOT gate, and \(w z_{\rm out}=w^2\) for acceptance. A nonzero solution has \(w\ne0\), since \(w=0\) makes all \(x_i^2=0\) in the field. Dividing by \(w\) gives a Boolean assignment, and every accepting Boolean assignment gives such a solution. This holds in every characteristic without any extension field promise. The homogeneous degree-two equations are linear conditions on the entries of \(v v^{\mathsf T}\), where \(v=(w,x_1,\ldots)\); one can select just one matrix entry for each cross monomial, with no division by two. Form the space \(S\) of symmetric matrices satisfying these conditions. A nonzero rank-one symmetric matrix over any field is \(\lambda vv^{\mathsf T}\) with \(\lambda\ne0,\ v\ne0\): write it as \(uv^{\mathsf T}\) and symmetry makes the two rank-one factors proportional. Thus the matrix space has a rank-one member precisely when the circuit is satisfiable. Computing its basis by elimination and forming (3) are polynomial in the circuit size. Combined with (1) this proves **coNP-completeness of exact independence** at each fixed finite field, even with the special form (3) and \(b=k\).

The proof is about decision on explicit distributions, not evaluation on an unknown source or recovering a preimage. Dependence of the two full blocks can coexist with independence of all separate single-coordinate pairs: one can take \(S=\operatorname{span}(y\otimes t)\) for \(t\) with at least two nonzero coordinates, because it meets no \(U_{e_i}\) but meets \(U_t\).

### Largest independent common tensor support

For (3), the largest possible \(s=\dim S\) consistent with independence is
\[
                 \max(b,k)\,(\min(b,k)-1).
       \tag{5}
\]
This is the distance-two case of the rank-metric Singleton bound. For example if \(b\ge k\), deleting one column is injective on any \(S\) with no rank-one member, since its kernel on \(S\) would be supported in that column. The bound is attained: identify columns with \(\mathbb F_{q^b}\) and choose \(\mathbb F_q\)-independent \(\alpha_1,\ldots,\alpha_k\) in this extension. Define \(S\) by \(\sum_i\alpha_i z_i=0\) on its columns \(z_i\). The map has rank \(b\) over \(\mathbb F_q\); if the columns are rank one they have the form \(c_i z\) with \(c_i\in\mathbb F_q\), and the equation forces all \(c_i=0\) or \(z=0\). For \(k>b\), transpose. In particular the coNP-complete test has explicit extremal positive families; disjoint linear input coordinates are not required.

### Exact dependence size for that family

Set \(E=\{X\in S^\perp\}\), which has probability \(q^{-s}\). Given \(X\) outside \(E\), \(G\) is uniform; inside \(E\), \(G=0\). In either case \(F,G\) are conditionally independent given \(X\). Writing \(U_q\) for the uniform scalar law and using signed measure subtraction,
\[
 \mathcal L(F,G)-\mathcal L(F)\otimes\mathcal L(G)
     = q^{-s}\bigl(\mathcal L(F\mid E)-\mathcal L(F)\bigr)
                         \otimes(\delta_0-U_q).
\]
Therefore the total variation to the product is exactly
\[
          2q^{-s}(1-q^{-1})\,\operatorname{TV}
                         \bigl(\mathcal L(F\mid E),\mathcal L(F)\bigr).    \tag{6}
\]
The last scalar law comparison has Fourier difference
\[
         q^{-b}(q^{j(t)}-1)\quad(t\ne0),\qquad
             j(t)=\dim(S\cap U_t),
\]
and zero at the trivial character. This follows by the same annihilation calculation, now with \(X\) uniform on \(S^\perp\). In particular failing the exact test need not mean a substantial distance: (6) is always at most \(2q^{-s}(1-q^{-1})(1-q^{-s})\), using the mixture expression for the unconditioned law of \(F\). Conversely a witness with \(j(t)\ge1\) gives a strictly positive lower bound \(q^{-s}(1-q^{-1})q^{-b}(q-1)\), by the elementary character bound \(2\operatorname{TV}\ge|\widehat{\mu}-\widehat{\nu}|\). No computational hardness at a constant error tolerance follows.

## 3. Two scalar affine quadratic outputs over an odd field: polynomial even for large \(q\)

Suppose the supplied field \(\mathbb F_q\) of odd characteristic is represented with effective arithmetic (e.g. by an irreducible polynomial over its prime field), and both outputs are single field elements. Write their known polynomials as
\[
        x^{\mathsf T}A x+l^{\mathsf T}x+c,\qquad
        x^{\mathsf T}B x+m^{\mathsf T}x+d,
\]
with symmetric \(A,B\). All field operations take bit time polynomial in the field representation. We show exact independence is decidable deterministically in time polynomial in the coefficient bit length and \(\log q\), with no need to factor squarefree polynomials into irreducibles.

For a nonzero scalar character the first output is live exactly when \(l\in\operatorname{im}A\), and the second when \(m\in\operatorname{im}B\). Indeed the restricted homogeneous part vanishes on the radical, which is an \(\mathbb F_q\)-linear space, and a nonzero restricted linear functional would be onto \(\mathbb F_q\) and hence not killed by a nontrivial trace character. Thus marginal liveness does not depend on the choice of the nonzero scalar coefficient. If both are live, (1) is just the single image-intersection test for \(A,B\). Otherwise all mixed characters must be nonlive, which reduces to the condition
\[
     \operatorname{rank}[A+tB\mid l+t m]>\operatorname{rank}(A+tB)
                         \qquad\text{for every }t\in\mathbb F_q^\times .
       \tag{7}
\]
Indeed, rescale the first nonzero character coefficient to one, setting the ratio to \(t\); scalar rescaling changes neither rank nor liveness. Character pairs on the axes automatically factor.

Here is a deterministic large-field test of (7), including pencils that are singular identically. Construct the generic ranks of both matrices in (7), by elimination over \(\mathbb F_q(t)\), and pick a nonzero maximum minor from each, using the constant 1 at rank zero. Denote the product of these two minor polynomials by \(P\). Its degree is at most \(2\dim V\), with the dimension here over \(\mathbb F_q\). Generic rank equals the specialized rank away from its selected minor's zeros: higher minors vanish identically. Compute
\[
                   h=\gcd(P,t^{q-1}-1)
\]
using binary powering modulo \(P\); if \(P\) is constant take \(h=1\). The distinct roots of \(h\) are exactly the exceptional nonzero field points to check. There are \(q-1-\deg h\) nonzero field points outside this set. Test the two generic ranks if this count is positive.

For the exceptional points, implement ordinary Gaussian elimination simultaneously over the product ring \(\mathbb F_q[t]/h\), without naming any of its factors. Given a nonzero prospective pivot \(a\), compute \(g=\gcd(a,h)\). If \(g=1\), the pivot is a unit and its inverse comes from extended Euclid. If \(g\) is a nonconstant proper divisor of \(h\), work in the two rings modulo \(g\) and \(h/g\), reducing the existing state and continuing. They are coprime, since \(h\) is squarefree. A polynomial zero in the current quotient is skipped. Apply this to both matrices, using the same refined factors; on any final factor the two ranks are individually constant. Each nonconstant split partitions the root set, so there are at most \(\deg h\) final factors. Field rank at every root is recovered exactly, since every used pivot is a unit throughout its factor. Reject if the inequality fails anywhere.

Generic rank and the chosen minors use polynomial arithmetic with degrees bounded by minors of a degree-one polynomial matrix (equivalently use fraction-free elimination). Every modular calculation and split is on degree \(O(\dim V)\), and powering costs \(O(\log q)\) modular multiplications. This proves the bit-polynomial claim. It is a genuinely scalar positive result: no enumeration of the \(q^2\) Fourier characters, and no assumption that linear terms can be removed over the whole pencil simultaneously.

## 4. Scope and prior ingredients

The radical formula (2) is standard finite quadratic Gauss-sum theory; see [Deloup](https://www.maths.ed.ac.uk/~v1ranick/papers/deloup1.pdf) and [Deloup–Massuyeau](https://arxiv.org/abs/math/0301040). The rank-one matrix-space existence problem is a special case of MinRank; the projective Veronese encoding above is included to fix the homogeneous finite-field promise, not claimed as a new hardness theorem on matrix spaces. See [Guruswami–Ren–Tang](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.19/LIPIcs.APPROX-RANDOM.2026.19.html) for stronger gap versions of minimum-rank hardness, with a different output problem. The rank-metric bound and its role in codes are classical [Delsarte](https://doi.org/10.1016/0097-3165%2878%2990015-8) and [Gabidulin](https://www.mathnet.ru/eng/ppi967).

The [affine scalar value-law comparison](affine-quadratic-law-identity.md) in this repository compares two separate scalar laws over integer moduli; it must retain some quadratic phases. [Common affine slices for low polar rank](quadratic-polar-affine-slices.md) concern normalization of positive weight functions after a common isotropic restriction. Here the task is different: exact independence of the joint readout from the *same* uniform source, using all character pairs without evaluating phases. The classical ingredients above are used to prove the finite-group independence rule, the bilinear-output complexity frontier, and the large-field scalar exception. These statements assume the given quadratic maps and uniform source throughout; they concern neither approximate independence of arbitrary finite sources nor the complexity of solving a quadratic system supplied with its outputs.

## Exact replay

Run `node verify-quadratic-forward-independence.js`. The checker compares 17208 character pairs against exact probability tables in 168 quadratic fixtures over seven cyclic moduli, including four composite moduli. It verifies the bilinear support criterion and the exact TV constant on 295087 source states in 96 small finite-field fixtures, and the homogeneous encoding on 27200 toy-circuit vectors. For the scalar procedure it compares 152 gcd-split pencil computations with 69668 independently enumerated specialized ranks. The verifier uses naive exact determinants only on small matrices; the proof's polynomial-time bound uses elimination.
