# Compile conditional Gaussian signs through short-width phase updates

Consider a bounded-degree Boolean phase \(q(z,x)\) which is quadratic in its data word \(x\) for each public word \(z\). Suppose flipping each public bit changes the phase through a verified constant number of low-degree linear readouts of \(x\). The signs of its conditional Gaussian sums can then be compiled into a bounded-degree polynomial under suitable low-degree linear-algebra certificates. In the nondegenerate case only the preimages of the local readouts are needed, not a full inverse or a symplectic basis. A bounded-corank extension treats zero Gaussian sums and variable ranks. In both cases signed averaging is done at the **physical** factor after the Gauss normalization, not at raw phase accuracy.

This theorem does not give a universal BQP chart, and it does not assume the signs of the local updates add independently. Sign differences are reconstructed by an exact signed Fourier quotient.

## 1. Nondegenerate forms: infer the sign bit from local Fourier shifts

Let \(B(z)\) be the polar matrix of the data quadratic \(q_z(x)\), and let
\[
           g(z)=\mathbb E_x(-1)^{q_z(x)}.
\]
Suppose first \(B(z)\) is everywhere nonsingular, so \(|g(z)|=2^{-n/2}\) on \(n\) data bits. For each public coordinate \(i\), have a verified identity
\[
 q_{z+e_i}(x)+q_z(x)=h_i(z,L_i(z)x),                            \tag{1}
\]
where \(L_i\) has at most a fixed \(k\) rows, all data are explicit bounded-degree ANFs, and \(h_i\) is quadratic in its short word. Zero or dependent readouts are allowed. For example, if the row span of all coefficient matrices of the update polar has fixed dimension \(k_0\), choose a constant basis of it. The quadratic part of the update factors through these \(k_0\) rows up to an affine function. To see this, pick a linear section of the rows, evaluate the update on that section, subtract the resulting pullback, and check the polar cancels. Any remaining parameter-dependent linear function takes only one additional readout. In particular, an affine pencil with one rank-bounded quadratic perturbation per public bit has the required kind of representation.

For every \(i\), look for a bounded-degree polynomial matrix \(C_i(z)\) solving
\[
                         B(z)C_i(z)=L_i(z)^\mathsf T .             \tag{2}
\]
This is linear coefficient algebra for a prescribed degree, as in [physical polynomial sections](FactorPhysicalPolynomialSections.md), and only asks for the readout preimages. If full rank is not known beforehand, it can also be proved by these local witnesses: check \(B(0)\) nonsingular and, for the polar \(D_i(z)\) of \(h_i\) in its short word, check
\[
                 \det(I+D_i(z)L_i(z)C_i(z))=1
\]
as an ANF identity. The matrix determinant lemma gives exactly the ratio of polar determinants across a flip from a nonsingular point, using \(B(z+e_i)=B(z)+L_i^\mathsf T D_i L_i\). Thus nonsingularity propagates on the whole public cube. The scalar determinant has fixed matrix order, so no full variable determinant is required.

For each short Fourier index \(\alpha\), translate \(x\) by \(C_i(z)\alpha\) in the Gaussian average. The standard quadratic Walsh shift gives
\[
 \mathbb E_x(-1)^{q_z(x)+\alpha\cdot L_i x}
             =g(z)(-1)^{q_z(C_i\alpha)+q_z(0)}.
\]
Expanding the multiplier \((-1)^{h_i}\) over its short word \(b\) then yields the exact ratio
\[
 \frac{g(z+e_i)}{g(z)}
   =2^{-k_i}\sum_{\alpha,b\in\mathbb F_2^{k_i}}
       (-1)^{h_i(z,b)+\alpha\cdot b+q_z(C_i(z)\alpha)+q_z(0)},
       \qquad k_i=\operatorname{rows}(L_i).
 \tag{3}
\]
The ratio equals \(+1\) or \(-1\). Each displayed exponent is a bounded-degree Boolean polynomial in \(z\), even when \(x\) originally has large dimension. The predicate that the right side is negative is therefore a bounded-degree Boolean polynomial: add the counts of positive and negative terms separately with a fixed-size binary adder and compare them. Equivalently it is the composition of a fixed finite Boolean truth table with the displayed exponent polynomials. The number of terms depends on \(k\), not on \(n\) or the number of public bits.

