# A Pauli-commutation boundary and deterministic parity estimates for paired blocks

This note studies a particular obstacle to deducing a deterministic decision simulation from quantum circuit structure. All circuits and finite matrices are given explicitly by uniform descriptions; no black-box oracle or nonuniform advice is used.

* For a Clifford+\(T\) circuit with a \(k\)-vertex cover of its Pauli-rotation anticommutation graph, any Pauli expectation is exactly computable in \(4^k\operatorname{poly}(L)\) deterministic bit operations (for input length \(L\)). Thus its one-bit bounded-error decision is in P when \(k=O(\log L)\), without any bound on the total number of remaining commuting \(T\) rotations.
* Even when the anticommutation graph is a disjoint union of edges, one-bit **exact** acceptance probability is \(\#\mathrm P\)-hard, under polynomial-time Turing reductions. The exhibited probabilities are rational, with a power-of-two denominator of polynomial bit length. This does not give hardness at the precision used by BQP.
* In fact, the hard family sits in a wider, **deterministically additive-simulable** class: repetition-encode an affine-flat input, apply fixed-size disjoint blocks in two copies with paired conjugates, and read out one parity. For every fixed maximum block size, an additive-\(\epsilon\) estimate is computable in time polynomial in \(L,1/\epsilon\), even for arbitrary block transitions, local four-phase input tables, or signed kernels as specified in §3. Whenever the corresponding one-bit probability is promised at most \(1/3\) or at least \(2/3\), this gives the restricted decision problem in P by comparison to \(1/2\). The proof averages over a low-degree pseudorandom generator, not randomized trials.

Here P means ordinary deterministic polynomial time. Neither exact counting hardness nor a randomized additive estimator establishes \(\mathrm P\ne\mathrm{BQP}\) or \(\mathrm P=\mathrm{BQP}\). The results do not simulate general Clifford+\(T\) circuits, do not classify the additive complexity of all matching-graph instances, and are not claims about sampling the full output string.

**Prior work.** The standard class setting is [Bernstein–Vazirani](https://doi.org/10.1137/S0097539796300921) and [Fortnow–Rogers](https://arxiv.org/abs/cs/9811023); the [Raz–Tal oracle separation](https://doi.org/10.1145/3313276.3316315) does not settle the unrelativized question. For circuit simulation, [Shepherd](https://arxiv.org/abs/1005.1744) and [Ni–Van den Nest](https://arxiv.org/abs/1204.4570) treat commuting circuits, and [Bravyi–Gosset](https://arxiv.org/abs/1601.07601) give simulation bounds depending on the total \(T\) count. [Yifan Zhang and Yuxuan Zhang, Theorems 3, 7 and 8](https://doi.org/10.1103/PRXQuantum.6.010337) establish polynomial exact one-\(T\)-layer Pauli evaluation, counting hardness for general two-\(T\)-layer Pauli evaluation by a Hadamard-test construction, and **randomized** additive estimates at diagonal magic depth one. Here the exact upper bound is parameterized by deleting an interleaved exceptional set; the lower-bound construction uses disjoint local anticommuting pairs and a different code-weight reduction. The deterministic additive block result uses [Viola's degree-\(d\) PRG](https://doi.org/10.1007/s00037-009-0273-5) as an existing theorem, not as a new pseudorandom generator.

## 1. Exact overlaps after deleting a vertex cover

Push the Clifford factors of a gate description to the beginning of the circuit, or absorb the final Clifford into the measured Pauli. By Clifford conjugation, the circuit then has the form of a stabilizer input \(|\psi\rangle=C|0\rangle\) followed by an ordered product \(U\) of rotations \(R_P=\exp(-i\pi P/8)\) about signed Hermitian Pauli words. A \(T\) or \(T^\dagger\) gate is such a rotation up to a scalar phase (its sign is absorbed into \(P\)); these phases cancel in expectations. Computational basis input other than zero is prepared by a Clifford. The signed Pauli labels and their anticommutation tests are obtained by tableaux or direct binary symplectic propagation in polynomial time. Vertices of the graph are the **occurrences** of rotations in this normal form, and two are adjacent if their words anticommute.

Let \(K\) be a vertex cover of size \(k\), so the rotations outside \(K\) commute. Expand only the \(k\) exceptional rotations, using \(R_P=\cos(\pi/8)I-i\sin(\pi/8)P\). Move each selected exceptional Pauli to the same side of the commuting gates, preserving the order among the selected exceptions. Moving it through an anticommuting rotation reverses its axis. Thus, for binary selections \(x\),
\[
 U=\sum_x c_x P_x D_x,\qquad
 D_x=\prod_{j\notin K}\exp[-i\pi\,s_j(x)P_j/8],\quad s_j(x)\in\{\pm1\}.
\]
The signs are computed by pairwise commutation in the original order; no claim is made that one can commute the unexpanded exceptional rotations.

For a Hermitian Pauli \(O\), writing \(M_{xy}=P_x^\dagger O P_y\) gives the expansion
\[
 \langle\psi|U^\dagger O U|\psi\rangle
   =\sum_{x,y}\overline{c_x}c_y
          \langle\psi|M_{xy}\,(M_{xy}^{-1}D_x^\dagger M_{xy})D_y|\psi\rangle .
\]
Conjugation by the phased Pauli \(M_{xy}\) changes each of the remaining axes by a sign. Each pair of rotations on occurrence \(j\) consequently combines into an angle from \(\{0,\pi/4,-\pi/4\}\). All such factors commute because their axes did. Each nontrivial factor is Clifford, including its explicitly known global phase. The full observable in the overlap is a phased Clifford, even though the original circuit need not be. There are at most \(4^k\) terms.

For clarity, exact global phases and bit complexity can be handled without relying on a tableau overlap stated only up to phase. Use phase-normalized \(T\)-rotation matrices \(\tfrac12[(1+\omega)I+(1-\omega)P]\) with \(\omega=e^{i\pi/4}\); this introduces the same scalar in every branch for each occurrence and cancels in expectations. The coefficients, and the combined doubled Clifford rotations, now lie in \(\mathbb Q(\omega)\). A doubled Pauli rotation is Clifford-conjugate to \(S\) or \(S^\dagger\) up to a known power of \(\omega\). To evaluate a resulting Clifford matrix element, write the circuit in \(H,S,\mathrm{CNOT},X\) and trace a binary path variable for each Hadamard output. The wire values are affine; output constraints are linear. Apart from a known factor \(2^{-h/2}\omega^t\), after solving the output constraints the sum is \(\sum_{z\in\mathbb F_2^d} i^{q(z)}\), with \(q\) quadratic modulo four and every cross coefficient even. This is because each Hadamard factor has phase \((-1)^{uv}\), and an affine binary form expanded modulo four has no term of degree greater than two and has even quadratic coefficients. If the linear coefficient \(a\) of a variable is odd, sum out that variable via
\(1+i^a(-1)^\ell=(1+i^a)i^{-a\ell}\) for the relevant affine binary form \(\ell\); the phase remains of the allowed type. If \(a\) is even, the sum is zero or two according to a linear condition, which is either inconsistent, constant, or eliminates another variable. Thus the sum takes polynomially many exact integer operations. The four cyclotomic coordinates have common powers of two as denominators and polynomial bit sizes; adding \(4^k\) terms adds at most \(O(k)\) growth to a common numerator bound. This yields the asserted deterministic bit bound. A cover, if not supplied, can be found by branching on the two endpoints of any uncovered edge, an additional \(2^{O(k)}\operatorname{poly}(L)\) step (a budget-\(k\) search takes at most \(2^k\) branches).

## 2. Exact hardness when the graph is a matching

Take a binary linear code \(C\le\mathbb F_2^N\) given by a generator matrix. The state \(|C\rangle=|C|^{-1/2}\sum_{x\in C}|x\rangle\) is preparable by Clifford gates: row-reduce to a systematic generator, prepare one Hadamard bit per independent row, and use CNOTs for the linear encoding. Repeat each bit coherently, by the isometry \(|b\rangle\mapsto |b,b\rangle\), also a CNOT with a zero ancillary bit.

On one wire in each pair put \(V=R_Y R_X\), and on the other put \(\overline V\) (entrywise conjugate in the standard basis). Complex conjugation of each gate reverses the sign of the \(X\) rotation and leaves the \(Y\) rotation unchanged. This circuit uses exactly two rotations per physical wire, on anticommuting axes; all rotations on distinct wires commute. This gives a representation whose graph is literally a matching, irrespective of the entangled input. A final Clifford parity network can turn the joint \(Z\)-parity measurement into one computational-basis output; equivalently keep a Pauli measurement in the normal form.

Let \(Q=V^\dagger ZV\). With the displayed gate conventions \(Q=-X/\sqrt 2+(Y+Z)/2\). In the two-dimensional subspace spanned by \(|00\rangle,|11\rangle\), the compressed observable \(Q\otimes\overline Q\) has entries \(|Q_{u v}|^2\). Its diagonal entries are \(1/4\), its off-diagonal entries \(3/4\); the effective operator is \((I+3X)/4\). Consequently the overall parity expectation is
\[
  A_C=4^{-N}\sum_{z\in C}3^{|z|}=4^{-N}W_C(3),
\]
since \(\langle C|X^z|C\rangle\) is the indicator of \(z\in C\), and the even-parity probability is \((1+A_C)/2\). The exact normalization is recoverable using integers of \(O(N)\) bits. The fixed-\(3\) weight-enumerator evaluation is \(\#\mathrm P\)-hard by [Dyer–Goldberg–Jerrum, Lemma 10](https://doi.org/10.1137/070690201); in particular the source instances can be the row spaces of binary graph incidence matrices. Nothing here relies on the hardness of obtaining exponentially precise probabilities as evidence for bounded-error quantum advantage.

## 3. Deterministic additive estimation of paired-block parities

Let the logical \(N\) coordinates be partitioned into disjoint blocks \(J_j\) of sizes \(b_j\le b\). The input below is explicit:
\[
 |\phi\rangle=|A|^{-1/2}
  \sum_{x\in A} i^{\,\sum_j e_j(x_j)}|x\rangle,\qquad
 A=x_0+\operatorname{im}G ,
\]
where \(G\) has independent columns over \(\mathbb F_2\), \(x_j=x|_{J_j}\), and each \(e_j:\mathbb F_2^{b_j}\to\mathbb Z/4\) is a supplied finite table. CSS code states (\(e_j=0,x_0=0\)) are special cases; no general stabilizer is claimed to have this block-local phase form. The repetition isometry is applied to every bit.

Let \(Q_j=V_j^\dagger O_jV_j\) and \(R_j=W_j^\dagger O_jW_j\) be the pullbacks of the same real Hermitian Pauli observable \(O_j\) on each half of block \(j\), for example \(O_j=Z^{\otimes b_j}\). The \(V_j,W_j\) act only within their respective half-blocks; they need not be shallow. Observe the product over all \(j\) of both half-blocks' \(O_j\), one parity after a Clifford readout. The compressed matrices are
\[
 B_j(u,v)=Q_j(u,v)R_j(u,v).
\]
For paired conjugate \(W_j=\overline{V_j}\), these are nonnegative row-stochastic \(|Q_j(u,v)|^2\). More generally the algorithm below requires only
\[
 \sum_v\bigl(|\Re B_j(u,v)|+|\Im B_j(u,v)|\bigr)\le1
 \quad\hbox{for every row}.
 \tag{*}
\]
This also holds when both \(Q_j,R_j\) are real, by Cauchy–Schwarz and their unitary row norms. The matrix-entry approximation requirement is uniform: an absolute \(2^{-p}\) approximation uses \(\operatorname{poly}(L,p)\) bit operations for fixed \(b\). Explicit local matrices or circuits over any fixed efficiently approximable finite gate set satisfy it. Condition (*) is a description promise for this broader class; paired conjugates satisfy it automatically, so testing real equality of gate entries is not part of the algorithm.

Choose a parity-check matrix \(H\) for \(\operatorname{im}G\) by Gaussian elimination. Using a uniform affine seed \(t\), write \(x=x_0+Gt\), and use another uniform binary seed \(w\) of length the number of rows of \(H\). For fixed \(x\), membership \(y\in A\) is the uniform average of \((-1)^{w\cdot H(y+x)}\). Expanding the exact matrix element of the compressed operator therefore gives
\[
 \mathcal E=\mathbb E_{t,w}\prod_j F_j(t,w),\qquad
 F_j(t,w)=\sum_{v\in\mathbb F_2^{b_j}} B_j(x_j,v)
    i^{\,e_j(v)-e_j(x_j)+2\, (H^T w)_j\cdot(v+x_j)} .
 \tag{1}
\]
The dot product here is binary. To see why the average can be derandomized, split every row of \(B_j\) into nonnegative probabilities at outcomes \((v,p)\) with \(p\in\{1,-1,i,-i\}\), assigning mass \(|\Re B|\) and \(|\Im B|\) to the corresponding signs. Any remaining mass can be split equally between \(p=1,-1\) at a fixed \(v\). By (*) this is a probability distribution in each row. Choose one outcome independently for every row of each block in a hypothetical random table. Conditional on any tuple of such tables, the input \(x_j\) selects one deterministic value \(v_j(x_j)\) and one fourth-root sign \(p_j(x_j)\). Formula (1) is the average over tables of the phase tests so obtained. The algorithm does **not** construct or sample these tables.

For each fixed tuple of tables, write all its block-local exponents, including \(e_j(v_j(x_j))-e_j(x_j)\) and the chosen \(p_j(x_j)\), as two binary digits. Any such bit is a Boolean function of at most \(b\) bits of \(x_j\), so its multilinear polynomial in \(t\) has degree at most \(b\). Let \(\ell\) and \(h\) be the low and high bits of the global exponent mod four. The low bit is the XOR of the local low bits, hence degree at most \(b\). The high bit is the XOR of the local high bits, the dual terms \((H^Tw)_j\cdot(v_j(x_j)+x_j)\), and all pairwise products of local low bits (the carry). Its degree is at most \(\max(2b,b+1)=2b\) for \(b\ge1\). Thus the phase test is
\[
 i^{\,\ell+2h}
  =\tfrac{1+i}2(-1)^h+\tfrac{1-i}2(-1)^{h+\ell}.
\]
Both signs are bounded-degree tests of the **same two uniform seeds**. If the kernels are nonnegative and the input phases vanish, the test is just one sign of degree at most \(b+1\).

By Viola's theorem, for Boolean degree bound \(d\) and any target error \(0<\delta<1\), an explicit generator with
\(O(d\log(s+1)+d\,2^d\log(1/\delta))\) seed bits \(\delta\)-fools the expectations of all degree-\(d\) signs on \(s\) bits. This bound is also constructive by taking \(d\) independent finite-field trace small-bias samples and adding them: for \(v\) output bits, the sample \((\operatorname{Tr}(a b^j))_{0\le j<v}\) has bias at most \((v-1)/|\mathbb F|\), by averaging in \(a\) and bounding the roots of a nonzero polynomial in \(b\). The finite fields are polynomial-size at each fixed degree and inverse-polynomial target error, so the simulator can find an irreducible polynomial by enumerating monic candidates and, for instance, testing for factors through half the degree. The zero-dimensional uniform average needs no generator. The generator works uniformly for **every fixed table**, so averaging the error over the tables still bounds it by \(\sqrt2\,\delta\). At a supplied pseudorandom value \((t,w)\) evaluate the product in (1) using its explicit sums over \(v\): this already integrates out the tables, with \(O(\sum_j 2^{b_j})\) entries instead of enumerating their possible values.

For bit accuracy, take \(\delta=\epsilon/8\) and compute each \(F_j\) to error at most \(\epsilon/(8m)\) for \(m\) blocks, using \(O(b+\log(m/\epsilon))\) bits per entry plus the precision required by its input to deliver that error. Every exact factor has modulus at most one. Computing products of rounded dyadic complex factors exactly, their error is at most \((1+\epsilon/(8m))^m-1\le\epsilon/4\) for \(0<\epsilon\le1\); the product and seed average need at most \(O(m(b+\log(m/\epsilon))+\text{seed length})\) bits. Taking the real part for the Hermitian expectation, the total error is at most \(\epsilon\), and passing from parity expectation to probability divides it by two. Enumerating every seed is deterministic \(\operatorname{poly}(L,1/\epsilon)\) for fixed \(b\), with an exponential dependence on the fixed degree in the exponent of \(1/\epsilon\). There is no polynomial claim for unrestricted \(b\).

One auxiliary extension does not need block-local phase at all: if the nonnegative kernel of every block is translation-invariant, \(B_j(u,v)=p_j(u+v)\), its effective operator is a convex combination of Pauli \(X\)-shifts. On any explicitly given stabilizer state, a word \(X^z\) has expectation zero unless \(z\) belongs to the subspace of \(X\)-only stabilizers modulo sign, where its expectation is a sign character. Both the subspace and character are obtained by eliminating the \(Z\)-parts of the generators. Thus the mean is a signed affine-membership probability for independent block shifts. Fourier expansion of the membership test again gives an average with Fourier \(\ell_1\) norm at most one (the coefficients are signed sums of masses whose unsigned totals sum to one); one small-bias sample family suffices. This includes every one-bit repeated block with \(W=\overline V\), since the squared moduli of a two-by-two unitary form a translation-invariant kernel.

For the hard family in §2, an even simpler deterministic estimate follows: \(A_C\) is the probability that an independent Bernoulli-\(3/4\) vector lies in \(C\). If \(s\) is the codimension, conditioning on the non-pivot coordinates of the parity-check system makes the \(s\) pivot bits uniquely specified, so \(A_C\le(3/4)^s\). If it is not already negligible, \(s=O(\log(1/\epsilon))\), and exact evaluation enumerates the \(2^s\) parity checks with their product characteristic functions. This provides a concrete fixed-family separation of exact and additive *tasks*, not a complexity-class separation for the original unrelativized problem.

## Verification and limits

Run `python3 verify_factor_paired_block_bqp_parity.py` under ordinary Python. The checker uses independent exact cyclotomic matrix arithmetic for interleaved exceptions, then exact code and signed kernel identities and exhaustive finite phase degree and small-bias trace sanity tests. The proofs of the complexity bounds use the Gaussian-sum argument and the cited PRG theorem; the finite checker does not replace those proofs.

The substantial missing step is to control arbitrary interference without a commuting residual after deletion, a paired repetition compression, or an independently established substitute for (*). In particular, the circuit families giving the two-way task result are not a compilation target for general bounded-error quantum circuits. No equality or separation of P and BQP follows here.
