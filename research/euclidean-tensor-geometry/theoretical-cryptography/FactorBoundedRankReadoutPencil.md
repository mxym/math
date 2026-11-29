# Exact aggregation of a bounded-rank Clifford readout pencil

A deterministic **summation and discovery** procedure for an exponentially indexed family of individually exact Clifford overlaps. It applies after the [unbiased mixed-projector reduction](FactorMagicProjectionFusion.md) or to the [commuting dilation](FactorOrderedPauliCommutingDilation.md) with an unbiased terminal Pauli check group. The hypothesis is a bound on a symmetric affine matrix pencil, not a bound on the number of check generators. It can recover the complete nonzero spectrum without visiting that exponential index set.

## Statement

After an explicit Clifford coordinate change, let \(V\) be a commuting layer of rotations about \(X^{a_j}\) with angles \(t_j\pi/8\), where \(t_j\in\mathbb Z\). The input is a supplied stabilizer state. Let \(H\) be a signed commuting Pauli check group of rank \(d\), and \(h(b)\) its product with selector \(b\in\mathbb F_2^d\). Assume the state after \(V\) gives probability \(2^{-d}\) to every syndrome of \(H\). Let \(O\) be a Pauli output. If \(O\) anticommutes with \(H\), each conditional expectation is zero; otherwise write
\[
 g(b)=\langle V^\dagger O h(b) V\rangle .
\]
The conditional readout for the all-positive syndrome is \(\sum_b g(b)\). Define the affine symmetric pencil \(K(b)\) in the intrinsic X-basis coordinates of the input support as below. Coefficients with incompatible support shifts are zero and can be filtered by a linear system before forming the pencil.

If every member of the resulting pencil has rank at most \(k\), the exact sum and the complete nonzero support with its coefficient values are recoverable in
\[
 2^{O(k^2)}\operatorname{poly}(N)
\]
deterministic **bit time**. The support has at most \(2^k\) elements, but there is no assumption that their indices are known. There is no bound on \(d\) in terms of \(k\). The actual chart dimension used is an explicit computable number \(c\le\min(n,4k^2)\), and the independent procedure for summing requires no promise-checking oracle for the global rank bound. Exact collection thus remains polynomial at \(k=O(\sqrt{\log N})\). The sum is at the true conditional readout scale; no tiny Born probability is estimated by sampling.

## 1. Pauli overlap and the intrinsic pencil

First take input \(|0^n\rangle\) and write
\[
 O h(b)=i^{\kappa(b)}X^{p(b)}Z^{z(b)},\qquad
 f_j(y)=a_j\cdot y,\qquad \ell_j(b)=a_j\cdot z(b).
\]
The two masks are affine binary functions of \(b\), and \(\kappa(b)\) modulo four is a linear phase plus twice a binary quadratic, including a constant from \(O\). This follows by multiplying the signed Pauli generators in the given order. In the X basis, \(X^p Z^z\) maps \(y\) to \(y+z\) with sign \((-1)^{p\cdot(y+z)}\). The two commuting-layer phases subtract, giving
\[
 g(b)=2^{-n}\sum_{y\in\mathbb F_2^n}\zeta_8^{F(b,y)},
 \qquad \zeta_8=e^{i\pi/4},
\]
\[
 F(b,y)=2\kappa(b)+4p(b)\cdot(y+z(b))
             +\sum_j t_j\,\ell_j(b)(-1)^{f_j(y)}\pmod8 .
\]
All dot products inside signs use binary arithmetic; parity bits in the last sum are lifted to integers. Set
\[
 K(b)=\sum_j (t_j\bmod2)\ell_j(b)\,a_j a_j^T\quad\text{over }\mathbb F_2.
\]

For a general stabilizer input in this basis, its support is an affine subspace \(y_*+L\mathbb F_2^n\) (now \(n\) denotes its intrinsic dimension) with constant amplitude modulus and relative phase \(i^{q(y)}\), with \(q\) a known Clifford quadratic in support coordinates. If \(z(b)\) does not belong to \(\operatorname{im} L\), support sets do not meet, so \(g(b)=0\); imposing membership is affine linear. In the remaining indices express the shift uniquely in intrinsic coordinates, replace each axis mask by \(L^Ta_j\), and absorb the fixed sign at \(y_*\) into \(t_j\). There is an extra summand \(2(q(y)-q(y+z(b)))\) in the displayed phase, and the Pauli phase is computed in the actual affine support. Both modifications are Clifford terms: their change along a support shift \(w\) is \(4\) times an affine linear function of \(b\) for fixed \(w\), and their phase at fixed \(y\) is a Clifford quadratic in \(b\). They do not change the pencil \(K(b)\). The same formulas below therefore apply after this effective affine-coordinate reduction. A simultaneous diagonalizing Clifford and the phase-aware stabilizer affine description of the input are both obtained by ordinary binary elimination.