Let \(S(z)\) be the bit that \(g(z)<0\). Equation (3) compiles \(\Delta_i S\) for every \(i\). For a nonempty monomial \(A\) choose its smallest \(i\); its coefficient in \(S\) is the coefficient of \(A\setminus\{i\}\) in this \(\Delta_i S\). This follows by differentiating square-free monomials in the \(i\)th coordinate. The one remaining constant bit \(S(0)\) comes from an ordinary exact Gaussian evaluation. Thus \(S\) has bounded degree and is found in polynomial bit time for the fixed widths and degrees. We did not use an independent update approximation or sum errors along exponentially many public flags.

## 2. Moving radical, zero Gauss means, and a fixed corank bound

Suppose instead a bounded-degree inner inverse \(G\) of \(B\) is found, with \(B G B=B\) by the [linear inner-inverse test](FactorMovingRankPhysicalFibres.md). Let \(E=I+G B\), the projector onto the radical. Give bounded-degree \(U,W\) with a fixed number \(c\) of columns of \(U\), such that
\[
                         B U=0,\qquad U W=E .
\]
These are explicit ANF identities, and ensure that the columns of \(U\) span the radical even when its dimension varies. The corank is at most \(c\). We do not assert that these further certificates exist merely because an inner inverse exists.

Write \(\ell(z)x=q_z(E x)+q_z(0)\), a linear function of \(x\), since \(E x\) is in the radical and the quadratic refinement is linear there after its constant is removed. Its coefficients are obtained by evaluating at the columns \(E e_j\). The repaired phase \(\widetilde q_z(x)=q_z(x)+\ell(z)x\) has trivial radical character, so its mean has nonzero magnitude \(2^{-\operatorname{rank}(B(z))/2}\). The original mean is zero unless all \(q_z(U_j)+q_z(0)\) vanish. When they all vanish, \(\ell=0\) and the two phases coincide. Thus it is sufficient to compile the sign of the repaired mean and retain a separate validity indicator; no division by a zero original mean is involved.

Each update of the repaired phase has at most one extra linear readout, for the difference of \(\ell\) at the two public words. In (3) with repaired phases, the term indexed by \(\alpha\) in the short Fourier expansion is zero unless \(\beta=L_i^\mathsf T\alpha\) annihilates the radical, equivalently \(U^\mathsf T\beta=0\). If valid, use shift \(G\beta\), since \(B G\beta=\beta\) on the image of \(B\). There are only \(c\) membership bits to check, not a hidden high-degree conjunction of \(n\) conditions. The resulting signed ratio is always nonzero because both repaired means are nonzero; its magnitude need not be one. Testing only its sign by positive and negative term counts remains exact. Consequently the same derivative reconstruction yields a bounded-degree bit for the repaired sign. Validity for the original mean is also bounded degree from the \(c\) radical evaluations.

Finally \(\operatorname{rank}E=\operatorname{rank}(WU)\). Indeed \(E U=U\) and \(U W\) is the identity on \(\operatorname{im}U\), so \(W\) injects that image into the fixed \(c\)-dimensional space, with image \(\operatorname{im}WU\). The rank of this small Boolean matrix, and hence the rank class of \(B\), is a fixed truth table of its entries, giving bounded-degree indicators. Thus the original \(g(z)\) is represented exactly as a bounded-degree sign bit, a bounded-degree zero indicator, and one of a fixed number of factors \(2^{-\operatorname{rank}B/2}\). The nonsingular case is the special case with no validity or rank variation.

