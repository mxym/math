# Exact nonflat autocorrelation queries for the actual first two banks

The actual all-plus input and the first two CCZ matching banks support a compact **left-boundary contraction**, even for a Pauli shift touching every physical wire. This uses the real nonflat amplitudes, not a flat phase ansatz, a per-wire coloring, a feedback restriction, or a pure-state truncation. The construction gives an independent, no-state-array exact calculation for the same physical output after the first four true banks of each frozen word. It does **not** compute the complete depth-16 or depth-10 endpoints.

## The exact two-bank source and local pin reduction

Work in the full X chart at the cut after the first two alternating-frame banks. Let $A$ be the first computational CCZ matching and $B$ the next reflected one. With mathematical $n=3m$, applying the full Hadamard to the two-bank state gives
\[
 \psi(x)=(-1)^{f_B(x)}\prod_{G\in A}\phi(x_G),\qquad
 \phi(z)=\frac{(-1)^{1+|z|}}4\big(1-4\mathbf1_{z=0}\big),
\]
where $f_B$ is the XOR of the $B$ triple products. The six-versus-two Fourier values of one real CCZ cube give $\phi(0)=3/4$ and numerators $\pm1$ elsewhere. Thus this is the genuinely normalized nonflat pure state from the actual all-plus preparation.

For an arbitrary Pauli shift $a$ and phase $b$ in this chart, evaluate
\[
 M(a,b)=\langle\psi|X^aZ^b|\psi\rangle
 =\sum_x (-1)^{b\cdot x}\psi(x)\psi(x+a).
\]
If $a\cdot b=1$ it vanishes by antisymmetry. For the other queries, the product of the local source signs is the single constant $(-1)^{|a|}$. The remaining source factor on each triple $G$ reduces to:
\[
 \begin{cases}
   1+8\mathbf1_{x_G=0}, & a_G=0,\\
   1-4\mathbf1_{x_G=0}-4\mathbf1_{x_G=a_G}, & a_G\ne0 .
 \end{cases}
\]
In the first case the two exceptional labels coincide, so the squared weight is $1+8\mathbf1$; in the second they are disjoint, so their product vanishes. There is no bound on the support or Hamming weight of $a,b$.

Expand these factors over the $A$ triples. A branch pins some entire source triples at explicit labels and leaves all other variables free. Its residual sign is $(-1)^{b\cdot x+f_B(x)+f_B(x+a)}$, which is a product over the **other** matching's disjoint triples $B$. Thus each branch's signed sum is the product of $m$ tiny local integer sums, one per $B$ triple, restricted by the appropriate subset of source pins. For a query, tabulate all $3^3=27$ mask-and-value choices per $B$ triple using only eight labels of that triple. This contracts the exact full-space cross terms, not independent samples of the two arms.

If $m_0$ source triples have zero local shift and $m_1=m-m_0$ have nonzero local shift, the calculation streams $2^{m_0}3^{m_1}$ branches, each with at most $m$ table lookups, and divides the signed result by $16^m$. The exact arithmetic has $O(n)$-bit numerators (even summing all unsigned bounds gives at most an exponential with constant exponent per triple); mask/table storage and a depth-$m$ stack are polynomial in $n$, not a state of length $2^n$. This does not need pair-linearity beyond being two perfect matchings. In particular it handles arbitrary high-weight Pauli queries from a subsequent operator on the cut. A sum of $L$ such queries can be executed at this cost times $L$; the result says nothing about a long suffix having only a few $L$.

## Actual-prefix measurements

With the specified target $t=\lfloor n/2\rfloor$, pull back the actual physical final Z measurement through just banks 4 and 3 of the first four true banks. In the alternating frame this has 25 nonzero Pauli terms for both actual tables, exact from the disjoint triple derivatives. Transform each into the X chart at the cut after bank 2 and use the algorithm above. No dense source or shorter target-path state is required.

| Original frozen width/depth | All-wire X-chart shift moment after bank 2 | Physical bias **after the first four actual banks** | Source-pin leaves for that four-bank readout |
|---|---:|---:|---:|
| 15 / 16 | $-13/1024$ | $347/2048$ | 2,298 |
| 18 / 10 | $9/2048$ | $697/4096$ | 4,596 |

These are true physical biases for the stated short-prefix measurements, not predictions of the full frozen endpoints. The leaf count is not a wall-clock speed ratio. It does show where dense source evolution can be avoided exactly in a fixed-input contraction: the full word would still need an efficient nontrivial representation of the much longer suffix at that same cut. No such representation is supplied here, so no full benchmark or acceleration is claimed.

Run **python3 verify_factor_nonflat_prefix_autocorrelation.py**. The checker compares 216 independent exact Pauli queries with directly evolved small source vectors and 36 small readouts against original-frame integer Walsh evolution. For the actual larger prefix data it also verifies every queried term with an independent two-arm expansion: expand the *amplitudes* into $2^m$ source-pin terms, refactor each arm over $B$ blocks, and form their product matrix elements. That larger cross-check still never obtains a dense frozen state, an original frozen endpoint, or an approximate error bound. The result is not a resolution of P vs BQP.
