# Compact primitive scalar presentations for every cyclotomic codifferent

The canonical spherical noise in the standard dual Ring-LWE **forward** law can be generated using identical scalar circles, one integer matrix, and exact additive lifts of its prescribed finite grid labels, even at ramified moduli. The same matrix works for every width. The construction does not perform inference, change an unknown-label experiment in the reverse direction, or provide an oracle or a computational reduction for solving Ring-LWE.

## 1. Statements

Let \(M=2^b\prod_{p\ {\rm odd}}p^{a_p}\), \(K=\mathbb Q(\zeta_M)\), \(R=\mathbb Z[\zeta_M]\), and \(L=R^\vee\) in the full canonical Euclidean metric (both complex conjugate embeddings counted). Include \(K=\mathbb Q\) when \(M=1\) or \(2\). Define
\[
 P_0=\prod_{p\ {\rm odd},\,p\mid M}p,\quad
 r=2^{\max(0,b-1)}\prod_{p\mid P_0}p^{a_p-1},\quad
 C=rP_0,\quad n=r\prod_{p\mid P_0}(p-1).
\]
Thus \(C=M\) for odd \(M\) and \(C=M/2\) for even \(M\). A scalar presentation is a linear torus homomorphism \(\mathbb R^m/\mathbb Z^m\to K_{\mathbb R}/L\) whose linear lift sends a spherical Gaussian of width \(s\) to one of width \(g s\) modulo the target lattice, for \(g>0\). Its grid condition at modulus \(q\ge2\) is surjectivity from the source \(q\)-torsion onto the target \(q\)-torsion. A factor is **primitive** if its columns generate \(L\) integrally, so it has the grid condition simultaneously for every \(q\).

**Theorem.**

1. The possible squared gains, even before any grid condition, are exactly \(k/r\) for positive integers \(k\). Each of these gains admits a primitive presentation.
2. At the least gain \(1/r\) in squared units, there is a primitive presentation with at most \(r(2P_0-1)\) scalar coordinates. A \(C\)-coordinate presentation works if \(\gcd(q,P_0)=1\); its exact cokernel on integral lattices is
   \[
      \bigoplus_{p\mid P_0}(\mathbb Z/p)^{\,n(p-3)/(2(p-1))}.
   \]
   For an odd prime conductor \(p\) and \(p\mid q\), this gives an unconditional \(2p-1\) upper bound at same width, within two columns of the \(2p-3\) lower bound. It improves the earlier \(O(p\log p)\) unconditional construction without a Hadamard hypothesis.
3. At **same numerical width** \(g=1\), every \(M\) has a primitive presentation with at most \(3C+3\) scalar coordinates (at most \(2C-1\) if \(r=1\)). If \(\gcd(q,C)=1\), at most \(C+3\) suffice, and at most \(C\) if \(r=1\). The universal bound is \(O(n\log\log(n+3))\). For a pure dyadic field of degree \(n\ge2\), the exact same-width minimum is \(n\) for odd \(q\) and \(2n\) for even \(q\).
4. A necessary lower bound for any presentation of squared gain \(k/r\) with a prescribed prime divisor \(p\mid q\) is
   \[
     m\ \ge\
       \begin{cases}
          2n,&p\mid k,\\
          2n-n/(p-1),&p\nmid k,\ p\mid P_0,\\
          n,&p\nmid kP_0.
       \end{cases}                                                     \tag{1}
   \]
   Independently, if \(P_0>1\) and \(k\) is odd, \(m=n\) is impossible. If \(m=n+1\) in this case, a necessary condition is that \(kP_0\) have a divisor \(h\ge n+1\) with \(h\equiv n+1\bmod 8\).

All constructions at the minimum or same numerical width take deterministic polynomial bit time in \(n,\log q\). An arbitrary binary \(k\) can use an \(O(C(1+\log k))\)-coordinate construction, also polynomial bit time in \(\log k\). The integer calculation does not require factoring \(q\). One obtains both an algebraic torus map and an additive right inverse on any grid covered by it.

