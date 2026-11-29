# End-to-end bit bounds in the ordinary power chart of a cyclotomic forward law

The powerful basis and fast embedding operations of [Lyubashevsky–Peikert–Regev, *A Toolkit for Ring-LWE Cryptography*](https://eprint.iacr.org/2013/293.pdf), §§3 and 6, are established tools in general cyclotomic fields. Here the requested input and finite output are instead in the **ordinary univariate power and power-dual charts**. Even in this chart there is an end-to-end quasilinear bit bound, including construction of the modular polynomial and the embedding table. The cost is independent of the integral height of the cyclotomic polynomial and does not require any factor of the sample modulus. Exact conversions to the powerful charts are also available at the same cost for finite algebraic labels.

## 1. Result and input conventions

Let \(K=\mathbb Q(\zeta_M)\), where \(\zeta_M=e^{2\pi i/M}\), \(n=\varphi(M)\), and \(R=\mathbb Z[\zeta_M]\). The input conductor \(M\) is binary encoded. We include \(M=1,2\) with \(n=1\). Let \(p_j=\zeta_M^j\), \(0\le j<n\), and let \(d_j\) be the basis of \(R^\vee\) trace-dual to \(p_j\). A label is supplied in \(R^\vee/qR^\vee\) in this dual chart, or is stipulated to be independently uniform (once for the entire batch if shared). The sample modulus is an arbitrary supplied integer \(q\ge2\). Each row uses supplied or independently uniform \(A_i\in R/qR\) in the ordinary power chart, independent of the forward noise; all model choices are made before that noise. Only standard finite arithmetic on given labels is needed.

The continuous error in each row is an independent Gaussian across the real orthonormal canonical axes. Conjugate embeddings are paired using the \(\sqrt2\) convention, and both orthonormal axes of a complex pair have the same stipulated standard deviation. The positive widths are supplied and may differ by row and place within uniform bounds \([2^{-L_-},2^{L_+}]\), where \(L_-,L_+\ge0\). One can condition the entire batch on a **given** shared width profile. The reference response is
\[
       A_i s/q+E_i\bmod R^\vee .
\]
The finite observation is each of its \(n\) trace-dual coordinates, reduced modulo one and written as the floor-grid bin with \(b\) fractional bits. The output also includes the \(A_i\)'s. No inversion of this experiment is asked for. Quantizing in a different chart is a different mathematical output; we never change chart after rounding the continuous response.

**Theorem.** For \(J\ge1\) rows and \(P\ge1\), put
\[
 B=P+b+L_-+L_++\lceil\log_2(q+1)\rceil+
                            \lceil\log_2(Jn+2)\rceil+1.
\]
The finite forward batch has a classical randomized bounded-time generator with TV error at most \(2^{-P}\). Its total bit time, **including deterministic preprocessing from the conductor and modulus**, is \(\widetilde O(JnB)\), apart from reading the prescribed input width descriptions and converting them to dyadics. For exact positive rationals that conversion has quasilinear bit cost in the lengths read and working precision. For other width descriptions their certified evaluation cost is separate. Neither factoring \(q\) nor assuming a root of unity modulo \(q\) is necessary.

In addition, exact conversions between the ordinary and powerful integral charts of \(R/qR\), or between their corresponding trace-dual charts of \(R^\vee/qR^\vee\), are deterministic in \(\widetilde O(n\log(q+1))\) bit time from just \(M,q\). This includes the preprocessing in those exact finite conversions. The tilde hides polylogarithmic factors in the bit bounds and dimensions; it does not hide a power of the conductor, a basis conversion by dense matrices, or an integer coefficient-height term.

## 2. Exact modular preprocessing and dual multiplication

The factorization of the **conductor** fits a different complexity scale from that of \(q\). Trial division up to \(\sqrt M\) costs \(\widetilde O(n)\) since \(M\le2\varphi(M)^2\); the inequality follows by multiplying the prime-power factors of \(\varphi(M)^2/M\), each at least one except possibly the factor \(1/2\) at \(2\). Moreover the [Rosser–Schoenfeld totient bound, Thm. 15](https://projecteuclid.org/euclid.ijm/1255631807) gives \(M=\widetilde O(n)\). The time count is in the explicitly represented degree \(n\), not just \(\log M\).

Compute \(f=\Phi_M\bmod q\) with all ordinary coefficients kept modulo \(q\). The recurrence used next and fast repeated polynomial division modulo FFT-friendly primes are already in [Arnold–Monagan, *Calculating Cyclotomic Polynomials*, §2, Algorithms 1–2](https://www.cecm.sfu.ca/~monaganm/papers/CycloHeights.pdf). Here the division runs directly in the given coefficient ring, which may lack both the transform roots and inverses used in their FFT quotient. Starting with \(\Phi_1=X-1\), insert the prime factors of \(M\), with multiplicity. If the current index is \(m\), the identities are
\[
 \Phi_{pm}(X)=
 \begin{cases}
     \Phi_m(X^p)/\Phi_m(X), &p\nmid m,\\
     \Phi_m(X^p), &p\mid m .
 \end{cases}                                                       \tag{1}
\]
They follow by taking primitive \(p m\)-th roots and their \(p\)-th powers; in the first case the preimage also has precisely the primitive \(m\)-th roots. In the quotient case \(\Phi_m(0)=\pm1\), even for \(m=1\), so the quotient as a power series truncated at the known new degree is computable by Newton inversion and multiplication over \(\mathbb Z/q\). The numerator length is at most \(p\varphi(m)+1\le 2\varphi(pm)+1\). Exact polynomial convolutions over this ring are quasilinear in coefficient bits and degree: lift to nonnegative integers, use a packing width logarithmic in the possible coefficient bound, multiply, unpack, and reduce. Thus the entire recursion is \(\widetilde O(n\log(q+1))\) in bit time. Modular inverses of nonunits are never used; the only constant inverses in the series construction are \(1\) or \(-1\). No large integral coefficient of \(\Phi_M\) is constructed.

For a supplied \(s=\sum_j s_j d_j\bmod qR^\vee\), let \(u_k=\operatorname{Tr}(s\zeta_M^k)\bmod q\). The first \(n\) values are the \(s_j\). From \(f\) compute its reversed polynomial \(F(X)=X^nf(X^{-1})\), which has constant coefficient \(1\). The recurrence for all subsequent \(u_k\) follows from \(f(\zeta_M)=0\), and hence
\[
    \sum_{k\ge0}u_k X^k
      =\frac{F(X)\left(\sum_{j<n}s_j X^j\right)\bmod X^n}{F(X)} .
                                                                    \tag{2}
\]
Truncate this expression at degree \(2n-2\). The mean digit in dual coordinate \(j\) is \(\sum_{k<n}(A_i)_k u_{k+j}\bmod q\). This is one middle product with the reversed coefficient vector of \(A_i\), at \(\widetilde O(n\log(q+1))\) bit cost per row. Means are exact integer residues divided by \(q\); their representatives do not change the ideal torus output. This is the standard trace-adjoint recurrence used in the [general monogenic forward result](https://github.com/mxym/math/blob/b45e883e41fa3137f0a65ce168da6c2d741bdebe/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-monogenic-fast-trace-forward.md). The preprocessing conclusion here is that even its required input and reciprocals can be prepared at the quasilinear bit bound from just \(M,q\), without a split assumption on \(q\).

## 3. Exact charts in both directions

Factor \(M=\prod_\ell m_\ell\) into coprime prime powers. The integral powerful chart consists of \(\prod_\ell\zeta_{m_\ell}^{j_\ell}\), \(0\le j_\ell<\varphi(m_\ell)\), embedded via \(\zeta_{m_\ell}=\zeta_M^{M/m_\ell}\). For powerful to ordinary power, scatter the \(n\) given entries into an array of length \(M\) at indices \(\sum_\ell(M/m_\ell)j_\ell\bmod M\), and reduce the resulting polynomial modulo the monic \(f\) by reversed series division. The positions are distinct by the coprime CRT on the **conductor**. This is \(\widetilde O(M\log(q+1))\) bit time.

In the other direction scatter the ordinary power \(X^k\) into the full \(m_1\)-by-\(\cdots\)-by-\(m_t\) array at the tuple
\[
     \left(k(M/m_\ell)^{-1}\bmod m_\ell\right)_\ell .
\]
This again uses only the conductor, not the modulus \(q\). For a coordinate \(m_\ell=p^a\), write \(u=p^{a-1}\). In each axis fiber the indices \(e+(p-1)u\), \(0\le e<u\), fold to minus the sum of \(e+ju\) over \(0\le j<p-1\), by the prime-power polynomial. Each such axis pass touches at most \(M\) entries. Therefore the reverse algorithm also costs \(\widetilde O(M\log(q+1))\) bits and is exact, even when a prime of the conductor divides \(q\).

The corresponding changes of dual coordinates are the transposes of the reverse primal changes, by the trace pairing. These do not require materializing any dense matrix: a scatter transposes to a gather, the axis fold to a signed sum in the opposite direction, and each fixed convolution to the truncated convolution with reversed coefficients. Reversed polynomial division with precomputed reciprocal is such a composition of linear operations, so its transpose has the same asymptotic bound and only the same precomputed data. These formulas are identities over the integral charts and hence over every \(q\); one need not invert a matrix over an unfactored ring.

## 4. Stable real trace transport in the ordinary chart

In one ideal continuous draw denote the complex embedding values by \(g_h\) at unit indices \(h\bmod M\), and pad by zero at the other indices. For a conjugate pair, \(g_h=s_h(G_1+iG_2)/\sqrt2\) and \(g_{-h}=\overline{g_h}\) for independent standard real Gaussians \(G_1,G_2\) and the declared real-axis standard deviation \(s_h\). A real embedding simply uses \(g_h=s_hG_1\). Then
\[
                 X_j=\operatorname{Tr}(E\zeta_M^j)
                     =\sum_{h\bmod M} g_h e^{2\pi i h j/M}.           \tag{3}
\]
This is real. No root isolation, ill-conditioned Vandermonde inversion or conversion of a rounded vector occurs. The known complex units of order \(M\) are used only on the **real** side of the computation.

In [Bluestein's chirp formula](https://doi.org/10.1109/TAU.1970.1162132), put \(c_k=e^{\pi i k^2/M}\); then \(e^{2\pi i h j/M}=c_h c_j\overline{c_{j-h}}\). Precompute the chirps to absolute precision \(2^{-W}\) by reducing their rational angle fractions modulo two, and use one ordinary complex convolution of the resulting product array \(g_h c_h\) with the chirp array indexed by differences \(-(M-1),\ldots,M-1\). Products and convolution of dyadics can be done **exactly** over their working scales by packed integer multiplications, taking a real part after the last chirp. Thus there are no uncontrolled intermediate roundoffs. The chirp data and a row transform cost \(\widetilde O(M(W+L_++1))\) bit operations. If the ideal \(|g_h|\) are bounded by \(V\) and all chirps and input entries are within \(2^{-W}\), expanding each product of three factors gives error at most \(16M(V+1)2^{-W}\) in each coordinate. The same transform computes pre-rounding trace coordinates for the powerful chart, if requested, by selecting the corresponding exponents instead of \(0,\ldots,n-1\).

We spell out a bounded finite calculation to transfer this error to the entire batch. Apply Box–Muller with each ideal uniform coupled to a midpoint of its finite dyadic interval. If \(D=P+\lceil\log_2(16Jn+16)\rceil+8\), outside a batch event of probability less than \(2^{-P-4}\) every radial uniform lies in \([2^{-D},1-2^{-D}]\); its one-cell enlargement can use half this safety distance. On that interval the radial function and angle derivatives are bounded by \(C2^{2D}(D+1)\), with output magnitude at most \(C\sqrt{D+1}\) per scalar. With \(W+O(D+L_++\log(D+1))\) working bits, evaluating logs, square roots and trigonometric functions gives the required absolute \(2^{-W}\) accuracy after the width multiplication. In a capped calculation an endpoint failure may be given any finite output. The cost is quasilinear by [Brent, multiple-precision elementary functions](https://maths-people.anu.edu.au/~brent/pub/pub034.html); use rational argument reduction for the chirps and positive radial arguments for the logarithms. Here \(V\le C2^{L_+}\sqrt{D+1}\) on the stated good event.

There is a simple lower width bound for the individual coordinates, even for unequal place widths. The real linear functional in (3) has norm \(\sqrt n\) in the canonical orthonormal axes: each entry of the unit vector \(\zeta_M^j\) has complex modulus one, and its trace pairing is its Euclidean pairing with conjugation. Thus the true normal variable \(X_j\) has standard deviation at least \(\sqrt n\,2^{-L_-}\). Its fractional part has density bounded by \(1+2^{L_-}\), using the sum of absolute Gaussian Fourier coefficients and comparing it to a Gaussian integral. This bound is uniform in the prescribed mean (2) and in any permitted fixed profile. The probability of lying within distance \(\delta\) of one of the \(2^b\) circular bin boundaries is at most \(2^{b+1}\delta(1+2^{L_-})\).

Choose
\[
 W=P+b+L_-+L_+
          +\left\lceil\log_2\bigl(JnM(D+1)+2\bigr)\right\rceil+C_0
\]
for a fixed sufficiently large \(C_0\). The sum of the boundary probabilities in the batch at \(\delta=16M(V+1)2^{-W}\) is less than \(2^{-P-3}\). This coupling only uses unconditional single-coordinate boundary probabilities; neither independence of the final trace coordinates nor an estimate conditional on the Box–Muller good event is needed. Add each exact residue mean and apply the floor-bin operation by integer arithmetic on the resulting rational. If a uniform residue digit is needed, take a uniform fixed-length bit integer and apply the floor-map onto \(q\) bins, choosing \(\lceil\log_2 q\rceil+P+\lceil\log_2(16(J+1)n+16)\rceil+8\) bits. The per-digit bias is at most \(q\) divided by the number of equiprobable bit strings, and the batch error adds by coupling. This proves TV at most \(2^{-P}\) and the stated cost.

## 5. Scope and comparison

The powerful-basis arithmetic, trace duality, fast Fourier transform and the quotient identities are not novel separately. The point of this bound is the **end-to-end ordinary-power output**: construction of the modular polynomial (without its integer height), exact dual means at any modulus, and a finite-batch error budget without the field-evaluation guard linear in \(n\) from the general monogenic method. It also supplies exact conversion without a sample-modulus factorization for both finite label charts rather than assuming those representations have already been computed. We make no speed claim over a specialized implementation that already takes all data in the powerful basis, or over alternative well-conditioned charts.

This is continuous noise with a prescribed finite forward readout of the standard dual cyclotomic experiment. It does not generate discrete Gaussian stocks on arbitrary input ideals, reproduce an arbitrary real-observation decision oracle at comparable cost, or replace any quantum or hardness step of [Peikert–Regev–Stephens-Davidowitz](https://eprint.iacr.org/2017/258). All noise profiles and label inputs are given or independently stipulated, not inferred from observed data. The attached replay checks finite quotient and transposition identities and synthetic chirp and guard calculations, not a sampler implementation or cryptographic system.
