# Seeded polynomial-dimensional sketches with exact basis access for arbitrary Pauli-rotation circuits

This is a partial positive compilation result for the ordinary P versus BQP problem. It preserves a genuine decision gap and supplies uniform polynomial-time access to **each requested basis coefficient** after approximate dimension reduction. It does not make the number of coefficients needed for the contraction polynomial, give a deterministic good seed, or solve P versus BQP.

## 1. Statement

Let \(N=2^n\). A fixed Clifford circuit skeleton with \(T\) inserted rotations \(a_i I+\mathrm i b_i Q_i\), where \(Q_i\) are Hermitian Pauli operators and \(a_i,b_i\) are independent real input pairs, gives a multilinear amplitude tensor \(\psi(v)\in\mathbb C^N\) from the all-zero input. On all unit input pairs \(\psi(v)\) is a unit vector. A specified computational output bit gives effects \(P_0=(I+Z)/2\), \(P_1=(I-Z)/2\), with \(Z\) on that bit. The circuit class includes arbitrary ordinary BQP circuits by the uniform Clifford+\(T\) gate set, with \(T\) here counting angle occurrences rather than being a gate symbol.

For rational \(0<\epsilon\le1/8\), \(0<\tau<1\), there is a uniform randomized construction of a seed defining a complex output tensor \(F(v)=(F_0(v),F_1(v))\in\mathbb C^{2d}\), where
\[
 d=O\!\left(\epsilon^{-2}
       \left[T\big(n+\log(T+1)+\log(1/\epsilon)+1\big)
                        +\log(1/\tau)+1\right]\right).
\tag{1}
\]
With probability at least \(1-\tau\), simultaneously for **all** unit real input pairs and each output sector \(e\),
\[
         \big|\|F_e(v)\|^2-\|P_e\psi(v)\|^2\big|\le\epsilon.
\tag{2}
\]
A basis coefficient is the output at any choice of \(e_0=(1,0),e_1=(0,1)\) for every pair. Every requested coordinate of every basis coefficient is exactly computable in uniform polynomial bit time from the seed and the circuit, using at most two seeded sign evaluations. In particular an entire basis coefficient has polynomial cost when (1) is polynomial. No exponentially long vector or dense matrix is written by the compiler.

The total squared norm in (2) is within \(2\epsilon\) of one. If \(p(v)=\|P_1\psi(v)\|^2\), the fixed sector readout \(\|F_1(v)\|^2/\|F(v)\|^2\) differs from \(p(v)\) by at most \(\epsilon/(1-2\epsilon)\): write the error numerator as \(u_1(1-p)-p u_0\) with \(|u_e|\le\epsilon\). Thus a constant BQP gap survives at the intended angles, with slack, for example at \(\epsilon=1/24\). By real multilinearity the norm error is relative to the product of squared input norms if the pairs are not unit. This is a succinct mathematical representation and readout, not a claim to physically implement its dense sketch as a small quantum circuit.

## 2. A common stabilizer basis supplies the exact entries

