# Odd-prime Hermitian Clifford readout from unsigned stabilizer moments

Over odd prime local dimension, a Hermitian Clifford involution has an especially useful restriction: on **every** stabilizer state its expectation has one fixed weak sign, determined by the observable alone. This makes the signed conditional readout reducible to moments of affine Lagrangian incidence. The directions of the Lagrangians may move with the parameters; a fixed computational-basis support or a common coordinate projection is not needed.

**Theorem.** Fix an odd prime \(p\), a degree bound \(d\), and let \(z\) be uniform on \(\mathbb F_p^a\). The conditional pure stabilizer state \(\rho_z\) is specified by the affine Lagrangian
\[
        L_z=b(z)+{\rm im}\,G(z)\ \subseteq V=\mathbb F_p^{2n}.
\]
The entries of \(b,G\) are explicitly given degree-\(\le d\) polynomials; the columns of \(G(z)\) are promised to span a Lagrangian for every \(z\). Redundant columns are allowed. Let \(B\) be a fixed, phase-aware Hermitian Clifford unitary on the \(n\) qudits. Then
\[
          \mathbb E_z {\rm Tr}(\rho_z B)
\]
can be estimated within any additive \(\epsilon\in(0,1/4)\) deterministically in \(2^{O_{p,d}(\log N+\log^2(1/\epsilon))}\) bit operations, where \(N\) is the explicit input length. For fixed error this is deterministic polynomial time. For inverse-polynomial error it is a quasi-polynomial approximation, **not** a polynomial claim. If the nonzero overlaps \({\rm Tr}(\rho_z B)^2\) only take the values \(p^{-j}\) with \(j\) at most a fixed constant, the same scheme is polynomial in \(N\) and \(1/\epsilon\). No assumption requires \(\rho_z\) to be a conditional eigenstate.

The model includes polynomially moving stabilizer directions and any pure stabilizers with that explicit phase-space description, but not arbitrary conditional nonstabilizer states, non-Hermitian Clifford overlaps, even characteristic, or unrestricted BQP. A Hermitian Clifford readout is itself implementable by a fixed Clifford followed by local parity measurements and classical sign multiplication.

## 1. The sign of a Hermitian Clifford on the stabilizer set

