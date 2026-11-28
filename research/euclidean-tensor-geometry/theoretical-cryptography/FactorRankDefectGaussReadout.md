# A deterministic fixed-error estimator for conditional quadratic Clifford overlaps

A large parametric quadratic Gauss sum can have a rapidly changing sign, even when each parameter slice is easy to evaluate. Here is a regime where its parameter average nevertheless has a deterministic polynomial-time additive approximation, **without** assuming that any slice is an eigenstate.

**Theorem.** Let an explicitly described parameter \(z\) be uniform on \(\mathbb F_2^a\). For each \(z\), let \(\psi_z^L,\psi_z^R\) be \(n\)-qubit full-support quadratic phase states. In the real case their amplitudes are \(2^{-n/2}(-1)^{q^L(z,y)}\) and \(2^{-n/2}(-1)^{q^R(z,y)}\), where the \(q\)'s, given by their Boolean ANFs, have bounded joint degree and degree at most two in \(y\) for every \(z\). For the complex case allow amplitudes \(2^{-n/2}i^{p(z,y)}\), where the two bits of \(p\) have bounded joint Boolean degree, its low bit is affine in \(y\), and its high bit is quadratic in \(y\). Let \(B\) be a fixed, polynomially described \(n\)-qubit Clifford circuit, independent of \(z\). For each **fixed** \(\epsilon>0\), approximate
\[
       \mathbb E_z\,\langle \psi_z^L,B\psi_z^R\rangle
\]
within complex absolute error \(\epsilon\) in deterministic polynomial time, with the allowable exponent depending on \(\epsilon\) and the degree bound. The same holds when each state has a fixed-direction affine support, possibly with a bounded-degree parameter-dependent translation, and its equal-magnitude phase is supplied on intrinsic support coordinates (Section 5). In particular the ordinary constant-gap decision problem for a Hermitian Clifford readout of a uniform family of such conditional states is in \(\mathsf P\).

This is a restricted circuit class. It includes no-slice-promise examples of two cubic Boolean phase layers whenever the pulled-back Pauli is a fixed Clifford acting on \(y\) alone and the first cubic becomes quadratic after conditioning on the unmeasured \(z\). Section 5 permits fixed coherent ambiguity in the label registers, but this does **not** simulate arbitrary mixing of \(z\) in that readout, arbitrary two-cubic circuitry, relative-error estimation, or general BQP. We do not assert polynomial time when \(\epsilon\) is inverse polynomial in the input length.

## 1. Normal form and the defect that sets the scale