For each individual \(b\), put \(q_b(y)=(F(b,y)-F(b,0))/2\pmod4\). The polar identity is
\[
 q_b(y+w)-q_b(y)-q_b(w)=2y^T K(b)w .
\]
It follows directly from the second differences of the lifted signs. Averaging in the squared modulus leaves only \(w\in\ker K(b)\); on this kernel \(i^{q_b(w)}\) is an ordinary additive character. Thus \(|g(b)|^2\) is either zero or \(2^{-\operatorname{rank}K(b)}\). If \(O\) commutes with \(H\), the selected normalized expectation for syndrome \(u\) is \(\sum_b(-1)^{u\cdot b}g(b)\) and has absolute value at most one. Parseval shows \(\sum_b|g(b)|^2\le1\). Under the rank promise, there can be at most \(2^k\) nonzero coefficients. The remaining issue is finding them, not bounding their count.

## 2. Greedy common isotropic subspace with small codimension

Let \(\mathcal K\) be the linear span of the affine pencil, generated by its constant term and its linear direction matrices. Every matrix in \(\mathcal K\) has rank at most \(2k\): an affine member has rank at most \(k\), and a matrix in the homogeneous direction space is a difference of two affine members.

Start with \(W\) the whole vector space. As long as a basis matrix \(M_i\in\mathcal K\) fails to vanish bilinearly on \(W\times W\), select such a matrix and \(u_i,v_i\in W\) with \(u_i^TM_iv_i=1\), then replace \(W\) by \(W\cap\ker M_i\). It is enough to test the basis because the bilinear restrictions are linear in the matrix. At a stopping point, all pencil matrices vanish on \(W^2\). This algorithm uses polynomial-time binary elimination per step.

There can be at most \(2k\) steps. If there have been \(t\) steps, compress the matrices on row vectors \(u_1,\ldots,u_t\) and column vectors \(v_1,\ldots,v_t\). The compressed \(M_i\) has support in its first \(i\) rows and columns (later vectors are in its kernel, and it is symmetric) and has entry one at \((i,i)\). A linear combination of these compressed matrices has rank \(t\). For a direct constructive proof, the statement holds even in the presence of an arbitrary affine \(t\)-by-\(t\) base: choose the coefficient of the last matrix so the bottom-right entry is one, take its Schur complement, and repeat on the top-left \(t-1\) matrices, which have zero last row and column. This exhibits a full-rank combination. The rank cannot exceed that of its uncompressed combination, which is at most \(2k\). Each step costs codimension at most \(2k\), so the final codimension \(c\) is at most \(4k^2\). The stopping-space certificate itself is checked on the supplied matrix basis.

## 3. Group the labels and sum their exact phases