## 2. Integral trace coordinates and gain quantization

In an odd prime field, let \(H_p=\mathbf1^\perp\subset\mathbb R^p\) and \(A_{p-1}=H_p\cap\mathbb Z^p\). The map
\[
       (a_j)\ \longmapsto\ p^{-1}\sum_{j=0}^{p-1}a_j\zeta_p^j
\]
identifies \(A_{p-1}\) with its codifferent and multiplies all lengths by \(p^{-1/2}\). Indeed the trace against \(\zeta_p^i\) in the Euclidean metric is \(a_i\), since the trace matrix on all \(p\) roots is \(p I-J_p\). Keeping \(i<p-1\) gives every vector of integral dual coordinates, as the last coordinate is minus their sum. The entire orthogonal trace structure at an odd prime power \(p^a\) is \(p^{a-1}\) copies of this prime-field structure, with an extra factor \(p^{-(a-1)/2}\) on the codifferent: group the power basis in residue classes modulo \(p^{a-1}\), and use the complete relative root orbit to compute the orthogonal trace. In the power-of-two factor the codifferent has \(\max(1,2^{b-1})\) orthogonal directions of length \(1/\sqrt{\max(1,2^{b-1})}\).

Distinct prime-power factors have coprime discriminants. Their integer bases tensor to an integer basis of \(R\), and the traced inner product tensors because the embeddings are the product. Equivalently one can take products of powers of the prime-power roots: they span exactly the integer ring, since the original \(\zeta_M\) is a product of their powers, and the number of monomials is \(\varphi(M)\). In the product basis the Euclidean Gram of \(R\) is
\[
         G_R=r I_r\otimes\bigotimes_{p\mid P_0}(pI_{p-1}-J_{p-1}).            \tag{2}
\]
Put \(H=\bigotimes_p H_p\subset\mathbb R^{P_0}\) and \(D=\bigotimes_p A_{p-1}\subset\mathbb Z^{P_0}\), with the empty factors equal to \(\mathbb R\) and \(\mathbb Z\) respectively. There is an explicit rational identification \(\Phi:D^{\oplus r}\to L\) obtained by tensoring the above trace maps, with norm-square scale \(1/C\). The embedded group \(D\) is precisely the integral arrays with every axial line sum zero. For example \(\mathbb Z^p=A_{p-1}\oplus\mathbb Z e_{p-1}\) as additive groups, so the intersection of all axial-sum kernels is the tensor \(D\). In particular its reductions inject into the ambient coordinate space at every prime. Dropping the last coordinate in each axis along with these linear sum constraints gives the trace-dual coordinates of \(\Phi\).

The Euclidean dual of \(R\) is its trace codifferent since \(R\) is closed under conjugation. The columns of a linear torus map into \(K_{\mathbb R}/L\) must lie in \(L\). Let \(B\) denote their integer matrix in the basis of \(L\) dual to (2). Its wrapped Gaussian law determines its full quadratic form: equality of Fourier coefficients along a dual basis and pairwise sums of these frequencies gives all entries, since the coefficients are positive exponential values at a positive width. Therefore the gain condition is \(BB^t=g^2G_R\). The gcd of entries of \(G_R/r\) is one: select an off-diagonal in each odd-prime factor, or the single entry one when the product is empty. Hence \(r g^2\) is a positive integer. In the redundant Euclidean coordinate chart an equivalent factor equation on each block is \(C g^2\Pi_H=kP_0\Pi_H\). Equation (2) relates the rank of this factor to arithmetic on the finite grid; Euclidean full rank alone does not imply any prescribed finite grid lift.

## 3. Two tensor frames with the same parity and complementary defects

