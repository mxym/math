# Quasilinear per-row finite-precision forward generation in a supplied monogenic field

In a standard dual Ring-LWE law the Gaussian is specified in the canonical embedding, while finite labels and a rectangular output grid may be specified in an integral basis of the codifferent. Computing all coordinates by a dense transform need not be paid for each new row. If a generator of the full integer ring is supplied, the entire continuous-to-finite forward step can instead be compiled using polynomial arithmetic. This works for noncyclotomic fields, arbitrary composite moduli, and arbitrary positive Gaussian widths at the real and complex places. It uses neither an inverse of a numerical Vandermonde matrix nor a splitting of the modulus.

The task is **generation from a completely supplied law**, including its stipulated label distribution (or supplied label). It gives no way of computing a label from a noisy row, no decision oracle, and no replacement of the lattice or quantum subroutines in a hardness reduction.

## 1. Statement and precise accounting

Let \(f\in\mathbb Z[X]\) be monic irreducible of degree \(n\ge1\). Write \(K=\mathbb Q(\theta)\) with \(f(\theta)=0\), and **promise** \(R=\mathcal O_K=\mathbb Z[\theta]\). Fix the trace-dual basis of \(1,\theta,\ldots,\theta^{n-1}\) on \(L=R^\vee\). Write
\[
                 \tau_k(z)=\operatorname{Tr}_{K_{\mathbb R}/\mathbb R}(z\theta^k),
                           \qquad 0\le k<n ,
\]
for the resulting coordinates. Thus the additive torus \(K_{\mathbb R}/L\) is \((\mathbb R/\mathbb Z)^n\) in this chart, and an exact \(q\)-torsion label is represented by its \(n\) integer numerators modulo \(q\).

Consider \(J\ge1\) rows to be generated. For each prescribed row, let \(A\) be a given ring coefficient or a fresh uniform element of \(R/qR\). A label \(s\in L/qL\) is stipulated or is drawn by the generator before producing the rows, for example uniformly once for the whole batch. The response is \(As/q+E\bmod L\). The error \(E\) in the real canonical Euclidean embedding is Gaussian with independent orthonormal real coordinates, with equal standard deviations within each complex place. The widths may differ across places and rows. Let \(R_0\ge2\) be a supplied integer upper bound on the root moduli of \(f\), and let
\[
                  2^{-L_-}\le s_v\le 2^{L_+}
\]
bound all the prescribed positive standard deviations of the errors, with integers \(L_\pm\ge0\). The notation \(s_v\) is unrelated to the label \(s\). The rectangular response map on the torus is the half-open floor grid
\[
               z\longmapsto \big(\lfloor 2^b \tau_k(z)\rfloor\bmod 2^b\big)_{k<n},
                         \qquad b\ge0 .
\]
Take the same map in the reference experiment; we do not approximate the continuous law in TV by an atomic one.

**Theorem.** Given a requested batch error \(2^{-P}\), \(P\ge1\), precompute a single table from \(f,q\) and the common precision request. This table is independent of the rows, widths, center labels and Gaussian draws. After this table, the \(J\)-row finite forward generator has TV error at most \(2^{-P}\) with bit complexity
\[
        \widetilde O\!\left(
             Jn\,\big[P+b+\log q+L_-+L_++n\log(2R_0)+\log(Jn+2)\big]\right),       \tag{1}
\]
in addition to reading the width descriptions and producing the **declared** label inputs if they are not supplied or uniform. For (1) the widths can be specified by already-rounded working-precision dyadics or as exact rationals, with a cost quasilinear in their total supplied bit length for converting them. More generally the cost of approximating any other supplied width description must be counted separately. The fixed table uses \(O(n\log(n+2))\) polynomial coefficients, each of polynomial bit length in the stated quantities and the encoding of \(f\), and can be computed in deterministic polynomial bit time. The quasilinear per-row bound includes simulating the standard Gaussian scalars to the required finite precision and bounded-time generation of any fresh uniform \(A\). It requires no numerical bound on the separation between different embeddings; that separation can affect the deterministic one-time root labeling and isolation. The tilde suppresses polylogarithmic factors in the positive size parameters.