First suppose everything is real. The standard affine-quadratic Clifford matrix form represents its nonzero support as a single affine space, with common modulus \(2^{-b/2}\) for some \(b\) and a Boolean quadratic relative phase. It is obtainable in polynomial time from a circuit with the global sign retained, for example by a phase-aware stabilizer Choi expansion. Both coordinate projections of the affine support are surjective; their fiber dimensions are \(b\), since each row and each column has norm one. On the joint support choose coordinates
\[
(y_{\rm out},y_{\rm in})=(y_0+R u+V s,\ y'_0+T u+U t),
\quad u\in\mathbb F_2^{n-b},\quad s,t\in\mathbb F_2^b ,
\]
using independent row-only and column-only fiber directions and any complement. For each fixed \(u\), the Clifford phase has bilinear term \(s^{\mathsf T}K t\), plus terms involving just \(s\) or just \(t\) (and \(u\)). The fixed \(K\) is nonsingular: otherwise two different rows in the same fiber would have a constant sign ratio on their common support, impossible by orthogonality. An invertible change of \(t\) makes the cross term \(s^{\mathsf T}t\). Absorb the known Clifford phase, including its global sign, into the separate terms. With parameter \(x=(z,u)\) now uniformly distributed, the required overlap is the mean of
\[
 h(x)=2^{-3b/2}\sum_{s,t}(-1)^{F_x(s)+G_x(t)+s^{\mathsf T}t},
 \tag{1}
\]
where \(F,G\) have bounded joint degree and are each quadratic in their indicated integration variable. Each \(t\)-linear coefficient and the polar entries can be obtained by fixed discrete differences without increasing their degree in \(x\).

Write \(C,A\) for the alternating polar matrices of \(F,G\) respectively, and
\[
           D=I+C A,\qquad \delta={\rm rank}\,D .
\]
The alternating polar in (1) is \(\begin{psmallmatrix}C&I\\I&A\end{psmallmatrix}\). Its kernel has dimension \(b-\delta\), by eliminating one block. Its rank is \(b+\delta\); the binary quadratic Gauss formula implies
\[
               |h(x)|\le 2^{-\delta/2}.                         \tag{2}
\]
Also \({\rm nullity}\,A\le\delta\), since \(D\) acts as the identity on the kernel of \(A\). These are pointwise statements; \(D\) need not have constant rank or a fixed kernel as \(x\) changes.

## 2. A bounded-size random description of the nearly inverse blocks

Choose an integer cutoff \(k\) and error \(\rho\), depending only on the desired accuracy, with \(2^{-(k+1)/2}\le \rho\). Choose \(m_0\) (also constant) large enough that \(3\,2^{k+1}(2/3)^{m_0}\le\rho\). Select independent rows or columns for matrices \(S,T,W_0\) of sizes \(m_0\times b,b\times m_0,b\times m_0\). Each is sampled from an explicit finite multiset of \(1/3\)-biased \(b\)-vectors. Such a multiset has polynomial size; e.g., take all \(\bigl(\langle v,\mathrm{coord}(t^j)\rangle\bigr)_{j=0}^{b-1}\) over \(v\in\mathbb F_2^\ell,t\in\mathbb F_{2^\ell}\) with \(2^\ell\ge3\max(1,b)\) the least such power of two. A nonzero parity has bias equal to the root fraction of its nonzero polynomial of degree at most \(b-1\), since the \(v\)-average vanishes at any nonroot. Field construction by brute force over this polynomial-size range is enough. We will **enumerate** and average all selected tuples, not require randomness in the final algorithm.

For a fixed \(d\)-dimensional subspace, \(m_0\) independent such probes detect it injectively except with probability at most \(2^d(2/3)^{m_0}\), by a nonzero-vector union bound. If \(\delta\le k\), with probability at least \(1-2\,2^{k+1}(2/3)^{m_0}\) the columns of \(DT\) span the image of \(D\) and \(S\) is injective there, so \(H=SDT\) has rank \(\delta\). If \(\delta>k\), choose any fixed \((k+1)\)-subspace of the row space of \(D\); the same argument first gives \({\rm rank}(DT)\ge k+1\), then, conditional on \(T\), applies to a \((k+1)\)-subspace of its image. Thus with the same probability \({\rm rank}(H)>k\), and we return zero for those probe outcomes.

When \({\rm rank}(H)=d\le k\), choose one invertible \(d\)-minor \(H_{I,J}\) by a fixed convention. Use the empty minor for \(d=0\). These choices depend only on the constantly many bits of \(H\). Define
\[
       E=(DT)_{:,J},\qquad L=H_{I,J}^{-1}(SD)_{I,:}.
\]
On successful low-rank probe outcomes, \(d=\delta\), \(D=E L\), and \(T_J^{\mathsf T}\) is injective on the image of \(D^{\mathsf T}\), because \(T_J^{\mathsf T}D^{\mathsf T}=E^{\mathsf T}\) has rank \(d\). The \(E,L\) entry functions have bounded degree in \(x\) after fixing the small matrix \(H\).

We will augment \(A\) by a subset of the columns of \(W_0\), using at most \(k\); denote such a \(b\times r\) submatrix by \(W\) and put
\[
      \widetilde A=\begin{pmatrix}A&W\\W^{\mathsf T}&0\end{pmatrix}.
\]
For successful low-rank probe outcomes, the kernel of \(A\) has dimension \(\le k\) and, with failure probability at most \(2^k(2/3)^{m_0}\), the \(W_0\) columns distinguish this kernel injectively. Then choose \(r={\rm nullity}\,A\) columns independent on it. This \(\widetilde A\) is invertible: in its kernel, pair the top equation \(A v+W h=0\) with every kernel vector of \(A\); the restricted pairing forces \(h=0\), then \(v=0\) using the lower equation. Restrict to \(r\le\min(d,b)\) and \(b+r\) even when testing subsets; the demonstrated one meets both restrictions.

It is crucial that choosing and inverting \(\widetilde A\) can be done using only **constant-size** decisions, not bits of an arbitrary large pivot sequence. Suppose \(D=EL\) and \(T_J^{\mathsf T}\) is injective on \({\rm im}(D^{\mathsf T})\). To solve
\[
     A v+W h=a_0,\qquad W^{\mathsf T}v=a_1,
\]
set \(l=L v\), multiply the top equation by \(C\), and use \(CA=I+D\) to get \(v=C a_0+E l+C W h\). The equations for \(l,h\) are
\[
\begin{aligned}
 T_J^{\mathsf T} A E l+ T_J^{\mathsf T}D^{\mathsf T}W h
       &=T_J^{\mathsf T}D^{\mathsf T}a_0,\\
 (I+LE)l+LCW h &=LC a_0,\\
 W^{\mathsf T}E l+W^{\mathsf T}CW h &= a_1+ W^{\mathsf T} C a_0 .     \tag{3}
\end{aligned}
\]
The first is equivalent to the original top equation after substitution, because \(AE\) lies in \({\rm im}D^{\mathsf T}\) by \(AD=D^{\mathsf T}A\); the second enforces \(l=Lv\). Thus the solution sets are in bijection. The coefficient matrix of (3) has \(2d+r\) rows and \(d+r\) columns. It has full column rank if and only if the homogeneous system for \(\widetilde A\) has trivial kernel, which is equivalent to invertibility of \(\widetilde A\).

Select the first \(W\) in a fixed order whose matrix (3) has full column rank, or return zero if none does. In that matrix choose a fixed full-column-rank square row minor and invert just it. For a fixed probe tuple and a fixed set of outcomes of \(H\) and **all** candidate coefficient matrices (3), these decisions are constant. The selected row minor inverse is a constant matrix. Applying (3) to unit right-hand sides and using \(v=C a_0+E l+C W h\) gives a bounded-degree Boolean matrix function \(J_0(x)\) agreeing with the true inverse of \(\widetilde A\) on every successful low-rank branch of these outcomes. In every description above treat expressions for degree purposes as defined on the full Boolean parameter cube, with the small pivot decisions frozen to the chart. The number of charts, the number of tested \(W\)'s, and the number of bits that specify a chart are bounded solely by \(k,m_0\). Every individual chart indicator, including that for "first" successful \(W\), is a bounded-degree Boolean polynomial: it is a conjunction of finitely many prescribed bits of the small matrices with the prior decisions frozen. There is no need to test the large matrix equality \(D=EL\) in the algorithm; failure is charged probabilistically and the output remains bounded.

## 3. Extending the normalized Gauss sign on a chart

We need one algebraic tool. Let \(Q_\xi\) be a binary quadratic form with zero constant, even dimension \(2a_0\), and bounded-degree polar and linear coefficient functions of the Boolean parameters \(\xi\). Suppose on some subset of parameters its polar is invertible and a Boolean matrix function \(J_0(\xi)\) of bounded degree gives the inverse there. Then on that subset the sign bit of its normalized Gauss sum agrees with some Boolean polynomial of bounded degree on the full parameter cube. The bound depends only on the degree bounds, not on the dimension or the subset. **This is a local extension assertion**, not requiring either invertibility or agreement elsewhere.

To prove it, for each polar and linear coefficient function use its integer polynomial lift of the same degree. Make the even-diagonal symmetric matrix \(S_{\rm ev}\) of lifted off-diagonals and twice the lifted linear coefficients. For nonsingular \(Q_\xi\),
\[
 \det S_{\rm ev}=(-1)^{a_0}(1+4\,{\rm Arf}(Q_\xi))\pmod 8.
\]
This classical identity follows by splitting off an odd off-diagonal \(2\times2\) block by congruence over \(\mathbb Z/8\) and comparing its determinant \(4ab-c^2\) with its two-variable Gauss sign \((-1)^{ab}\). The Schur complement remains even-diagonal and odd determinant squares are one modulo eight.

As in the Arf determinant expansion, write \(S_{\rm ev}=N+2L_0\), where \(N\) uses the lifted strict upper entries and their negatives below the diagonal. On the subset, \(N\) is invertible modulo eight and its determinant, an odd Pfaffian square, is one modulo eight. Let \(J\) be the integer ANF lift of \(J_0\). Write \(E_1\) for the second binary bit of \(NJ-I\), entry by entry, defined on **all** parameters. On the subset \(NJ-I\) is even, so \(E_1\) equals the half of that matrix modulo two. Thus \(B_0=J(I-2E_1)\) is \(N^{-1}\) modulo four on the subset. There,
\[
 \det S_{\rm ev}\equiv 1+2\,{\rm tr}(B_0L_0)+4e_2(B_0L_0)\pmod 8 ,
\]
where \(e_2\) sums the \(2\times2\) principal minors. The third binary bit of \((-1)^{a_0}\) times this displayed integer expression is the required Arf sign, since the target residue is \(1+4\,{\rm Arf}\).

For any integer polynomial of degree \(D_0\) on Boolean arguments, the \(j\)-th least bit (index \(0,1,\ldots\)) has Boolean degree at most \(2^j D_0\). Indeed that bit of an integer \(c\) is \(\binom{c}{2^j}\bmod2\), including negative \(c\) by the formal binomial series modulo two. Expand \((1+X)^P\) as a product over all individual monomials of the polynomial \(P\): selection of a positive power of \(X\) from a monomial factor costs at most its degree in Boolean variables, and the \(X^{2^j}\) coefficient involves at most \(2^j\) such factors. This proves the bound for both extractions. Matrix products, traces and \(e_2\) increase degrees by constant factors, independent of their dimension, proving the local extension. In particular this justifies the divisions implicit in the inverse and the determinant formula without assuming any global even divisibility outside a chart.

## 4. The estimation and its bit complexity

Fix a probe tuple and an accepted chart, with selected augmentation \(W\) of width \(r\). On successful low-rank outcomes, insert the identity \(1[h=0]=2^{-r}\sum_{\mu}(-1)^{\mu\cdot h}\) into the \(t\) sum of (1). Then it is exactly
\[
 h(x)=2^{-r/2}\mathbb E_{s,\mu}
       (-1)^{F_x(s)+G_x(0)+
       {\rm Arf}\big(G_x(t)+G_x(0)+t^{\mathsf T} W h'
                         +s^{\mathsf T}t+\mu^{\mathsf T}h'\big)} ,
 \tag{4}
\]
where the Arf is in \((t,h')\), \(\mu\in\mathbb F_2^r\), and \(s\in\mathbb F_2^b\). The factor \(2^{-r/2}\) follows from the extended Gauss magnitude \(2^{(b+r)/2}\) and the normalization \(2^{-3b/2}\) in (1). Formula (4) includes \(r=0\), with no extra variable.

On every accepted chart use the bounded-degree extension in Section 3, including outside successful probe outcomes. On every rejected chart use zero. This produces an auxiliary function \(h_{\rm aux}(x;S,T,W_0)\) of absolute value at most one even on failures: on a single chart it is an average of signs times \(2^{-r/2}\), and the charts form a disjoint partition. For fixed \(x\) of low rank it equals \(h(x)\) except on probe outcomes of probability \(\le\rho\), costing at most \(2\rho\). For fixed \(x\) of high rank it is zero except with probability \(\le\rho\) and \(|h(x)|\le\rho\), so also costs at most \(2\rho\). These bounds hold uniformly in \(x\), even though all its small matrices may vary.

For each fixed set of probes, evaluate the mean of the auxiliary function by summing its fixed finite number of chart terms. For a chart-indicator bit \(I\) and sign bit \(p\),
\[
         I(-1)^p=\tfrac12\big((-1)^p-(-1)^{p+I}\big).
\]
Both exponents have bounded joint degree over \((x,s,\mu)\). One may enumerate \(\mu\) exactly or include it in the generated word. Evaluate the bit-extraction formula directly with matrix arithmetic modulo eight, and the small-matrix tests as written. To obtain the required low-degree integer lifts, either expand the fixed-degree ANFs (polynomially many monomials), or lift the explicit bounded-degree arithmetic expressions for the chart matrices by using integer addition in place of XOR before evaluating modulo eight. Do not replace a whole function by its canonical pointwise 0/1 lift when computing the determinant extension. By the [Viola parity-polynomial generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf), the average of each exponentiated bounded-degree polynomial is deterministically approximable by enumerating seeds of length \(O(\log N)\) for constant accuracy and degree, where \(N\) is the explicit input length. Set the internal accuracy according to the finite chart count and desired error. Enumerate the polynomially many probe tuples as well, each with equal weight. Only fixed \(r\le k\) occur, so the factors \(2^{-r/2}\) can be computed to adequate rational accuracy. When \(b=0\), the same formula uses empty matrices and simply averages a bounded-degree sign. With \(\rho\) and all internal errors chosen as a sufficiently small constant fraction of \(\epsilon\), this completes the real estimator in uniform polynomial bit complexity.

## 5. Fixed-direction affine supports, including moving translations

Allow \(\psi_z^L,\psi_z^R\) to have normalized amplitudes of magnitude \(2^{-n_L/2},2^{-n_R/2}\) on separate affine supports of dimensions \(n_L,n_R\). Their direction spaces are fixed; the translation vectors may each be bounded-degree Boolean functions of \(z\). The phase assumptions now hold in the supplied coordinates of the direction spaces. Restrict the joint support of the real Clifford matrix to pairs in these two affine supports. In intrinsic variables of the two states this restriction is a linear system with **fixed** binary coefficient matrix and bounded-degree right-hand side in \(z\). Gaussian elimination once, on that fixed matrix, produces a consistency residual \(R_*(z)\) and a particular solution of bounded degree on consistent parameters. Its formula can be evaluated even when inconsistent, using a fixed right inverse on the image and any extension of it. The homogeneous pair directions are fixed.

If consistent, parameterize surviving pairs by \(u\) of dimension \(\gamma\) in a complement, by row-only directions of dimension \(\alpha\), and by column-only directions of dimension \(\beta\). The cross phase has some fixed rank \(j\). Independent fixed basis changes put it into a perfect \(j\)-by-\(j\) block, treating the remaining row/column directions as additional uniform parameters along with \(u\). The two quadratic phases on the crossing variables still have bounded joint degree after these substitutions. The clipping multiplier on the newly normalized expression (1) is
\[
        2^{\,\gamma+\alpha+\beta-(j+b+n_L+n_R)/2}.
\]
It is at most one. The intrinsic projections give \(\gamma+\alpha\le n_L\), \(\gamma+\beta\le n_R\). Also \(\alpha+\beta-j\le b\): the row-only and column-only direction spaces are subspaces of the original two \(b\)-dimensional paired fibers, and restricting one perfect bilinear pairing to dimensions \(\alpha,\beta\) leaves rank at least \(\alpha+\beta-b\). Combining these three inequalities bounds the exponent by zero. No exponentially magnified estimation accuracy is needed even if the original affine supports are very small.

To impose consistency, multiply each averaged sign by a factor \((-1)^{w\cdot R_*(z)}\) with an additional independent uniform binary word \(w\) of the residual's dimension. Its mean is exactly the consistency indicator. For inconsistent \(z\), the particular-solution formula and low-rank chart estimator can simply run as a bounded formal extension, independent of \(w\); they contribute zero after the uniform \(w\) average. For consistent \(z\), the factor is one. The extra phase has bounded degree and can be included in the same Viola seed enumeration. The error bound follows as before, now using the prefactor of absolute value at most one. The factor is a nonpositive half-integer power of two; if extremely small one can round it to zero, or else compute it to a fixed rational accuracy in polynomial bit complexity.

For a coherent uniform sum \(\Psi=2^{-a/2}\sum_z|z\rangle\psi_z\), there is a useful extension of the readout interface. Project the affine support of the **global fixed Clifford** onto the pair of label registers \((z_{\rm out},z_{\rm in})\). The resulting affine relation projects surjectively to either register and has dimension \(a+\ell\). If \(\ell\) is bounded by a fixed constant, enumerate a parameter for the whole relation uniformly using its affine coordinates. Then
\[
 \langle\Psi,B\Psi\rangle
 =2^\ell\,\mathbb E_{(z',z)\text{ in the relation}}
                 \langle z',\psi_{z'}|B|z,\psi_z\rangle .
\]
The paired states in that expectation have fixed directions and affine label translations, and composing their slice descriptions with the relation's affine parametrization preserves bounded degree. The fixed factor \(2^\ell\) is harmless for fixed accuracy. The case \(\ell=0\) includes label-register preservation and any fixed affine permutation of it; it can also include nontrivial label-conditioned action on the data. This corollary does not allow unbounded coherent label mixing.

## 6. Complex states and Clifford circuits

For a vector \(\psi\), its realification \(\widehat\psi\) places real and imaginary parts on an added bit \(0,1\). A fixed complex Clifford circuit realifies to a fixed real Clifford circuit: \(H\) and CNOT extend trivially, the \(S\) gate is controlled \(XZ\) on the added bit (a product of CNOT and CZ), and a scalar \(e^{i\pi/4}\), when present in the usual exact phase specification, gives the real one-qubit Clifford \(HZ\) on it. Products realify homomorphically.

If \(p=b_0+2b_1\bmod4\), let \(\phi_0,\phi_1\) be the real full-support states with phases \(b_1\) and \(b_1+b_0\bmod2\), respectively. Then
\[
       \widehat\psi=2^{-1/2}
                \bigl(\phi_0\otimes|+\rangle+\phi_1\otimes|-\rangle\bigr).
\]
Each summand after normalization is a real quadratic phase state with full relative support on the original support times the additional bit. This has a fixed direction space and the same type of bounded-degree translations. Thus the real part of the overlap is a fixed sum of four real overlaps with weights \(1/2\), and the imaginary part is treated by additionally multiplying the realified observable by the negative of the \(90^\circ\) rotation on the added bit. All terms fit the real theorem; choose accuracy per term accordingly. This also applies when the complex phase is presented as a bounded-degree \(\mathbb Z/4\) polynomial with only linear odd coefficients in \(y\), since its low and high bits then have the specified \(y\) and joint degrees.

A genuinely noneigen example is the quartic-eigensign four-qubit Hadamard family in the preceding note, tensored with an independent \(|+\rangle\) and measured by \(H^{\otimes5}\). No conditional branch is an eigenstate because the fifth bit contributes \(\langle+|H|+\rangle=1/\sqrt2\). The average is \(5/(8\sqrt2)\), using the same fixed Hermitian readout. This example is not needed for the theorem.

## Prior scope and replay

The Clifford normal form is standard, e.g. [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125); [de Beaudrap–Herbert](https://quantum-journal.org/papers/q-2022-09-15-803/) give phase-aware stabilizer quadratic form algorithms. [Zhang–Zhang](https://doi.org/10.1103/PRXQuantum.6.010337) distinguish amplitude, sampling and additive Pauli evaluation at shallow magic depth; no claim here covers all of one of their general magic-depth classes. With an individual parameter specified, standard stabilizer evaluation suffices. The new issue addressed here is deterministic estimation of a uniform average of **signed** conditional overlaps, using the low-rank defect only at the nonnegligible scale and never assuming all parameter slices have identical supports or eigenvalues as stabilizer vectors after the readout. The previous conditional-eigenstate lemma in this repository gives a stronger (up to inverse-polynomial precision) conclusion with a much stronger promise.

Run the companion Python replay in normal mode. The checker tests the structured Gauss rank and magnitude, the small inverse chart and its off-promise handling, the parity regularization identity, affine clipping including inconsistent shifts, and the complex realification on small finite instances. The proof, not the finite replay, supplies the general estimation guarantee.