For an odd prime \(p\), write \(D_p(i,j)=\chi_p(i-j)\), indexed by \(\mathbb F_p\), where \(\chi_p(0)=0\). The usual Jacobsthal identity is
\[
         D_pD_p^t=pI_p-J_p=p\Pi_{H_p}.
\]
For completeness the row sums are zero, squared row lengths \(p-1\), and distinct rows have inner product \(-1\). The latter follows by counting \(y^2=x(x-1)\): the invertible change to \((2x-1-2y)(2x-1+2y)=1\) gives exactly \(p-1\) solutions, so the associated character sum is \(-1\). Thus all columns are integral zero-sum vectors. The image contains \(pA_{p-1}\), since \(D_pD_p^t\) acts by \(p\) on \(A_{p-1}\). It is full modulo every other prime.

Let \(\iota_p\) permute the indices by \(x\mapsto x^{-1}\) on the units and \(0\mapsto0\), and put \(E_p=\iota_p D_p\iota_p^t\). Its Gram is the same, and
\[
                E_p\equiv D_p\pmod 2                              \tag{3}
\]
because each has zero diagonal and odd off-diagonal. Crucially, the original and inverted images jointly span \(A_{p-1}/pA_{p-1}\). To see this put \(d=(p-1)/2\). Reducing \(D_p\) modulo \(p\), its columns are the evaluation vectors of \((X-j)^d\) for \(j\in\mathbb F_p\). All binomial coefficients at this degree are nonzero and the Vandermonde rank is \(d+1\), so they span the evaluation space \(V_d\) of all polynomials of degree at most \(d\). Under the usual dot product on \(\mathbb F_p^p\), \(V_d^\perp=V_{d-1}\), since the sum of every monomial of degree at most \(p-2\) over the full field vanishes (including degree zero), and the dimensions add to \(p\). Inversion sends evaluation of \(X^j\), for \(1\le j\le d-1\), into evaluation of \(X^{p-1-j}\), including at zero. These exponents are distinct from \(1,\ldots,d-1\). Evaluation of the monomials of degrees \(0,\ldots,p-1\) is a basis, so \(V_{d-1}\cap\iota_p V_{d-1}\) consists just of constants. Taking orthogonal complements gives the whole zero-sum hyperplane as the sum of the two images. This proves the complementarity, not just a density assertion.

Form \(D^0=\bigotimes_{p\mid P_0}D_p\), \(D^1=\bigotimes_{p\mid P_0}E_p\); if there are no odd factors each is \((1)\). These have common Gram \(P_0\Pi_H\) and coincident entry parity. The compact \(D^0\) has image containing \(P_0D\). Modulo a prime \(p\mid P_0\), all other tensor factors are already onto on their corresponding reduced lattice, so the two images are the tensor of the full other space with the two complementary \(p\)-factor subspaces. This proves they jointly span every prime reduction of \(D\). It also gives the displayed cokernel for the \(r\)-block \(D^0\): the first frame's codimension at \(p\) in each \(p\)-factor is \((p-3)/2\) and the cokernel is killed by squarefree \(P_0\).

Now use **one** joint repair for all primes:
\[
       T_0=\left[\ \frac{D^0+D^1}{2}\quad \frac{D^0-D^1}{2}\ \right].         \tag{4}
\]
It is integral by the parity identity, and its Gram is the average of the two equal Grams, namely \(P_0\Pi_H\), without a width penalty. Its integral span includes the columns of both original frames by sums and differences; hence its span is all of \(D\). The difference column of the all-zero index vanishes: at every odd prime the column at \(j=0\) is fixed by inversion because \(\chi_p(x^{-1})=\chi_p(x)\) away from zero. For the empty-factor case the difference column is also zero. Dropping this column, and placing \(r\) repaired blocks on a diagonal, uses at most \(r(2P_0-1)\) columns. No accumulation of separate repair factors of two for different ramified primes occurs. The construction is not required to respect multiplication by the roots.

## 4. Integer scaling and the finite-grid lower bounds

