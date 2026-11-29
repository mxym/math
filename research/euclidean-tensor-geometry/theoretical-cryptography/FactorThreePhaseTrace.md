# Two-rank cutoff for the normalized trace of three phase layers

Let \(D_1,D_2,D_3\) be diagonal \(n\)-qubit gates with entries specified by explicit **fixed-grade** polynomials modulo a fixed power of two, in the convention of [stable phase readout](FactorStableStabilizerSpanPhase.md). The individual diagonal layers need not be sparse, geometrically local, or Clifford. Let \(C_1,C_2,C_3\) be explicitly supplied phase-specified Clifford circuits on the same register. Suppose **at least two of the three Clifford matrices have full computational-basis support** (and thus every entry of those matrices has magnitude \(2^{-n/2}\)). Then
\[
               2^{-n}\operatorname{Tr}(C_3D_3C_2D_2C_1D_1)
\]
has a uniform deterministic additive FPTAS in the bit size of the description and \(1/\varepsilon\). The third Clifford can have arbitrary support and can be monomial. This is a normalized trace result (a restricted one-clean-qubit task), not a theorem about pure-state acceptance of the circuit, general DQC1, or \(\mathsf P\) versus \(\mathsf{BQP}\).

The proof gives two efficiently computable ranks \(s,r\) from the Clifford data and the bound
\[
                         |\tau|\le 2^{-\max(s,r)/2}.
\tag{1}
\]
The bound holds for **arbitrary** unit modulus diagonal layers, independent of degree. After it is used, both remaining branch counts are polynomial in \(1/\varepsilon\). The exponent from the initial path expansion is not treated as an innocuous prefactor.

## 1. Opening the two full-support transfers

