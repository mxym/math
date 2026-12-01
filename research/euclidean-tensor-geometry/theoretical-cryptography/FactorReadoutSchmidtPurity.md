# Exact operator-Schmidt screen for a separable readout approximation

Here the object being compressed is the **physical one-bit readout operator**, not the wavefunction. No coordinate truncation or pure-state trace distance is used. After pulling back exactly through the last four true banks, ask whether that operator could be approximated in operator norm to $.05$ by at most eight arbitrary product-operator terms across a useful cut. The factors may be completely non-coordinate, and the test even ignores the cost of storing or applying each factor. The gate-only diagnostic rejects this structural target on both actual frozen words.

## The partition and accuracy contract

For the actual even-depth alternating Fourier frame, pull back $Z_t$ through the last four banks to $O=V^\top Z_tV$. Here $V$ is exactly that suffix, and $t=\lfloor n/2\rfloor$. At the resulting cut, the preceding bank consists of disjoint triples. A natural separable representation splits into **balanced groups of whole triples of that preceding bank**, so that the next backward bank does not itself split one of its gates over the two sides. Take any such unordered balanced split $A|B$: two triples versus three on 15 wires, or three versus three on 18. There are ten distinct candidates in each case. This is a bounded layout family specified before computing the answer, not a claim about every bipartition or arbitrary nonlocal change of tensor product.

The implementation target is
\[
 \widetilde O=\sum_{j=1}^r L_j\otimes R_j,\qquad r\le8,\qquad
 \|O-\widetilde O\|_{\mathrm{op}}\le .05.
\]
For Hermitian approximants the norm condition is precisely a uniform bias guarantee at that cut for all possible input states. In particular it would preserve the one physical outcome for the actual unchanged prefix. We do **not** require the factors to be Pauli monomials, local on either side, sparse, Hermitian individually, or known ahead of time. The small contraction-rank criterion deliberately gives the candidate arbitrary and free side factors. In a practical compressed-state scheme their memory and arithmetic would have to be charged as well.

## Schmidt purity supplies a rigorous necessary test

Use the normalized Hilbert–Schmidt product $\langle A,B\rangle=2^{-n}\operatorname{tr}(A^\dagger B)$. The real Pauli monomials $X^aZ^b$, in that order with no additional complex phase, form an orthonormal basis for this product. Label each Pauli coefficient by its restrictions to $A,B$, forming a coefficient matrix $C$ in the product bases. The singular values $s_j$ of $C$ are exactly the operator Schmidt values and are independent of the local operator bases. Because $O$ is a unitary conjugate of $Z_t$, $\sum_j s_j^2=1$.

Any sum of $r$ product operators has coefficient rank at most $r$. The best possible retained normalized Hilbert–Schmidt mass among such approximants is $\sum_{j\le r}s_j^2$, by singular-value truncation. Let
\[
 p=\sum_j s_j^4=\operatorname{tr}((CC^\dagger)^2).
\]
Cauchy–Schwarz gives $\sum_{j\le r}s_j^2\le\sqrt{rp}$. The normalized Hilbert–Schmidt norm is bounded by the ordinary operator norm, so an exact lower bound is
\[
 \|O-\widetilde O\|_{\mathrm{op}}\ \ge\ \sqrt{1-\sqrt{rp}}
 \quad\text{when }rp\le1 .
\]
Thus uniform $.05$ requires $rp\ge(399/400)^2$. This is a lower bound for **arbitrary** side functions at the fixed tensor split, not just dropping a specified subset of Pauli coefficients. It never uses the frozen prefix state, output bias, or a numerical approximate singular-value decomposition.

## Computing the exact moments

Build the true four-bank observable from its sparse dyadic Pauli coefficients. For a computational CCZ on one triple, conjugating a Pauli with flip part $a$ multiplies it by the binary phase derivative of $x_1x_2x_3$ in direction $a$. If the local flip part is zero, conjugation changes nothing. Otherwise the derivative is one at precisely the two labels $111$ and $111+a$; its Walsh coefficients are $1/2$ at zero, $(-1)^{1+|s|}/2$ on each nonzero $s$ with $s\cdot a=0$, and zero otherwise. This gives an integer update with a shared extra denominator two. For a reflected gate, swap shift and modulation axes with the Hadamard. The two $X^a Z^b$ convention signs cancel because the changed label is orthogonal to the conserved local one. Skip gates in a bank which are disjoint from the entire current support; gates within that bank are themselves disjoint.

For each split assemble the resulting coefficient matrix as sparse integer numerators with a common denominator $D$. Multiply its smaller-sided row Gram exactly, and sum the squares of its entries divided by $D^4$. These integer operations cannot overflow in the tested range: a row inner product is bounded in magnitude by $D^2$, and the sum of squared entries is at most $D^4\le 2^{60}$. This finite readout diagnostic can hold more sparse coefficient records than a single primal vector; it is **not** advertised as a memory-saving simulator itself.

| Frozen width/depth | Nonzero coefficients of $O$ | Largest exact purity over the ten balanced whole-bank splits | Lower norm error for eight terms, for every such split |
|---|---:|---:|---:|
| 15 / 16 | 159,137 | $8246673/67108864$ | $>.0921$ |
| 18 / 10 | 210,985 | $3394261/33554432$ | $>.3168$ |

Even the most favorable purity violates $8p\ge(399/400)^2$ exactly. The necessary ranks for this certificate on the respective best candidate cuts are at least 9 and 10. This is not evidence that either of those ranks actually suffices. The low-rank alternative is stopped before any whole-word benchmark.

The result does not constrain a fixed-input error cert that can exploit cancellations in the actual expectation, different products of physical subsystems, a nonseparable representation, or larger ranks. There is no lower bound here on the actual single-bit error of a specific algorithm, nor a P vs BQP conclusion.

Run **python3 verify_factor_readout_schmidt_purity.py** with NumPy and SciPy. It independently verifies the sparse adjoint against direct modular local-matrix multiplication and the sparse Gram against a dense coefficient Gram in 24 small signed cases, then reconstructs both actual gate tables for the exact finite test. It never obtains the complete frozen state or the exact frozen bias.