If the physical quantity is \(\Gamma\mathbb E_z g(z)\), its quantifiable scale is \(|\Gamma|2^{-r_{\min}/2}\) for a certified minimum even rank \(r_{\min}\). The residual rank-class weights sum to less than two. At polynomial numerical scale, apply [Viola's fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/) to the bounded-degree signs with their validity and rank conditions. These joint conditions can be tested directly on each seed, bounding the error by their Fourier-character identity without enumerating the characters. This gives deterministic physical additive approximation, not an assumption that constant raw precision survives a large \(\Gamma\).

## 3. Physical checks at the genuine Hadamard scale

For an even number \(m=2d\) of data wires, choose
\[
              A(z)=I+\sum_{i=1}^d z_i e_i e_{d+i}^\mathsf T .
\]
It is its own inverse, with independent controlled CNOTs from the second half into the first; its transpose is just as easy. Consider four layers of Hadamards on the data, with exposed control bits unchanged by them. For the internal data paths \(x,y,w\), apply the controlled binary maps before the second and third Hadamards so the two intermediate sign kernels are \(x^\mathsf T A y\) and \(w^\mathsf T A y\), respectively. For example the first map on \(x\) is \(A^\mathsf T\) and the second on \(y\) is \(A\). Add diagonal linear phases \(a\cdot x,b\cdot y,a\cdot w\) at the corresponding paths. A Hadamard layer on the control bits prepares their uniform superposition and a final one returns against the initial state.

Writing \(v=x+w\) and summing the dummy yields the literal physical expression
\[
              2^m\mathbb E_{z,v,y}
                    (-1)^{v^\mathsf T A(z)y+a\cdot v+b\cdot y}.
\]
For the real output check, let \(a\) be all ones in the second half, and \(b\) be \(t\) on the first half, zero on the second, with a separate uniform control \(t\). The paid Gauss sign is \((-1)^{t\sum_i z_i}\) as follows either by the theorem or by averaging \(v\) and solving \(Ay=a\). With no \(b\)-phase the amplitude is 1; with this \(b\) it is \(1/2\), and the all-zero probabilities are 1 and \(1/4\). The written polar changes with every \(z_i\), the update widths are at most two, and the actual factor \(2^m\) is entirely paid. These are explicit Clifford+CCZ circuits since the controlled CNOTs are Toffoli gates. This example is also easy by its polarized algebra; it verifies normalization, not general hardness.

A separate two-data-wire return gadget checks truly vanishing sectors. With exposed bits \(t,\eta\), its physical kernel (including the middle Hadamards) is
\[
     a\cdot b+t(a_1a_2+b_1b_2+\vartheta)+\eta a_1,
\]
and its actual factor is 2. For \(t=0\) both \(\eta\) sectors give amplitude \(1/2\); for \(t=1,\eta=1\) the radical character makes the mean zero; for \(t=1,\eta=0\) amplitude is \((-1)^\vartheta\). Thus the full amplitudes are \(1/2\) and 0, and four independent OR-return trials give probabilities at least \(175/256\) and 0. Tensoring this check with arbitrarily many of the full-rank data pairs from the preceding gadget preserves fixed total corank and the physical calculation (choose their \(b=0\)). The independent algebraic replay also applies a rank-one controlled shear to move the radical while preserving the certified zero/nonzero character calculation.

## Replay and limits

Run `python3 verify_factor_conditional_gaussian_signs.py` in normal mode. It obtains the sign ANFs by symbolic ratios and derivatives, verifies the small determinant propagation identities, checks the literal four-Hadamard sum, and independently verifies moving radical, variable-rank, zero and nonzero Gaussian fibres as well as the actual two-wire return. The underlying Walsh translation and quadratic refinement are the classical finite-field facts; see [Carlet's Boolean-function treatment](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf). The constructive conclusion here concerns the bounded data of local perturbations and preimages and an exact physical scale. It has not been verified for the full deep echo constructions, and there is no claim of such certificates for arbitrary BQP.