Place \(r\) compact blocks \(D^0\) on a diagonal, or use the repaired blocks in (4). A factor's Gram can be multiplied by a nonnegative integer \(u\) by adding at most three zero source columns to make the source dimension divisible by four and right-multiplying successive four-column blocks by the integer quaternion matrix of a four-square representation of \(u\). It satisfies \(QQ^t=uI_4\). For \(u>0\) the square operation is invertible modulo every prime not dividing \(u\). At the precise target squared gain \(k/r\), keep the primitive block matrix for \(k=1\) and append a compact block matrix scaled in Gram by \(k-1\) if \(k>1\). This gives the universal primitive size \(r(2P_0-1)+C+3\le3C+3\) when four-square integers are computed. In parallel the compact matrix scaled directly by \(k\) has at most \(C+3\) columns and is onto modulo every \(q\) coprime to \(kP_0\). When \(k=1\) no padding is needed.

For the same-width choice \(k=r\), the scaling integer is at most \(n\). Searching two sums of two squares and matching their complementary values is deterministic polynomial in \(n\). For an arbitrary \(k\) with a long binary expansion do not assume strong deterministic polynomial-time four-square arithmetic in \(\log k\). Instead express \(k-1\) by its base-four digits and write it as the sum of at most three copies of each \(2^{2j}\). Append that many compact factors with columns multiplied by \(2^j\); their Grams add exactly and the unscaled repaired part keeps primitivity. The compact bound \(O(C(1+\log k))\) and polynomial bit complexity follow. Conductor factorization itself can be obtained by trial division in polynomial \(n\), since \(M\le2\varphi(M)^2\): all factors of \(\varphi(M)^2/M\) are at least one except perhaps a single \(1/2\) from the two-part. The sharper size estimate \(C/n=O(\log\log(n+3))\) follows from [Rosser–Schoenfeld, Theorem 15](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) and \(M\le2n^2\).

For a \(q\)-grid lift the integer dual-coordinate matrix \(B\) must have full row rank \(n\) modulo every \(p\mid q\). Let \(W\) be its row span there. The restricted dot product has rank \(\operatorname{rank}(BB^t\bmod p)\), so \(n-\operatorname{rank}(BB^t\bmod p)=\dim(W\cap W^\perp)\le m-n\). This dimension argument is valid also in characteristic two. By (2), if \(p\mid k\) the Gram is zero modulo \(p\), and if \(p\nmid k\) but \(p\mid P_0\) exactly one factor has rank one rather than \(p-1\). Otherwise the Gram is invertible. This proves (1).

For \(P_0>1\) every vector in each redundant lattice block has coordinate sum zero and hence even squared length. If \(m=n\), the redundant Gram equation forces each column to have squared length \(kP_0\). This is impossible for odd \(k\). If \(m=n+1\), let \(u\) be the primitive integer kernel vector of the redundant matrix and \(h=u^tu\). Its column Gram is \(kP_0(I-uu^t/h)\). Integrality and the gcd-one property of all the products \(u_i u_j\) give \(h\mid kP_0\). The even lengths now force every coordinate \(u_i\) to be odd; consequently \(h\ge n+1\) and \(h\equiv n+1\bmod8\). For example the minimal gain for \(M=15\) cannot be obtained with \(n+1=9\) coordinates even without a grid constraint. These obstructions do not classify the minimum number of columns for general \(M,q\).

For pure dyadic fields, \(P_0=1\) and \(r=n\). At gain one the integer equation is \(BB^t=nI_n\). For \(n\ge4\), the quaternion construction supplies a square factor and its determinant is a power of two, giving the odd-\(q\) minimum. For even \(q\), (1) requires \(2n\) coordinates; append a square quaternion factor of \((n-1)I_n\) to \(I_n\) to attain equality primitively. For \(n=2\) use the ordinary \(2\times2\) Hadamard matrix and \([I_2,I_2]\) respectively. If \(n=1\), at same width the one-coordinate identity works for all moduli.

## 5. Lifts and finite precision in the known forward law