Split the \(y\)-space into \(2^c\) cosets \(y_0+W\). Also split the compatible \(b\)-space into affine charts so that within one chart all **differences** \(z(b)-z(b')\) lie in \(W\). These are fibers of the linear part of \(z\) modulo \(W\), at most \(2^c\) nonempty charts, computed by linear elimination. Let \(\delta z(u)\) denote the linear change under a chart direction \(u\).

For fixed \(b,y_0\) the phase difference along \(w\in W\) is \(4\lambda_{y_0}(b)(w)\) modulo eight for a binary linear functional on \(W\). The diagonal condition \(w^T K(b)w=0\) forces divisibility by \(4\) after the lifted first difference \(-2\sum_j t_j\ell_j(b)(-1)^{f_j(y_0)}f_j(w)\). The off-diagonal condition of isotropy forces its further \(w,w'\) difference to vanish modulo eight. The other, already Clifford terms have the same additive form along \(W\).

Crucially \(\lambda_{y_0}(b)\) is **affine linear over each \(b\)-chart**. Its second difference in \(b\)-directions \(u,v\), evaluated on \(w\in W\), is
\[
 \sum_j (t_j\bmod2)
       (a_j\cdot w)(a_j\cdot\delta z(u))(a_j\cdot\delta z(v)).
\]
This follows from the lifted parity second difference, which is \(\pm2\) when both directions flip a bit and zero otherwise; after division by \(4\) in the total phase, its sign is irrelevant. The expression is precisely the direction matrix \(K'(u)\) paired on \(w,\delta z(v)\), zero since both arguments are in \(W\). Use values on a basis and the chart basepoint to construct the affine system \(\lambda_{y_0}(b)=0\). The sum over \(y_0+W\) cancels if the system fails, and otherwise contributes \(2^{-c}\zeta_8^{F(b,y_0)}\) to \(g(b)\).

The base phase \(F(b,y_0)\) on a \(b\)-chart is itself a **Clifford quadratic**: its linear coefficients are even modulo eight, its quadratic coefficients divisible by \(4\), and there are no cubic coefficients modulo eight. Only the last rotation sum needs verification. Expand each lifted affine parity up to cubic degree modulo eight, with linear, quadratic, and cubic coefficients respectively of the forms \(1,-2,4\) times signed products of the direction bits. Reducing the corresponding sums modulo two, bad coefficients would be the ternary form
\[
 \sum_j (t_j\bmod2)
 (a_j\cdot\delta z(u))(a_j\cdot\delta z(v))(a_j\cdot\delta z(w)).
\]
For a linear coefficient all three directions are the same; for a quadratic coefficient repeat either one of its two directions; for a cubic coefficient use its three directions. In every case the form is zero because it is \(K'(u)\) on \(\delta z(v),\delta z(w)\) in \(W\). The affine coordinate offset and \((-1)^{f_j(y_0)}\) do not affect this modulo-two check. The signed Pauli terms and the input stabilizer quadratic already have allowed Clifford degrees.

Thus on each pair of charts an exact contribution is the sum of an explicit Clifford quadratic phase over an affine solution space in \(b\). Restricting the phase to that space preserves Clifford degrees. A quadratic Gauss sum over binary variables is computable by ordinary exact elimination, with no exponential dependence on the number of its variables. The at most \(2^{2c}\) chart contributions give the full signed sum.

## 4. Exact prefix mass and finding all character indices

For any closed affine restriction \(D\) on the original indices \(b\), compute \(\sum_{b\in D}|g(b)|^2\) by the same method. Within each \(b\)-chart, expand the square using two \(y\)-cosets. Intersect their two affine support systems with \(D\), and sum the **difference** of their two Clifford phases over the intersection. The known prefactor is \(2^{-2c}\). There are at most \(2^{3c}\) such chart triples. This is an exact nonnegative mass computation, and can certify zero without any presumed minimum numerical magnitude.

Start at the full index set and recursively split only nonzero-mass prefixes into their two successors. With support size \(L\) there are at most \(O(d(L+1))\) mass calls. Under the rank promise \(L\le2^k\) as proved above. At the recovered leaves the individual exact coefficient is computed by the same quadratic Gauss procedure or by its signed Clifford description. Hence total discovery and reading are both \(2^{O(k^2)}\operatorname{poly}(N)\), including exact arithmetic. Numerators and denominators in \(\mathbb Q(\zeta_8)\) have polynomial bit length because all exponents and variable counts are polynomial, and even a full chart list contributes only \(O(c)\) bits of growth. Physical expectation is real; exact sign comparison (or ordinary constant-gap comparison) follows from this algebraic representation.

For a simple strict parameter separation, take \(d\) independent qubits, two equal \(\pi/8\) X rotations on each, and \(H\) generated by their \(Z\)'s. This prepares local \(Y\) eigenstates before checks, so every joint syndrome is exactly uniform. Their duplicated directions make \(K(b)\equiv0\), independently of the size of \(d\). For \(O\) any product of these Z axes, all-positive syndrome readout is \(+1\), with just one nonzero coefficient accessible by the rank-aware discovery despite the nominal \(2^d\) terms. This example is easy by other methods and no hardness is asserted.

Matrix pivot rank arguments over arbitrary fields go back, for example, to [Meshulam's maximal-rank theorem](https://meshulam.net.technion.ac.il/files/2021/06/5.pdf), and exact quadratic Clifford forms to [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). The new use here is the shared isotropic chart together with the **polarization constraint coupling the check labels to the commuting rotation phase**, which makes the conditional support equations affine and the base phases Clifford simultaneously. The bound is on all affine pencil ranks after explicitly proven affine zero filters, not only on the ranks of the already nonzero coefficients. No logarithmically small rank or small-chart guarantee for an arbitrary gap-preserving BQP compilation is established.

Replay: run python3 verify_factor_bounded_rank_readout_pencil.py in normal mode (with the original dilation checker). It compares chart support, affine and quadratic phases, exact squared prefix masses, and explicit rank-zero data against direct finite algebra over \(\mathbb Z[\zeta_8]\), including general starting Clifford phases.