By cyclic rotation put the two full-support Clifford transfer matrices between path variables \(x,y\) and \(y,z\), respectively. By the [phase-aware affine quadratic normal form](https://arxiv.org/abs/quant-ph/0304125), their normalized phases have invertible bilinear cross matrices over \(\mathbb F_2\), along with one-variable Clifford phases. To see the invertibility, a nonzero vector in the bilinear kernel would produce two rows equal up to phase, impossible for a unitary. Independent invertible linear changes of \(x,y,z\) make these cross terms \(x^\top y,y^\top z\), neither changing grades nor the desired sum. Absorb the one-variable factors into the diagonal phases \(e(A(x)),e(F(y)),e(B(z))\). Global phases are supplied and allowed in the output.

The remaining Clifford has a quadratic phase \(i^{Q(x,z)}\) on an affine support relation \(L\) between \(x,z\), and constant magnitude \(2^{-m/2}\), with \(0\le m\le n\). The quadratic is of the form constant plus linear modulo four plus doubled mixed degree-two terms; extend a phase supplied on affine coordinates by an affine left inverse. Both projections of \(L\) are surjective by row/column normalization. The relation can be written
\[
                z=Kx+d+B_0 a,\qquad a\in\mathbb F_2^m,
\tag{2}
\]
with \(B_0\) of column rank \(m\) and \(K\) invertible. Indeed the projection onto \(x\) has a kernel in \(z\) of dimension \(m\); the induced affine map of \(x\) to the quotient by this kernel is onto, and can be lifted to an invertible \(K\) by mapping its kernel bijectively onto \(\operatorname{im} B_0\). All of these choices are found by binary elimination. Full-support status and affine phase forms of the three Cliffords are computable by their standard tableaux (or by the normalized Clifford Choi stabilizer).

Write \(U_0=\operatorname{im} B_0\), and define normalized Fourier amplitudes
\[
  \widehat f(v)=2^{-n}\sum_y e(F(y))(-1)^{y^\top v},
                         \qquad \sum_v|\widehat f(v)|^2=1.
\]
These are the amplitudes of \(H^{\otimes n}|F\rangle\) for the unit flat phase vector \(|F\rangle\). Summing the middle path variable in the trace gives exactly
\[
 \tau=2^{-m/2}\sum_{a\in\mathbb F_2^m}\mathbb E_x
   e(A(x)+B(z))\,i^{Q(x,z)}\,\widehat f(x+z),
                         \qquad z=Kx+d+B_0a .
\tag{3}
\]
There are no phases from simultaneous changes of the summation coordinates outside those included here. In particular (3) has a sum over \(a\), not an unscaled average over both \(x,a\).

Let \(s\) be the rank of the map \(x\mapsto (I+K)x\bmod U_0\). This is invariant under the arbitrary lift choice \(K\). When \(x,a\) are independently uniform, \(x+z\) is uniform on an affine subspace of dimension \(m+s\), so
\[
       |\tau|\le 2^{m/2}
           (\mathbb E_{x,a}|\widehat f(x+z)|^2)^{1/2}\le 2^{-s/2}.
\tag{4}
\]
If the second cutoff is needed, partition the \(x\) values into \(2^s\) equal affine slices \(X_b\), on which \((I+K)x+d\bmod U_0\) is the fixed distinct coset \(v_b+U_0\). In a slice reparametrize \(a\) into \(t\) by setting \(x+z=v_b+B_0 t\), a bijection for every \(x\). Then \(z=x+v_b+B_0t\).

## 2. Converting the second rank into uniform decay

On the substituted variables the Clifford phase can be split as
\[
      i^{Q(x,x+v_b+B_0t)}
            =i^{q_{1,b}(x)}i^{q_{2,b}(t)}(-1)^{x^\top M t}
\tag{5}
\]
with the local functions quadratic modulo four and \(M\) binary. In particular \(M\) does not depend on \(b\): the binary polar bilinear form of a Clifford phase is invariant under affine translation, and the linear part of this pullback is fixed. Let \(\alpha_b\) be the unit phase vector on \(X_b\) whose conjugate phase gives \(e(A(x))i^{q_{1,b}(x)}\), and let \(\beta_b\) be the unit **full** flat phase vector whose phase at \(u\) is \(e(B(u+v_b))\). Define the raw Pauli family
\[
                 J(t)=Z^{Mt}X^{B_0t}.
\]
Its matrix element between \(\alpha_b\) and \(\beta_b\) equals \(2^{-s/2}\) times the conditional phase average over \(X_b\) in (3), after removing \(i^{q_{2,b}(t)}\). Indeed \(J(t)\) acts on output coordinate \(x\) by the sign \((-1)^{x^\top Mt}\) and the fixed shift \(x\mapsto x+B_0t\). Hence
\[
 \tau=2^{-s/2}\sum_b T_b,\qquad
 T_b=2^{-m/2}\sum_t i^{q_{2,b}(t)}\,\widehat f(v_b+B_0t)\,
                         \langle\alpha_b|J(t)|\beta_b\rangle.
\tag{6}
\]

The symplectic form on the \(m\)-dimensional image of \(t\mapsto(B_0t,Mt)\) has matrix \(B_0^\top M+M^\top B_0\). Put \(2r\) equal to its rank and \(c=m-2r\). Binary symplectic elimination pairs \(2r\) coordinates and gives \(c\) radical coordinates. Extend the resulting basis to a basis of the full Pauli space and use [the binary Clifford correspondence](https://arxiv.org/abs/quant-ph/0304125) to obtain a phase-aware Clifford \(V\). In explicit coordinates \((u,v)\in\mathbb F_2^{2r}\times\mathbb F_2^c\), an invertible linear reindexing of \(t\),
\[
            V J(t) V^\dagger
                = i^{q_0(t)}\,P_u\otimes Z^v\otimes I ,
\tag{7}
\]
with \(P_u=X^{u_X}Z^{u_Z}\) the ordered raw Pauli on \(r\) qubits. The remaining identity acts on \(n-r-c\) qubits. Importantly \(q_0\) is a Clifford quadratic, not an arbitrary sign function. To construct it, express \(J(t)\) as the product of \(m\) fixed Pauli generators raised to the linear bits of \(t\), including their pairwise commutation signs. Multiply the conjugated fixed generators in the same order and reorder to the raw \(X,Z\) convention. Each exponent contribution is a linear term modulo four or a doubled quadratic term; affine reindexing preserves this form. Using the raw, rather than canonically Hermitian, Paulis avoids a fictitious higher-grade phase.

For each \(b\), form the \(m\)-bit vector \(\gamma_b(u,j)\) by multiplying the amplitude vector \(\widehat f(v_b+B_0t)\) by phases \(i^{q_{2,b}(t)+q_0(t)}\), reindexing \(t\) into \((u,v)\), and taking the normalized Hadamard transform of the \(c\) coordinates \(v\). This is a subnormalized vector with \(\sum_b\|\gamma_b\|^2\le1\), because the cosets were disjoint. It is accessible as a **section of a supplied Clifford acting on \(|F\rangle\)**: first send the frequency coset to fixed values on \(n-m\) designated bits by a reversible affine map, implement the stated Clifford on the other \(m\) bits, and keep the fixed values. No division by the probability of this section occurs.

Write \(\alpha_{b,j},\beta_{b,j}\) for the subvectors of \(V\alpha_b,V\beta_b\) at output word \(j\) on the \(c\) radical coordinates; these are not separately normalized. Expanding \(Z^v\) in its coordinate eigenbasis in (7) gives
\[
 \begin{split}
 T_b&=\sum_j \langle\alpha_{b,j}|(G_{b,j}\otimes I)|\beta_{b,j}\rangle,\\
 G_{b,j}&=2^{-r}\sum_u\gamma_b(u,j)P_u .
 \end{split}
\tag{8}
\]
Indeed the \(v\)-transform gives an unnormalized factor \(2^{c/2}\) against the common prefactor \(2^{-m/2}=2^{-r-c/2}\). Orthogonality of the raw Paulis in Hilbert--Schmidt norm gives
\[
        \|G_{b,j}\|_{\rm op}\le \|G_{b,j}\|_F
                  =2^{-r/2}\|\gamma_b(\cdot,j)\|_2 .
\tag{9}
\]
By Cauchy--Schwarz, \(\sum_j\|\alpha_{b,j}\|\|\beta_{b,j}\|\le1\). Thus \(|T_b|\le 2^{-r/2}\|\gamma_b\|\), and \(\sum_b\|\gamma_b\|\le 2^{s/2}\) by the disjoint frequency norm. Together with (6) this gives the bound \(2^{-r/2}\), and (4) proves (1).

## 3. Deterministic heavy-block readout in the low-rank case

If either \(2^{-s/2}\) or \(2^{-r/2}\) is at most \(\varepsilon/4\), return zero. Otherwise the number \(2^s\) of slices and the number \(2^{2r}\) of Pauli labels inside a slice are polynomial in \(1/\varepsilon\). The radical size \(c\) can still be linear in \(n\), so enumerating \(j\) is not permitted.

We use the following elementary uniform-phase subroutines. A uniform expectation of a bounded-grade modular phase on an affine bit space has a deterministic additive FPTAS from [Viola's low-degree Boolean generator](https://www.cs.columbia.edu/~viola/papers/d.pdf). In detail, for modulus \(2^h\) fixed, each binary digit of the sum of bit monomials has Boolean degree at most the maximum input degree times \(2^{h-1}\), by Lucas' identity for \(\binom{x}{2^j}\bmod2\) and repeated monomials for coefficient multiplicities. Expand the complex character on these \(h\) digits into a fixed number of Boolean signs, or just evaluate the original character on the same generator. A linear restriction is handled by an affine parametrization. Factors of polynomially computable absolute value at most one can be restored after estimation.

1. A specified amplitude of a Clifford applied to a full flat phase vector is such an average: pull the basis bra back to a phase-specified stabilizer supported on an affine space \(Y\) of dimension \(k\). Its overlap is \(2^{(k-n)/2}\) times a uniform phase expectation on \(Y\). The prefactor is at most one.
2. A specified computational prefix probability of a Clifford applied to a full flat phase vector is also such an average. Expand the commuting prefix projector as the uniform sum of Pauli products with the specified signs. After pulling back the known Clifford, the paired amplitudes are evaluated at \(x\) and \(x+a(h)\), where \(h\) is the uniform projector selector and \(a(h)\) is affine. The Pauli phase is a fixed-grade polynomial in \(x,h\) (linear labels with pairwise signs). Thus the whole expression is one bounded-grade average over all \(x,h\). **A fixed set of other output bits may also be constrained**, simultaneously, by including them in the same projector.
3. The cross matrix element
\[
             L_{b,u,j}
            =\langle \alpha_b|V^\dagger(P_u\otimes |j\rangle\langle j|\otimes I)
                                           V|\beta_b\rangle
\]
is estimated by the same selector sum. Here \(x\) is uniform on \(X_b\); the shift of the ket stays within the full support of \(\beta_b\), so the correct overall factor is \(2^{-s/2}\le1\). Conjugating the fixed Pauli as well as the selector family introduces only the known constant and degree-two ordering signs. The cross phases \(A(x),B(x+a(h)+v_b)\) stay fixed grade on the combined affine coordinates, with no termwise inverse-probability conditioning.

To apply these to (8), set \(\eta=\varepsilon/[8(1+2^{s/2})]\) and \(\theta=\eta^2\). In each slice traverse the prefix tree of words \(j\) using amplitude-squared mass \(\sum_u |\gamma_b(u,j)|^2\). Its prefix mass is a Clifford probability including the fixed \(n-m\) section bits, so subroutine 2 estimates each relevant prefix to \(\theta/4\). Retain a prefix only if its estimate is at least \(\theta/2\). Any leaf with norm \(\|\gamma_b(\cdot,j)\|\ge\eta\) survives; every surviving prefix has true mass at least \(\theta/4\), so each depth has at most \(4/\theta\) of them. The absolute contribution of omitted leaves to \(T_b\) is at most \(\eta\), by (9) and the Cauchy--Schwarz bound.

For the polynomial list of surviving \(j\) and all \(u\), estimate \(\gamma_b(u,j)\) by subroutine 1 and \(L_{b,u,j}\) by subroutine 3. Use polynomially small additive error per entry, e.g. \(\eta/[16(1+\text{number of retained terms in this slice})]\). Both quantities have modulus at most one, and the factor \(2^{-r}\) in (8) is at most one. The product estimates and omission give additive error at most \(2\eta\) per slice. Equation (6) then gives total error at most \(2^{s/2}2\eta<\varepsilon\), leaving room for the polynomial-bit rounding of fixed-field factors. Every assumed phase and finite-field computation has polynomial bit size, and all moduli and degrees are fixed. For \(n=0\) the result is immediate.

## 4. Prior methods, limitations and exact checks

The general normalized trace problem in DQC1 is standard (e.g. [Shor--Jordan](https://arxiv.org/abs/0707.2831)); this theorem does not cover it. The symplectic decomposition itself is standard, and [Bravyi--Fattal--Gottesman](https://arxiv.org/abs/quant-ph/0504208) give the abstract GHZ/EPR decomposition for tripartite stabilizers. Here the two ranks and all scalar prefactors are obtained directly in the trace contraction. The product-basis separability discussion in [Mansell](https://arxiv.org/abs/2611.05046) is a different question; the theorem does not assume separability or classify all separable one-clean-qubit circuits. [Zhang--Zhang](https://doi.org/10.1103/PRXQuantum.6.010337) address pure-state shallow magic-depth simulation and do not give this normalized three-phase readout by their one-layer result. Full support in at least two transfers is used at the first unconditional Fourier transform. Dropping that hypothesis or increasing the number of alternating phase layers requires more than the present rank bounds.

Run normal Python 3:
~~~sh
python3 verify_three_phase_trace.py
~~~
The checker uses independent enumerations of source traces and explicit raw-Pauli sector projectors on small affine Clifford relations, including the cases where the third relation is not full. The normal replay checks 69 triangles (51 with a non-full third Clifford), 818 sector entries and 11 distinct rank pairs, including nine cases where both rank cutoffs are nonzero. The FPTAS and its uniform bit bounds do not rely on empirical tests.