A prescribed target grid label \(z/q\) in the trace-dual coordinates of \(L\) has a lift \(x/q\) by solving \(Bx\equiv z\bmod q\). Hermite or Smith normal form on \([B\ \ qI_n]\) constructs such lifts, even if no factorization of \(q\) is known. For example, an integer right inverse to this augmented matrix exists after grid surjectivity; its source part gives a fixed additive section modulo \(q\). The actual map uses just integer coefficient operations and one supplied width for the scalar noise. With independent scalar Gaussians of width \(s\) at that lift, its output is precisely the canonical forward Gaussian with center \(z/q\) and width \(gs\) on the target torus. The same map sends source Haar to Haar, since it is onto as a real torus map. These conclusions extend to any jointly supplied list of centers or generating law by conditioning; this is not a claim about lifting unknown mean labels from samples or preserving Ring-LWE multiplication on a source presentation.

For an explicit bit statement let the positive squared scalar width be supplied rationally, and round the **target** trace-dual torus coordinates to a \(2^{-B_0}\) grid. The rounded law can be sampled to TV \(2^{-T}\) with polynomial dependence on all binary input lengths and \(B_0+T\). Indeed, the \(j\)-th target coordinate has Gaussian width \(gs\sqrt{(G_R)_{jj}}=gs\sqrt n\ge s\), even after translating the mean. Its circle density is bounded by \(O(1+1/s)\) from elementary wrapped scalar Gaussian summation. If the input noise vector has error at most \(\delta\) per coordinate, the error in the \(j\)-th output coordinate is at most \(\|B_{j,*}\|_1\delta\) in the circle metric. The union probability of a rounding change is at most a constant times
\[
            2^{B_0}\delta(1+1/s)\sum_j\|B_{j,*}\|_1 .
\]
Thus polynomially many absolute bits of scalar Gaussian precision suffice uniformly in all centers and positive widths encoded this way. One implementation couples a dyadic uniform random fraction to the real uniform variable by sharing its digits, truncates a standard scalar Gaussian to a polynomial cutoff with an exponentially small tail, and bisects its distribution function there to the required precision. On the truncated interval the density lower bound is \(e^{-{\rm poly}}\); evaluation of the scalar Gaussian integral to polynomial bits can use its convergent exponential power series on that bounded interval. Both the necessary random bits and truncation bit lengths are polynomial. The real-to-finite comparison is made **after** a common target rounding. No TV assertion equates a finite-bit output to an unrounded continuous distribution.

The tight frame for the cyclotomic roots and generation of canonical noise by sampling independent scalar coefficients in a larger polynomial space are known: [Ducas–Durmus, §§4–5, Theorems 3–5](https://eprint.iacr.org/2012/235.pdf), and [Chien–Flynn–Waldron, §6](https://www.math.auckland.ac.nz/~waldron/Preprints/Rational-frames/1-s2.0-S0024379515001275-main.pdf). In particular Ducas–Durmus use a polynomial quotient and a scaled width, not a claim about the primitive factor equation at gain one in the fixed unit-circle normalization. Integral Gram roots that span the lattice are an established tool with different discrete-Gaussian width hypotheses in [Ducas–Galbraith–Prest–Yu, Theorem 3 and §4](https://tprest.github.io/pdf/pub/integral-matrix-gram-root.pdf). The [earlier single-prime note](https://github.com/mxym/math/blob/6d2b1f4f90aeeb6e9ee9c5c885e45f02955d304f/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-prime-codifferent-scalar-frame.md) proves the Paley size and its unavoidable defect at the minimum column count, and uses star columns or an \(O(p\log p)\) repair. Our key addition is complementarity under inversion and parity-preserving half sums, applied once globally to all prime factors; the exact optimal gain spectrum and the universal small primitive same-width presentation then follow. This is a known-law construction on the specified codifferent, not arbitrary fractional-ideal sampling or an alteration of the worst-case hardness proof. The accompanying exact finite verifier checks the arithmetic identities and ranks on synthetic conductors only.
