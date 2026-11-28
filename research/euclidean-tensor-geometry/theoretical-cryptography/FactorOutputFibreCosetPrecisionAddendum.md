# Addendum to output-fibre simulation: surviving rank versus precision

This companion to [the three-Fourier derivative identity, Eq. (3)](https://github.com/mxym/math/blob/8cf5769e09df2c65bf8c6d8342313ec231bd795d/research/euclidean-tensor-geometry/theoretical-cryptography/FactorOutputFibreBQPSimulation.md#3-three-fourier-rounds-and-a-high-rank-finite-field-family) records an explicit precision boundary. The affine-code construction was first suggested in the team's independent background research and was then rederived and replayed here.

**Statement.** A family with three global binary Hadamard layers, two cubic Boolean phases, and a single final Z observable has strictly positive bias \(A\). It is uniformly deterministically \(\varepsilon\)-additive estimable in time polynomial in the explicit circuit parameters and \(1/\varepsilon\). On the same family, exact bias evaluation is #P-hard and \(1/3\)-relative approximation is NP-hard under one-query polynomial-time classical reductions. Computing the smallest first-phase derivative rank among **nonzero contributing summands** of Eq. (3) is also NP-hard. The relative error here concerns the **bias** \(A=2\Pr[0]-1\), not the ordinary probability near \(1/2\).

## Derivation

Let \(C\in\mathbb F_2^{m\times k}\) and \(b\in\mathbb F_2^m\) be explicit. Use registers \(x,y,w\in\mathbb F_2^k\), \(u,v\in\mathbb F_2^m\), and bits \(t,z\). The two phases are
\[
 f=tz+y\cdot w+(Cx+bz)\cdot(u\odot v),\qquad
 g=t(x\cdot y+z).
\]
They have explicit monomial descriptions with degree at most three, so the circuit \(H,D_f,H,D_g,H\), in chronological order, needs only H, CZ and CCZ; there is no oracle.

The readout \(\ell=e_t\) gives \(\Delta_\ell g=x\cdot y+z\). Its Fourier transform vanishes unless the direction \(a\) has \(a_z=1\), \(a_t=0\), \(a_w=a_u=a_v=0\); in those directions its value is \(2^{-k}(-1)^{a_x\cdot a_y}\). This follows by summing the five absent-variable factors and then the \(x\) characters, which fix \(y=a_x\). In exactly those directions,
\[
 \Delta_a f=t+a_y\cdot w+(Ca_x+b)\cdot(u\odot v).
\]
Multiplication by the readout character cancels \(t\), and averaging over \(w\) annihilates all \(a_y\ne0\). Each remaining active \(u_jv_j\) contributes \(1/2\), while inactive pairs contribute 1. The factor \((-1)^{a_t}\) in the derivative formula and all viable signs are positive. Consequently
\[
 A(C,b)=2^{-k}\sum_{x\in\mathbb F_2^k}2^{-\mathrm{wt}(Cx+b)}.
 \tag{A}
\]
All the remaining contributions are strictly positive; the first derivative polar rank there is \(2\mathrm{wt}(Ca_x+b)\) by its disjoint pair blocks. The second-phase derivative always has rank \(2k\) and known Fourier support. These claims also cover empty registers; for \(k=0\), (A) is a single product.

## Precision thresholds

For each coordinate, \(2^{-(Cx+b)_j}=\frac34+\frac14(-1)^{(Cx+b)_j}\). Its Fourier \(\ell_1\) norm is at most one, as is the product's by convolution. Averaging on an \(\varepsilon\)-biased set estimates (A) additively within \(\varepsilon\) by bounding each nonconstant character's bias. Explicitly, choose a binary field of size \(Q\) with \(Q\ge k/\varepsilon\) and \(Q=O(1+k/\varepsilon)\), and enumerate all \((\alpha,\beta)\) in its square, outputting the \(k\) bits \(\operatorname{Tr}(\beta\alpha^i)\), \(0\le i<k\). A given nonempty parity has mean equal to the fraction of roots of its nonzero polynomial in \(\alpha\), by the average over \(\beta\), so its bias is at most \((k-1)/Q\). Trial division of the \(O(Q)\) candidate monic irreducible polynomials gives a deterministic polynomial-time field construction, and the exact dyadic product computed per seed has \(O(m)\) bits. The \(k=0\) case requires no seeds. This is the usual small-bias mechanism; see [Alon–Goldreich–Håstad–Peralta](https://doi.org/10.1002/rsa.3240030308).

For hardness, first use the classical NP-complete [general decoding decision](https://authors.library.caltech.edu/records/aw9vs-ann16) as affine-system minimum weight: solve the syndrome equations by Gaussian elimination to produce one solution \(b\) and a basis matrix \(C\) of the kernel (reject an inconsistent system immediately). Write \(d=\min_x\mathrm{wt}(Cx+b)\). Already (A) makes the minimum surviving first-phase rank \(2d\). To separate relative biases, repeat each coordinate \(L=k+2\) times in the supplied \(C,b\). For the new circuit,
\[
 2^{-k-Ld}\le A'\le 2^{-Ld}.
\]
The two cases \(d\le r\) or \(d\ge r+1\) can be separated by an estimate of \(A'\) of relative error \(1/3\): comparison to \(2^{-k-Lr}/2\) works because the estimated yes value is at least \((2/3)2^{-k-Lr}\), while the estimated no value is at most \((1/3)2^{-k-Lr}\). All thresholds have polynomial binary length.

For exact evaluation, apply the incidence equations of a bipartite graph with two sides of size \(n\), requiring odd degree at every vertex. If inconsistent there is no perfect matching. Otherwise a particular solution and kernel basis enumerate the affine space exactly once. An edge subset with exactly \(n\) edges and every vertex of positive odd degree must have degree one at each vertex, and is a perfect matching. With \(c_i\) the counts by weight in this affine space, the same repeat length \(L\) gives
\[
 2^{k+Lm}A'=\sum_{i=0}^m c_i(2^L)^{m-i},\qquad 0\le c_i\le 2^k<2^L.
\]
There is no carry; the digit at position \(m-n\) is the number of perfect matchings (return zero directly if \(m<n\)). This is a single call to exact bias evaluation, with polynomial binary arithmetic; #P-hardness follows from [Valiant's permanent result](https://doi.org/10.1016/0304-3975(79)90044-6).

## Scope and checks

The affine-code weight enumerator and hard decoding task are classical objects; this does not give a new code-hardness result. [Vyalyi](https://arxiv.org/abs/cs/0304044) studies hard weight-enumerator evaluations, [Montanaro](https://arxiv.org/abs/1607.08473) relates cubic polynomial gaps to IQP amplitudes, and [Zhang–Zhang, §III.2](https://arxiv.org/html/2409.13809) already gives hardness for Pauli expectations under different shallow magic-depth conditions via controlled IQP. The narrower point here is the exact **positive** bias of a three-global-H, two-real-cubic phase circuit and the NP-hard **minimum contributing derivative rank** in a reduction that has an unconditional deterministic additive estimator. This differs from the earlier [paired-block exact-versus-additive example](https://github.com/mxym/math/blob/83c1fb2a5b695565f129f2a2808239183503fbf3/research/euclidean-tensor-geometry/theoretical-cryptography/FactorPairedBlockBQPParity.md), which was not a minimum-rank or relative-bias result.

Run plain Python, not with optimization:
 
    python3 theoretical-cryptography/verify_factor_three_fourier_coset_bias.py

The independent code compares physical integer Walsh-state evolution and normalized squared output with (A), checks exact derivative supports and ranks, and replays the digit argument on every 3-by-3 bipartite graph. Hard information can sit in an exponentially small bias, so this is an addendum about precision and a restricted rank-pruning strategy, **not** a bounded-error classical/quantum separation or a general limitation on additive simulation.