The mathematical distinction is between a dense, \(\Theta(n^2)\)-arithmetic row transform and \(\widetilde O(n)\) arithmetic, with an explicit bit guard and joint output guarantee. In particular as \(P+b\) dominates the height guard, one pays quasilinearly in the number of requested output bits per row, rather than multiplying that count by \(n\) to apply a dense matrix. At small requested precision the field-height guard in (1) can dominate, and the statement does not claim subquadratic bit time in \(n\) alone or optimal preprocessing. No assumption or test of maximality for a general presented order is included.

## 2. The exact modular mean costs one series extension and one middle product

The reciprocal \(Q(T)=T^n f(1/T)\) has constant term one. Put
\[
          u_i=\operatorname{Tr}(s\theta^i)\bmod q,\qquad
          U_0(T)=\sum_{i<n}u_i T^i .
\]
Here the provided label is used only in its trace coordinates. For \(i\ge n\) the sequence \(u_i\) obeys the recurrence with characteristic polynomial \(f\), since \(f(\theta)=0\). Therefore
\[
          U(T)\bmod T^{2n-1}
            = (Q(T)U_0(T)\bmod T^n)\,
                       (1/Q(T)\bmod T^{2n-1}) \bmod T^{2n-1}.               \tag{2}
\]
The reciprocal on the right is precomputed modulo \(q\). It exists even if \(q\) is even or ramified. Newton doubling \(V\mapsto V(2-QV)\) is valid over any commutative ring with \(Q(0)=1\), since the new residual is the square of the old one. For \(A=\sum_{j<n}a_j\theta^j\), the integer numerator of the \(k\)-th mean coordinate is
\[
   \operatorname{Tr}(As\theta^k)\bmod q
      =\sum_{j<n}a_j u_{j+k}
      =[T^{n-1+k}]\left(\sum_{j<n}a_j T^{n-1-j}\right)U(T)\bmod q .       \tag{3}
\]
Hence the per-row cost of applying the known label is \(\widetilde O(n\log q)\) bit operations, using integer convolution followed by reductions modulo \(q\). One implementation packs the coefficients into blocks of \(O(\log q+\log n)\) bits, uses quasilinear integer multiplication, then unpacks. Signed real and imaginary coefficient calculations below can likewise use four ordinary signed products (or separate positive and negative parts); no root of unity is assumed modulo \(q\). If a mean representative changes by a multiple of \(q\) before division by \(q\), the grid output is unchanged exactly.

## 3. The real Gaussian-to-trace map is a transposed moment transform