Use Gross's odd-prime Wigner convention: for each phase-space point \(u\), \(A_u\) is the displaced parity point operator and \(W_\rho(u)=p^{-n}{\rm Tr}(\rho A_u)\). For a pure stabilizer labeled by \(L\), \(W_\rho=p^{-n}1_L\). The \(A_u\)'s are Hilbert–Schmidt orthogonal with squared norm \(p^n\), their normalized sum is the identity, and the convention factors over symplectic direct sums of qudits. Clifford conjugation acts by affine symplectic bijections of \(V\). These are standard properties of the [odd-dimensional Wigner representation](https://arxiv.org/abs/quant-ph/0602001).

Write \(g(u)=S u+c\) for the affine symplectic action of \(B\). Because \(B^2=I\), \(S^2=I\) and \((I+S)c=0\). Since \(p\) is odd, \(S\) is diagonalizable with eigenspaces \(V_+,V_-\) for \(+1,-1\), respectively. They are mutually symplectically orthogonal and both nondegenerate, so \(\dim V_-=2j\) for some \(j\). A shift by the fixed point \(c/2\) removes the translation, and symplectic bases on the two eigenspaces send the linear action to \(-I\) on \(j\) qudits and \(I\) on the rest. The projective Clifford action is faithful, so after a suitable fixed Clifford conjugation \(B\) is \(\sigma P_j\otimes I\), where \(P_j\) is parity on the \(j\) qudits and \(\sigma=\pm1\). Hermiticity fixes the possible scalar to these two signs. Equivalently \(\sigma\) is the sign of \({\rm Tr}(B)=\sigma p^{n-j}\).

For any pure stabilizer state after the same fixed conjugation, \({\rm Tr}(\rho(P_j\otimes I))=p^j\sum_{u_+} W_\rho(0,u_+)\ge0\). Indeed summing the Wigner point operators on the \(+\) coordinates gives \(p^{n-j}I\). Thus every original value has sign \(\sigma\) or is zero. In particular, if a family of stabilizer states all happens to be composed of eigenstates of \(B\), they cannot have both eigenvalue signs. This last statement fails for qubit Hermitian Cliffords; the sign conclusion really uses the odd-prime Wigner convention and involution splitting.

One may specify \(B\) by its affine action and \(\sigma\), which determine it as a phase-aware Hermitian observable. From an explicitly phased Clifford gate circuit the affine action follows by polynomial-size finite-field arithmetic, and \(\sigma\) may be read from the trace. For example \({\rm Tr}(B)/p^n\) is its overlap on half of a maximally entangled stabilizer state. The overlap of a Clifford and specified reference stabilizer states is a polynomial-time exact quadratic Gauss sum: expand the fixed-prime Fourier gates with their \(p^{-1/2}\) factors, keep linear support conditions from the reversible linear gates, and sum the remaining quadratic phase by ordinary finite-field diagonalization. A fixed algebraic field suffices at fixed \(p\); one obtains a signed root-of-unity factor and an integer power of \(p^{1/2}\), or zero. No estimation of an exponentially small trace by random sampling is used. If starting only with a projective description, the global sign must be supplied; it cannot be recovered from the unsigned action.

## 2. Square the response without losing its known sign

For a fixed \(z\) define
\[
       v(z)=|{\rm Tr}(\rho_z B)|^2 .
\]
Since \(\rho_z\) is pure, \(v(z)={\rm Tr}(\rho_z B\rho_z B^\dagger)\). The Wigner inner-product identity and covariance give
\[
  v(z)=p^{-n}|L_z\cap g^{-1}(L_z)|
      =\Pr_{t\ {\rm uniform}}\bigl[g(b(z)+G(z)t)\in L_z\bigr].
       \tag{1}
\]
The affine image of uniform \(t\) is uniform on \(L_z\), because each point has the same number of preimages even with redundant generators. The intersection is empty or an affine subspace; thus \(v(z)\) is zero or \(p^{-e}\) for an integer \(0\le e\le n\). In fact parity marginals imply its exponent is even on nonzero responses, but this sharper grid is unnecessary.

Writing \(\Omega\) for any fixed matrix of the symplectic form, the membership test in (1) is
\[
 R(z,t)=G(z)^{\mathsf T}\Omega
           \big(S(b(z)+G(z)t)+c-b(z)\big)=0.
       \tag{2}
\]
A direction space that is Lagrangian is its own symplectic orthogonal. This verifies the test directly using only the supplied polynomial generators, no potentially high-degree inverse or kernel coordinates. The entries of \(R\) have degree at most \(2d+1\). By the common sign, the target is exactly \(\sigma\mathbb E_z\sqrt{v(z)}\).

For any nonnegative integer \(m\) the \(m\)-th moment can be estimated via a **single** low-degree exponent. For \(m\ge1\) take independent samples \(t_1,\ldots,t_m\) and independent uniform dual vectors \(w_1,\ldots,w_m\) of the output dimension of (2). Then, with \(\omega=e^{2\pi i/p}\),
\[
  \mathbb E_z v(z)^m
    =\mathbb E_{z,t_1,\ldots,t_m,w_1,\ldots,w_m}
         \ \omega^{\,\sum_{i=1}^m w_i^{\mathsf T}R(z,t_i)} .
       \tag{3}
\]
Averaging each \(w_i\) imposes the full corresponding system (2), and the \(t_i\) are independent conditional on \(z\). Crucially the displayed phase degree is at most \(2d+2\), independent of \(m\). The zeroth moment is one. [Viola's fixed-field low-degree generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf) approximates each moment to \(\eta\) by enumerating a seed of length \(O_{p,d}(\log(N(m+1)/\eta))\). The guarantee for field-valued degree-bounded polynomials gives the same guarantee on each character, up to a harmless fixed factor. Computing the characters to adequate rational accuracy incurs polynomial bit overhead.

## 3. Recovering the square root on a geometric grid

Let \(q=p^{-1}\), and let \(Q_k(X)\) be the polynomial interpolating \(\sqrt X\) at \(0,1,q,\ldots,q^k\). Give the root at zero its exact zero value. Explicitly
\[
    Q_k(X)=\sum_{i=0}^k q^{i/2}\frac{X}{q^i}
               \prod_{\substack{0\le j\le k\\j\ne i}}
                       \frac{X-q^j}{q^i-q^j}.
       \tag{4}
\]
It has degree at most \(k+1\). Let \(\|P\|_1\) be the sum of the absolute values of its monomial coefficients. The product \(\prod_{j\ge1}(1-q^j)\) is bounded below by a positive constant \(c_q\) (for \(q\le1/3\), even \(1-\sum_{j\ge1}q^j>0\) suffices). When \(0\le X\le q^{k+1}\), bounding each numerator by \(q^j\) in (4) gives
\[
 |Q_k(X)|\le c_q^{-2}\,X
       \sum_{i=0}^k q^{-i/2}\,q^{(k-i)(k-i+1)/2}
       \le C_q X q^{-k/2}.
\]
Hence \(|Q_k(X)-\sqrt{X}|\le C'_q q^{(k+1)/2}\) below the least retained node. On the grid above it, interpolation is exact. The coefficient cost is at most \(p^{O_p((k+1)^2)}\): each numerator factor has coefficient norm at most two, and
\[
     |q^i-q^j|\ge(1-q)\,q^{\min(i,j)}\ge (1-q)\,q^k
      \quad (0\le i,j\le k,\ i\ne j).
\]
This coarse estimate already suffices. The factors \(q^{i/2}\) are rational or rational times a fixed algebraic square root, and computing the coefficient approximations to \(O_p((k+1)^2+\log(1/\epsilon))\) bits is possible by ordinary polynomial arithmetic at these sizes.

Choose \(k=O_p(\log(1/\epsilon))\) so that the tail discrepancy is at most \(\epsilon/3\), optionally capping at \(n\) where no tail exists. Estimate the first \(k+1\) moments by (3) to error about \(\epsilon/\max(1,\|Q_k\|_1)\) with a further fixed safety factor. The resulting error in the linear combination is at most a fixed fraction of \(\epsilon\), and the seed length is \(O_{p,d}(\log N+\log^2(1/\epsilon))\). This proves the time bound after including rational coefficient rounding and the sign. If the exponent grid is promised to be bounded by a fixed \(k\), use that \(k\) and exact interpolation on the relevant grid; then the coefficient cost is a fixed constant and the time is polynomial also in \(1/\epsilon\). No conditional averaging over classically selected pivots appears here.

## 4. Why raw moment interpolation pays a quasi-polynomial coefficient cost

There is a matching obstruction for the **monomial coefficient norm** in this approach, even on the physically attainable even-exponent grid. It is not a running-time lower bound for other estimators.

Fix \(q=p^{-2}\). Suppose a finite ordinary polynomial \(P\), of any degree, approximates \(\sqrt X\) within \(\epsilon\) at \(1,q,\ldots,q^m\). Set
\[
        V_m(T)=\prod_{j=0}^{m-1}(T-q^j)=\sum_{i=0}^m w_i T^i .
\]
The \(\ell_1\) norm of \(w\) is \(\prod_{j=0}^{m-1}(1+q^j)\), bounded by a constant depending only on \(p\). On a monomial \(X^a\) the functional \(\sum_i w_i P(q^i)\) is exactly \(V_m(q^a)\). It is zero for \(a<m\), and for \(a\ge m\) it has magnitude at most \(q^{m(m-1)/2}\). On \(\sqrt X\) the same functional is \(V_m(\sqrt q)\), whose magnitude is at least \(c'_q q^{m/2}\): separate the \(j=0\) factor and bound the product of the positive \(1-q^{j-1/2}\), \(j\ge1\), away from zero. It follows that
\[
    q^{m(m-1)/2}\|P\|_1
       \ \ge\ c'_q q^{m/2}-O_q(\epsilon).
\]
With \(m=\lfloor\log_{1/q}(1/\epsilon)\rfloor\) and sufficiently small \(\epsilon\), this forces \(\|P\|_1\ge \exp(\Omega_p(\log^2(1/\epsilon)))\), independent of how large the polynomial's degree is allowed to be. The bound concerns linear combinations of estimates of **raw moments** with errors treated by a coefficient-norm bound, not the intrinsic difficulty of this Clifford family. The grid is attainable: with parity on one member of each of \(m\) pairs, take \(j\) maximally entangled pairs and product \(|0,0\rangle\) on the others. Each entangled pair contributes \(p^{-1}\) to the overlap, so the squares run through \(q^j\) under one fixed observable.

## Relation to prior work and finite tests

The Wigner representation and stabilizer Lagrangian formula are due to [Gross](https://arxiv.org/abs/quant-ph/0602001); related Clifford symmetry and stabilizer-moment identities are developed by [Gross, Nezami and Walter](https://doi.org/10.1007/s00220-021-04118-7) and [Obst, Heimendahl, Singal and Gross](https://arxiv.org/abs/2405.17565). We do not claim novelty for positivity or affine Clifford action themselves. The route here is the same fixed sign for any Hermitian Clifford on the whole stabilizer set, the bounded-degree multi-copy character (3), and the geometric-grid interpolation that turns it into a deterministic estimate of a **signed conditional average**, with no fixed direction requirement. The qubit rank-defect estimate in this repository uses a different mechanism and has a different input promise.

Run `python3 verify_factor_odd_stabilizer_signed_moments.py` in normal mode. The companion finite checks independently test the Wigner/overlap comparison and sign on small odd-prime phase spaces, the character constraints with redundant frames, exact rational or quadratic-field interpolation, and the final moment norm obstruction. The proof, not the finite checks, provides the uniform estimator.
