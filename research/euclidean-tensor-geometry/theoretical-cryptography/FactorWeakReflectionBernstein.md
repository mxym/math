# A real-precision boundary for weak reflection channels
**Scope.** A finite falsification of an archimedean strategy: compute true readout values for small reflection-retained subcircuits, and supplement them with approximate real readouts of weakly activated channels. Could the full circuit's physical bias then be certified to 0.05 without contracting the full reflection set? This tests only what follows from those observation data, not what one could compute using additional information from the full gate table. No low binary digits or single-Pauli-path sampling is used.

In the exact alternating Fourier frame, keep every Z-basis bank and mark the individual X-basis CCZ reflections \(R_g\). For each marked location replace its channel by
\[
                  \mathcal E_p=(1-p)I+p\,\operatorname{Ad}_{R_g}.
\]
On real \(0\le p\le1\) this is an actual trace-preserving positive mixture of two complete quantum channels. With \(d\) even the original single-bit physical readout is \(Z_t\) in this frame and the all-plus input is unchanged. Reflections in the final bank disjoint from the target can be removed exactly even in the channel version. Denote by \(b_S\) the physical bias when precisely the marked gates in \(S\) are retained. This is a real circuit bias, not an individual signed term of that bias. With \(r\) marked locations,
\[
 f(p)=\sum_{S\subseteq[r]}p^{|S|}(1-p)^{r-|S|}b_S
      =\sum_{j=0}^r {r\choose j}p^j(1-p)^{r-j}\bar b_j,
 \qquad f(1)=b_{[r]}.
\]

## The low-activation queries really are cheap
With no marked gates retained the data have flat computational magnitudes, so the bias is zero. With a single reflected gate, the bias is still zero if that gate does not touch the target \(t\), since every other operation is diagonal and commutes with \(Z_t\).

If the sole retained reflection uses the triple \(\{t,u,v\}\), absorb all preceding diagonal gates into one Boolean cubic phase \(F(x)\); the later diagonal gates commute with the observable. The exact adjoint is
\[
 R_g Z_t R_g=Z_t(I-2\,|--\rangle\langle--|_{uv}).
\]
Expanding the two-wire projector and using the flat norm gives the exact bias
\[
  \tfrac12\left(E_{e_u}+E_{e_v}-E_{e_u+e_v}\right),\qquad
 E_a=2^{-n}\sum_x(-1)^{x_t+F(x)+F(x+a)} .
\]
Every indicated derivative of a cubic polynomial is quadratic at most. Thus these data need at most three binary quadratic Gauss sums per single-gate query, without a full state. A constructive exact calculation pairs off any nonzero quadratic coefficient; writing that part as \(x_i x_j+x_i L_i+x_j L_j+Q\) sums those two variables to \(2(-1)^{L_i L_j+Q}\). Continuing to a linear or constant phase gives the answer in polynomial time. This supplies a genuine favorable construction cost for the empty and first-order data rather than granting a full simulation for those queries.

## Small exact pair with a high-activation separation
Use the nine-wire affine plane and label the four triple matchings by their direction coefficients \((1,0),(0,1),(1,1),(1,2)\). Use the two six-bank words
\[
     A=(0,2,3,1,0,1),\qquad B=(0,3,2,3,0,1)
\]
with target \(t=4\). Both have true perfect matchings and are adjacent-pair-linear, and use identical final two matchings. The sole surviving target reflection in the last bank and the two previous full X banks give seven marks. Both empty circuits and **all seven** single-mark circuits have bias exactly zero in **both** words, independently verifiable by the preceding quadratic rule. The actual Bernstein values are:

| retained marks \(j\) | \(\bar b_j\), \(A\) | \(\bar b_j\), \(B\) |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | \(1/168\) | \(1/84\) |
| 3 | \(1/140\) | \(17/560\) |
| 4 | \(-3/1120\) | \(137/2560\) |
| 5 | \(-95/3584\) | \(21/256\) |
| 6 | \(-1823/28672\) | \(207/1792\) |
| 7 | \(-4049/32768\) | \(83/512\) |

These are physically realized coefficients, not independently assigned polynomial parameters. In particular the two true biases at \(p=1\) differ by \(9361/32768>0.28\).

There is also a uniform real-error certificate on the entire weak interval, not just at a numerical grid. Substituting \(p=\alpha x\) in a degree-\(r\) Bernstein representation gives new coefficients
\[
  b'_k=\sum_{j=0}^k {k\choose j}\alpha^j(1-\alpha)^{k-j}\bar b_j .
\]
This identity is binomial thinning with exact coefficients. On \(x\in[0,1]\) the basis weights remain nonnegative and sum to one, so the maximum absolute coefficient of the difference bounds its value uniformly. At \(\alpha=1/4\) the verified bound is
\[
       \sup_{0\le p\le1/4}|f_A(p)-f_B(p)|
                \le {5696761\over536870912}<0.012 .
\]
Consequently an oracle with absolute error \(0.006\) on that interval can legally give the *same* answer for the two instances, even with arbitrary adaptivity or arbitrarily many queries: at each query use the midpoint of the two actual values. Together with the exactly identical empty and single-retention data, this still cannot certify the original bias to 0.05 for both. Exact analytic access at all weak parameters, higher precision, retaining enough marks, or use of additional gate structure is not excluded. The result is not an information bound against estimators that read and exploit the full distinct gate tables.

## Verification and stopping condition
The verifier calculates all \(2^7\) whole subcircuit biases only on each of the two nine-wire controls and independently checks the two complete endpoints in the ordinary physical frame using integer Walsh transforms. It certifies every low-activation value with the quadratic Gaussian rule and the weak interval with exact rational Bernstein coefficients. Fifty-six independent brute quadratic checks and sixteen other small gate words cross-check the inexpensive rule. Since even exact first-order information plus the stipulated real observations cannot reach the target error, the strategy is stopped at the small model without full-state runs of either frozen benchmark. No timing, speedup, or P versus BQP conclusion is claimed.