Let \(\alpha_a\) be the roots of \(f\), one for each embedding with conjugate roots listed in pairs, and write \(e_a\) for the corresponding coordinate of \(E\). At a real place \(e_a=s_a N_a\); in a complex pair take \(e_a=s_a(N_a+iN'_a)/\sqrt2\), \(e_{\bar a}=\overline{e_a}\) with independent real standard \(N_a,N'_a\). This is precisely the Euclidean convention with both complex coordinates counted. The trace coordinates are the coefficients through degree \(n-1\) of
\[
   \sum_{k\ge0}\left(\sum_a e_a\alpha_a^k\right) T^k
       = \sum_a\frac{e_a}{1-\alpha_aT}
       = \frac{P_e(T)}{Q(T)} .                                            \tag{4}
\]
For each node \(v\) in a balanced binary tree of the embedding list, precompute \(Q_v=\prod_{a\in v}(1-\alpha_aT)\). The numerator for the singleton is \(e_a\); combine two children by \(P_v=P_{v_1}Q_{v_2}+P_{v_2}Q_{v_1}\). At the root, multiply by the exact, precomputed integer series \(1/Q\bmod T^n\). All constants of series being inverted are one. There is no \(\alpha_a-\alpha_{a'}\) in a denominator. Numerical clustering does not enter the row calculation. The total degrees per layer are \(O(n)\) and the number of layers is \(O(\log(n+1))\).

Here are precision details for (4). On the event \(\max|e_a|\le M\), an intermediate product or numerator has \(\ell^1\) norm at most \(2n(M+1)(1+R_0)^n\). The integer coefficient of \(T^k\) in \(1/Q\) is a sum of \(\binom{n+k-1}{k}\) products of \(k\) roots. Its magnitude for \(k<n\) is bounded by \(2^{2n}R_0^n\). This gives the same form of bound for all coefficients and \(\ell^1\) norms, including the final multiplication (with a possibly larger universal constant in the logarithm). A conservative rounded-arithmetic estimate suffices: for \(\ell^1\)-norms bounded by \(B_0=(8R_0)^{4n}(1+M)\), two input errors at most \(u\le1\) make the error before rounding of a multiplication at most \((2B_0+1)u\). Addition adds the two errors; rounding each real and imaginary coefficient incurs \(\ell^1\) error at most \(4n2^{-W}\). Including the precomputed product tree and the numerator tree, depth is \(O(\log(n+1))\). Thus with working fractional precision
\[
       W\ \ge\ H+O\!\left(\log(n+1)
                [n\log(2R_0)+\log(1+M)+\log(n+1)]\right),                \tag{5}
\]
all intermediate errors stay below one and the final absolute error in every real output coordinate is below \(2^{-H}\). This follows by induction over the layers of the finite circuit; input approximations to the roots and the \(e_a\)'s can be made a constant number of bits more accurate than \(W\). Taking real parts does not increase the error. The integer bits also fit \(O(W+\log B_0)\). Multiply fixed-point coefficient vectors exactly first (signed integer convolution) and round the output polynomial back to the working precision before the next layer. Since each layer has total degree \(O(n)\), this is \(\widetilde O(nW)\) bit work. Precomputing the \(Q_v\) and a certified ordering of their roots can use ordinary deterministic polynomial-time complex root isolation and refinement; [Pan's root approximation theorem](https://doi.org/10.1006/jsco.2002.0531) is one classical source. The integer reciprocals can be precomputed exactly with their bounded coefficient heights or modulo \(q\) as indicated.

The transform in (4) is the standard transposed Vandermonde operation (see [Bostan–Schost, §3](https://mathexp.eu/bostan/publications/BoSc04.pdf)); neither fast rational power series nor transposition is claimed to be new. [LPR's Toolkit, §§6.1–6.3](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf) already uses a trace-adjoint change of coordinates and efficient Gaussian operations in cyclotomic fields, using a different integral basis. We do not claim improvement over efficient special cyclotomic charts. Our assertion is the field-general **monogenic** forward compilation, exact over all moduli for (2)–(3), with a rigorous protective bit budget for a full prescribed output batch, not an arithmetic-circuit speedup abstracted from precision.

## 4. A norm bound gives a dimension-free boundary guard at each output coordinate

Variance in coordinate \(k\) has the useful exact expression
\[
             \sigma_k^2=\sum_a s_a^2|\alpha_a|^{2k}\ \ge\ n\,2^{-2L_-}.
                                                                            \tag{6}
\]
For a complex pair the two real normals contribute \(2s_a^2|\alpha_a|^{2k}\) in total. In degree greater than one, the nonzero algebraic integer \(\theta\) has \(|N_{K/\mathbb Q}(\theta)|\ge1\), so AM–GM gives the inequality in (6). For \(n=1\) only \(k=0\) is needed, and the claim is immediate, also when \(\theta=0\). Thus a high-dimensional condition number, or a nearly singular joint covariance in this chart, does not cause concentration of a coordinate at a grid boundary. Only the coordinate inequalities are used for a union bound; no independence is assumed between the trace coordinates.

For a one-dimensional Gaussian of standard deviation \(\sigma\), the density of its fractional part is bounded by \(1+1/(\sqrt{2\pi}\sigma)\), by comparing the positive absolute Fourier sum with its integral on the positive half-line. This remains true after any prescribed mean translation, including (3) divided by \(q\). The measure of the union of intervals within distance \(2^{-H}\) of the grid boundaries is at most \(2^{b+1-H}(1+2^{L_-})\). Consequently
\[
                      H=P+b+L_-+\lceil\log_2(Jn+1)\rceil+6               \tag{7}
\]
makes the sum of these probabilities over all rows and coordinates at most \(2^{-P}/8\). Evaluate the floor exactly on the dyadic approximate Gaussian plus the rational mean. The two floors of the true and approximated samples agree when the true coordinate is outside this boundary set and (5) holds.

For completeness, all scalar Gaussian inputs may be coupled with the ideal real draws by the usual two-uniform Box–Muller map. Put \(K_0=P+\lceil\log_2(16Jn+16)\rceil+5\). Couple each uniform to the center of its finite dyadic cell using the initial bits. Except with total probability at most \(2^{-P}/8\), the radial uniforms belong to \([2^{-K_0},1-2^{-K_0}]\). On that interval, and a one-cell enlargement if the cell is sufficiently small, the two Box–Muller outputs are of size \(O(\sqrt{K_0+1})\) and their derivatives are bounded by \(O(2^{2K_0}(K_0+1))\). Indeed \(d\sqrt{-2\log u}/du=-1/(u\sqrt{-2\log u})\), and the angular derivative only costs a constant times the radius. Thus \(W+O(K_0+L_++\log(K_0+1))\) uniform bits, followed by elementary-function evaluation with the same order of guard bits, suffice for absolute \(2^{-W-O(1)}\) error after multiplying by the supplied widths. One can return any designated finite output on declared rounding or truncation failures (and use a fixed finitely bounded calculation in all cases). This accounts for \(M=O(2^{L_+}\sqrt{K_0+1})\) in (5). [Brent's multiple-precision elementary-function algorithms](https://maths-people.anu.edu.au/~brent/pub/pub034.html) give the needed quasilinear bit cost, using ordinary argument reduction on the positive dyadic inputs for logs. Rounding a supplied width additionally needs \(W+O(\log(K_0+1))\) absolute fractional bits because only the normal magnitude multiplies its error.

For fresh uniform labels and coefficients, collect the \(N\le(J+1)n\) independent residue digits needed. If \(N=0\), skip this step. Interpret them as the base-\(q\) digits of a single uniform integer in \([0,q^N)\). To generate it to high accuracy in bounded time, take a uniform \(B\)-bit integer \(U\) and output \(\lfloor q^N U/2^B\rfloor\), where \(B=\lceil\log_2(q^N)\rceil+P+8\). The number of bit strings giving each possible integer differs from \(2^B/q^N\) by at most one, so the total variation error is at most \(q^N2^{-B}\le2^{-P}/256\). Base-\(q\) digit extraction by divide and conquer uses powers \(q^{\lfloor N/2\rfloor}\) and recurses on quotient and remainder. The powers can be computed by binary powering (and reused at any repeated size), and the sum of the binary lengths at each extraction layer is \(O(N\log q)\). Fast integer division and multiplication give total bit cost \(\widetilde O(N\log q+P)\). This avoids a multiplicative \(P\log q\) term from separately capping rejection loops. It works just as well when the label is supplied and only the coefficients need fresh uniform digits.

The root approximations are deterministic. Sum the normal-uniform truncation probability, the boundary probabilities and the uniform-residue coupling error. On the remaining event every bit in the generated finite output equals the reference output under the coupling, giving a total error below \(2^{-P}\). The argument also applies conditional on a supplied shared mixing parameter whenever the widths and their approximation algorithms obey the same bounds uniformly; it does not replace shared widths with fresh ones. Neither this finite-output argument nor the speedup says that an arbitrary measurable real-coordinate distinguisher from a reduction has a finite approximation of comparable complexity. For a nonmonogenic field with a general basis, an additional (possibly dense) conversion is necessary; no corresponding complexity claim is made.