Let \(C\) be the product of all fixed Clifford gates of the skeleton in their original order, with the variable rotations removed. At a Boolean basis choice \(S\), each rotation is either \(I\) or \(\mathrm i Q_i\). Commute the selected Pauli factors through the fixed Clifford gates by Clifford conjugation. Their ordered product is a known Pauli, with phase, so
\[
                   C^\dagger\psi(e_S)=\zeta_S |x_S\rangle
\tag{3}
\]
for a computed bit string \(x_S\) and \(\zeta_S\in\{1,-1,\mathrm i,-\mathrm i\}\). This is stronger than merely saying each basis value is some stabilizer state: in the **same** fixed basis, it is one computational basis vector. The common global phase of \(C\) cancels. All labels and phases follow from binary Pauli operations and the supplied Clifford circuit. Also \(M=C^\dagger Z C\) is a known Hermitian Pauli. Acting on \(|x\rangle\), it gives \(\eta_x|x'\rangle\) with computable shifted label and phase.

Use seeded sign matrices \(A_e\) of size \(d\times N\), entries \(\sigma_{e,j,x}/\sqrt d\), and put \(F_e(v)=A_e C^\dagger P_e\psi(v)\). At \(e_S\) the coordinate of row \(j\) is exactly
\[
      \frac{\zeta_S}{2\sqrt d}
       \left(\sigma_{e,j,x_S}+(-1)^e\eta_{x_S}\sigma_{e,j,x'_S}\right).
\tag{4}
\]
This follows from \(C^\dagger P_e C=(I+(-1)^e M)/2\) and holds also when the labels coincide. Exact output needs only Gaussian integers divided by \(2\sqrt d\).

## 3. One succinct sketch works on the full product torus

We give details of the limited-independence argument to specify the seed and bit cost. Let \(L=\lceil 64(N+1)(T+1)/\epsilon\rceil\), \(p\) an integer with \(p\ge T\lceil\log_2 L\rceil+\lceil\log_2(16/\tau)\rceil\), and \(d=\lceil 4096p/(\epsilon/4)^2\rceil\). Across the two matrices choose signs jointly \(4p\)-wise independent; full independence is unnecessary.

For a fixed real vector \(x\) of norm at most one, first analyze independent signs. In one row let \(X=\sum_b\sigma_bx_b\), \(Y=X^2-\|x\|^2\). Then \(Y\) is centered; \(\prod_b\cosh(tx_b)\le e^{t^2/2}\) gives \(\Pr(|X|>u)\le 2e^{-u^2/2}\). Consequently \(\mathbb E|X|^{2r}\le2^{r+1}r!\) and \(\mathbb E|Y|^r\le2\cdot4^r r!\). The exponential series yields \(\mathbb E e^{\lambda Y}\le e^{64\lambda^2}\) for \(|\lambda|\le1/8\). For \(W=d^{-1}\sum_{j=1}^dY_j\), take \(\lambda=t/128\) if \(t\le16\), and \(\lambda=1/8\) otherwise, with both signs. This gives
\[
 \Pr(|W|>t)\le2\exp\big(-d\min(t^2/256,t/16)\big).
\]
Integrating \(|W|^{2p}\) against the sum of the two exponential tail bounds gives
\[
 \mathbb E W^{2p}\le2(256/d)^p p!+2(16/d)^{2p}(2p)!.
\tag{5}
\]
The left side is expectation of a polynomial in the signs of degree at most \(4p\), so is unchanged under \(4p\)-wise independence. With \(\delta=\epsilon/4\), (5) and Markov give probability at most \(4\cdot16^{-p}\) of absolute squared norm error \(>\delta\). Indeed the two terms after division by \(\delta^{2p}\) are bounded by \(2(256p/(d\delta^2))^p\) and \(2(32p/(d\delta))^{2p}\). For a complex vector apply this argument to its real and imaginary parts: with real signs their squared contributions add, so their two errors are at most \(\epsilon/2\) except on the union of the two failure events.

Use the grid of \(L^T\) product angles with each angle \(2\pi j/L\). On each grid point apply the bound to both projected sectors and their real and imaginary parts. The union failure probability is at most \(16L^T16^{-p}\le\tau\). To pass from the net to the continuum, write \(v_i=(\cos\theta_i,\sin\theta_i)\). Each rotation is \(e^{\mathrm i\theta_i Q_i}\), so the change of the full vector is at most the sum of circular angle changes by telescoping in operator norm. Projection and \(C^\dagger\) do not increase it. The nearest grid point moves the sector vector by at most \(T\pi/L\). For vectors of norm at most one, the difference between their squared norm distortions under \(A_e\) changes by at most \(2(N+1)\) times their distance, since \(\|A_e\|^2\le\|A_e\|_F^2=N\) for every seed. Thus the off-net change is \(<\epsilon/2\), proving (2). The grid need not be enumerated.

To generate the seed, assign distinct field elements to the \(2dN\) indices \((e,j,x)\). Choose \(4p\) independent uniform coefficients of a polynomial over a binary extension field large enough for those indices; evaluate at the assigned points and apply a fixed nonzero binary linear functional to each value. Vandermonde interpolation proves the required independence. Field arithmetic can be made fully uniform in bit time: start with \(\mathbb F_2\) and a trace-one element \(a=1\); repeatedly adjoin \(u\) with \(u^2+u+a=0\). The trace-one condition makes this polynomial irreducible, since the image of \(x\mapsto x^2+x\) is the trace-zero subspace (its kernel is \(\{0,1\}\)). The new element \(au\) has trace one, because the quadratic relative trace of \(u\) is one. Stop at the first extension degree that is a power of two at least \(\lceil\log_2(2dN)\rceil\). It is at most twice this bit count; nested quadratic arithmetic and polynomial evaluation take polynomial bit time. The complete seed has \(O(p(n+\log d+1))\) fair bits. Integer parameters above require only logarithms of explicit integer sizes, rounded upwards. The compiler is polynomial in the circuit size, \(1/\epsilon\), and \(\log(1/\tau)\); in the BQP application the requested precision is no finer than inverse polynomial.

With a size parameter \(S\) bounding source description length, increasing \(p\) above by \(S+1\) permits another union bound over all at most \(2^{S+1}\) encodings, using the same random signs in each circuit's **own** basis from (3). This proves a common good nonuniform seed at fixed size bounds; it does not give a deterministic uniform way to find or verify it.

## 4. Why substituting uniformly low-magic rows cannot work on this route

For a normalized vector \(a\), write \(\xi(a)\) for its stabilizer extent: the infimum of \((\sum_s |c_s|)^2\) over decompositions \(a=\sum_s c_s|s\rangle\) into unit stabilizer states. Suppose any \(d'\)-row linear compression \(B:\mathbb C^{2^n}\to\mathbb C^{d'}\) satisfies
\[
           c\le\|B|s\rangle\|^2\le C_*
               \quad\hbox{for every unit stabilizer state } |s\rangle
\]
with \(c>0\). For a nonzero row \(b_j\) regarded as a vector, all \(|\langle b_j,s\rangle|^2\le C_*\). If \(a_j=b_j/\|b_j\|\), expand \(a_j\) into stabilizers and apply the triangle inequality to \(\langle b_j,a_j\rangle=\|b_j\|\). This gives \(\|b_j\|^2\le C_*\,\xi(a_j)\). The computational basis alone gives \(\sum_j\|b_j\|^2=\operatorname{Tr}B^\dagger B\ge c2^n\), so
\[
                  \sum_{j:b_j\ne0}\xi(a_j)\ge(c/C_*)\,2^n .
\tag{6}
\]
If actual normalized rows are each prepared by Clifford gates and at most \(t\) rotations \(e^{\pm\mathrm i\pi Q/8}\), then each extent is at most \(\sec^{2t}(\pi/8)\). Indeed \(e^{\pm\mathrm i\pi Q/8}=(I+e^{\pm\mathrm i\pi Q/4})/(2\cos(\pi/8))\), a two-term Clifford expansion of sum of absolute coefficients \(\sec(\pi/8)\). Therefore \(d'\sec^{2t}(\pi/8)\ge(c/C_*)2^n\). In particular polynomially many rows prepared with \(O(\log n)\) such gates cannot give this uniform norm behavior. This is a limitation on those actual normalized rows, not on fast evaluation of their entries in a chosen basis.

In particular, suppose the computational labels in the common basis are \(x\), and row \(j\)'s entries as a function of \(x\) have \(K_j\) nonzero Walsh characters. The Walsh vectors in that basis are orthonormal stabilizer states, so \(\xi(a_j)\le K_j\) by Cauchy–Schwarz. Thus \(\sum_j K_j\ge(c/C_*)2^n\). Even if only a fraction \(1-\gamma\) of each row's squared norm lies on \(K_j\) Walsh frequencies, the same argument by coordinate projection gives \(\sum_j K_j\ge(1-\gamma)(c/C_*)2^n\): each Walsh-basis overlap squared is at most \(C_*\), while the selected group carries the stated fraction of the row's norm. This last inequality needs only the computational and Walsh stabilizer bases as tests. It excludes polynomial-sized row-Walsh lists as a uniform sketch implementation, not every form of sparse readout of the already contracted function.

The stabilizer-test hypothesis can occur within a single polynomial-size independent-angle circuit family of the type in §1. Use a fixed schedule of rounds, each containing all the one- and two-local Pauli-axis rotations on \(X_i,Z_i,Z_iZ_j\). Set almost all angles to zero and select one angle \(+\pi/4\) or \(-\pi/4\) in each round. Such selected rotations synthesize \(H,S,\mathrm{CZ}\) up to phase (for example three successive \(Z,X,Z\) quarter rotations give \(\mathrm iH\), and \(\mathrm{CZ}\) uses the two single-\(Z\) and one \(ZZ\) phases). Every stabilizer state has a polynomial-size Clifford preparation, so polynomially many rounds allow every stabilizer state up to phase. All Boolean basis values still satisfy (3). This explains why the dense seeded rows in (4) do not need low magic to have cheap access on the much simpler **coefficient** orbit.

## References and replay

* [Achlioptas, Database-friendly random projections](https://cs-people.bu.edu/evimaria/cs565/achlioptas.pdf) and [Kane–Nelson, A Derandomized Sparse Johnson–Lindenstrauss Transform](https://arxiv.org/abs/1006.3585) cover the sign-sketch and limited-independence techniques; the moment estimate above is given directly. The circuit-specific step here is the common Pauli orbit (3), including efficient **exact** access after the sector split.
* [Aaronson–Gottesman](https://arxiv.org/abs/quant-ph/0406196) give polynomial-time Clifford tableau procedures and Clifford synthesis. [Bravyi et al.](https://arxiv.org/abs/1808.00128) give the stabilizer extent used in (6). The dimension lower bound in (6) is neither a lower bound for unrestricted approximate compression nor for deterministic computation of BQP.

Run `python3 verify_factor_seeded_pauli_sketch.py` in ordinary mode for finite-field and independence replay, exact sign-access comparison on small tableaux, and exact checks of the moment and trace-resource identities. No claim is made that finite samples verify the probability over an arbitrary continuum. Finding only polynomially many basis terms sufficient for the full contraction, or a different efficient evaluation of it, remains open here.
