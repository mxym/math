# All-width Gaussian mass and sampling on prime-power cyclotomic trace lattices

We give a classical polynomial-bit subroutine for supplied Gaussian **forward** laws on the canonical integer-ring and codifferent lattices of a prime-power cyclotomic field. The prime can grow, the center is supplied, and there is no lower bound on the spherical widths. The algorithm also handles arbitrary unequal diagonal widths in the underlying root coordinates. A second, positive Gaussian-mixture argument then provides the widened sample stock in the classical stage of [Peikert–Regev–Stephens-Davidowitz, §6 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) for these particular supplied lattices, without an oracle for those Gaussian draws.

The lattices here are the integer ring, its codifferent, and their rational multiples. This is not sampling on arbitrary fractional ideals of the field or an algorithm to learn any unknown parameters. The result concerns known forward measures and does not remove the distinction between a decision oracle and the outer quantum reduction.

## 1. Statement and relation to earlier work

For \(N\ge2\), let \(H=\mathbf1^\perp\subset\mathbb R^N\), \(A=H\cap\mathbb Z^N\), and \(A^*=\Pi\mathbb Z^N\), where \(\Pi\) projects orthogonally onto \(H\). Given \(c\in\mathbb Q^N\cap H\), positive rational \(s_i^2\), and \(P\ge1\), let
\[
 L(x)=\sum_{i=1}^N(x_i-c_i)^2/s_i^2,\qquad
 Z_\Lambda=\sum_{x\in\Lambda} e^{-\pi L(x)} .
\]
For either \(\Lambda=A\) or \(A^*\), there is a deterministic approximation to \(\log Z_\Lambda\) within \(2^{-P}\), and a randomized sample within TV \(2^{-P}\) of the normalized weights, in bit time polynomial in \(N,P\) and the total binary input length. This includes widths exponentially large or small and unbounded width ratios in binary input size. The same conclusions hold for a supplied rational translate of either lattice. Only centers of the corresponding known affine hyperplane are needed; a general center may first be projected onto that hyperplane in the supplied diagonal inner product, retaining the constant squared distance for the normalizer.

Consequently for any prime \(p\), any \(a\ge1\), and \(K=\mathbb Q(\zeta_{p^a})\), we can evaluate the log mass and sample the full canonical spherical law on the supplied \(R=\mathbb Z[\zeta_{p^a}]\), \(R^\vee\), or a supplied positive rational multiple of either. This is uniform also when \(p\) grows. The same computation covers the direct sums of diagonal metrics in the root-coordinate decomposition below.

[Lattice sampling on root lattices and cyclotomic fields is established: Espitau–Wallet–Yu, current ePrint 2023/1654, §§2 and 7](https://opencryptology.org/2023/1654/versions/20260428T172000Z.pdf) give the trace-lattice identifications, the path/decoding Gram matrix explicitly (p. 8 and Table 2), and efficient samplers above specified smoothing widths (e.g. Theorem 29). [Xiao–Yu–Bi](https://doi.org/10.1587/transfun.E101.A.1880) use subset-sum dynamic programming for orthogonal lattices at a stated broad width and with modulus-dependent cost. We do not claim their root model, path basis, or dynamic programming idea as new. Here the new scope is arbitrary diagonal widths and known centers, a certified **relative mass** calculation without a smoothing lower bound, and an application of that mass calculation to a supplied widened law. The quasi-linear algorithms in the broad regime need not be matched. The earlier [tower-invariant ideal decomposition](ring-lwe-tower-invariant-gaussian.md) has a different strength: it treats many nontrivial ideals for **fixed** prime and base degree, which are not covered by the present result.

## 2. A relative tail bound that is insensitive to other widths

Write \(c_i=f_i+\theta_i\) where \(f_i=\lfloor c_i\rfloor\), \(0\le\theta_i<1\). For \(x\in A\), the integers \(z_i=x_i-f_i\) satisfy \(\sum_i z_i=\tau=-\sum_i f_i=\sum_i\theta_i\in\{0,\ldots,N-1\}\). Their weight is \(\prod_i\exp(-\pi(z_i-\theta_i)^2/s_i^2)\).

Fix \(i\), and consider a slice with \(z_i=T\), \(T\ge4N\). Since the other coordinates sum to \(\tau-T\), there is a \(j\ne i\) with \(z_j\le-T/(2N)\). Use the first qualifying \(j\), and put \(u=\lfloor T/(2N)\rfloor\ge T/(4N)\). Replace \((z_i,z_j)\) by \((z_i-u,z_j+u)\). The \(j\)th squared distance cannot increase, since both positions are at most \(0\le\theta_j\). The squared distance divided by \(s_i^2\) decreases at \(i\) by at least
\[
       u(2(T-\theta_i)-u)/s_i^2\ \ge\ T^2/(4N s_i^2).
\]
For a slice \(z_i=-T\), there is \(z_j\ge T/N\); replace \((z_i,z_j)\) by \((z_i+u,z_j-u)\). The latter position is still at least \(T/(2N)\ge2>\theta_j\), so again the \(j\)th cost cannot increase and the same bound applies at \(i\). For fixed sign, \(T\), and \(j\), this translation is injective and preserves the sum constraint. Normalizing by the **whole** \(Z_A\) and summing over choices of \(j\) therefore proves
\[
            \Pr(z_i=\pm T)\le N\,e^{-\pi T^2/(4N s_i^2)}
                       \quad(T\ge4N) .                     \tag{1}
\]
Each sign separately obeys the bound. No reference-point lower bound depending on an unrelated tiny \(s_j\) is used.

Take \(L_0=P+2\lceil\log_2(2N+2)\rceil+32\) and call indices with \(s_i^2\ge L_0\) wide. Truncate only the other indices at \(|z_i|\le B=16N L_0\). Splitting the exponent in (1) into two equal halves and using a one-dimensional integral bound for the second Gaussian sum gives total lost relative mass at most
\[
          2N^2(1+\sqrt{2N L_0}) e^{-32\pi N L_0}
          < 2^{-P-8}.                                    \tag{2}
\]
This estimate applies no matter how unequal the widths are. Very wide coordinates are never enumerated.

## 3. Wide elimination and a sum dynamic program

Let \(W\) be the set of wide indices, \(w=|W|\), \(S_W=\sum_{i\in W}s_i^2\), and \(\mu_W=\sum_{i\in W}\theta_i\). For a given integer total \(t\) of those coordinates, complete the square by taking their center to
\[
           \theta_i'=\theta_i+(t-\mu_W)s_i^2/S_W\qquad (i\in W).
\]
The extra energy is \((t-\mu_W)^2/S_W\). The remaining width-one Gaussian is on the affine sum-\(t\) hyperplane with diagonal inner product \(\operatorname{diag}(1/s_i^2)\), centered exactly in that hyperplane. The lattice of differences has basis \(e_i-e_{i_0}\), \(i\ne i_0\in W\). All its basis lengths in this metric are at most \(\sqrt{2/L_0}\), and the same is true of its Gram–Schmidt lengths. Its covolume in the hyperplane is
\[
                       D_W=\sqrt{S_W}/\prod_{i\in W}s_i .
\]
Indeed its Gram matrix is a positive diagonal plus the all-ones rank-one term \(s_{i_0}^{-2}\mathbf1\mathbf1^T\), whose determinant is \(S_W/\prod_i s_i^2\).

For completeness, sample successively in descending order of the known basis, using the one-dimensional discrete Gaussian in each Gram–Schmidt direction with its conditional center and width \(\sigma_j=1/\|\widetilde b_j\|\). By one-dimensional Poisson summation, each normalization is \(\sigma_j(1\pm4e^{-\pi\sigma_j^2})\), uniformly over the center. To see why this also proves a mass estimate, multiply all the conditional densities: every numerator is the target weight, while the product of normalizations lies within a factor \(1+O(N e^{-\pi L_0/2})\) of \(\prod_j\sigma_j=D_W^{-1}\). Summing these inequalities proves the same relative estimate for the exact target mass and a TV bound \(O(N e^{-\pi L_0/2})\) for the sampler. Thus the entire wide block contributes, uniformly in \(t\),
\[
      Z_W(t)=D_W^{-1}e^{-\pi(t-\mu_W)^2/S_W}
                     \big(1+O(N e^{-\pi L_0/2})\big).       \tag{3}
\]
For \(w=1\), the within-hyperplane law is a point mass, \(D_W=1\), and the formula is exact. For \(w=0\), use instead the point support \(t=0\), with mass one.

For each narrow coordinate retain its weights on \([-B,B]\cap\mathbb Z\). Make the usual one-sum positive dynamic program: the table after the first \(j\) narrow coordinates gives all masses by their total \(u\), and the next table is convolution with the known one-coordinate weights. There are at most \(2NB+1\) states. At the end weight each state \(u\) by the positive approximation in (3) at \(t=\tau-u\); if \(w=0\), keep only \(u=\tau\). Backward sampling of the narrow coordinates uses the same tables, and then the wide sampler uses the resulting exact integer \(t\). Formula (2), the uniform relative estimate (3), and the conditional TV bound prove both conclusions for \(A\).

For \(A^*\), note that \(A^*/A\) is cyclic of order \(N\), represented by \(\Pi(j e_1)\), \(0\le j<N\): all projected integer vectors have a common fractional coordinate part, determined by their sum modulo \(N\). Compute the \(N\) log masses on the affine cosets by shifting \(c\), sample the coset using those masses, then sample in it. A uniform relative error in each component mass gives the same order relative error for their sum, and controls the mixture weights. The diagonal metric is unchanged by every coset translation.

### Finite-bit details

All geometry in this proof uses rational diagonal metrics, squared lengths and Gram–Schmidt coefficients. The exponents can have exponentially large magnitudes if an input width is extremely small, but their **logarithms of magnitudes** have polynomial bit size. Store positive table entries as logarithms and use log-sum-exp with maximum subtraction. This functional is 1-Lipschitz in the maximum norm of its finite inputs, and exponentials below \(2^{-Q}\) after subtraction can be discarded at an error bounded by the number of terms times \(2^{-Q}\). Thus using \(P+O(\log(NB+2))\) additional arithmetic precision beyond input magnitudes controls all table and backward conditional errors. Unreachable states are represented separately by their exact zero value. A forward log coefficient \(-\pi(z_i-\theta_i)^2/s_i^2\) is evaluated to the same absolute precision, requiring at most polynomially many bits of \(\pi\). Both log-sum-exp and categorical sampling after log rescaling work even when the total mass before normalization is smaller than \(e^{-2^Q}\).

The remaining scalar sampler at width \(\sigma\ge1\) can use ordinary near-exact normal sampling and rejection; one elementary version proposes the nearest integer \(k\) to a continuous Gaussian of width \(2\sigma\) centered at \(c\). Its proposal probability \(q_k\) obeys
\[
     q_k\ge (2\sigma)^{-1}e^{-\pi/8}e^{-\pi(k-c)^2/\sigma^2}
\]
by integrating over the unit cell and using \((k-c+u)^2\le2(k-c)^2+1/2\) for \(|u|\le1/2\). The ratio between this subprobability envelope and \(q_k\) is a valid acceptance probability, with constant success probability by the scalar Poisson estimate. To obtain accuracy \(2^{-Q}\), cap proposals at \(O(Q+1)\), couple the continuous normal through truncated uniform seeds, and restrict standardized Gaussian values to \(O(\sqrt{Q+1})\) with the usual tail bound. In the retained region \(q_k\ge\sigma^{-1}e^{-O(Q+1)}\); its one-dimensional Gaussian integral and the acceptance ratio are approximable to the needed precision by integrating a convergent exponential series on the bounded standardized interval. Integer rounding boundaries can be handled with polynomially many precision bits: on the retained range there are \(O(1+\sigma\sqrt{Q+1})\) possible boundaries, so coupling within \(2^{-O(Q+\log(2+\sigma))}\) suffices. Bound conditional future integer magnitudes by the same Gaussian truncation applied at each rational Gram–Schmidt recursion step; the bit lengths grow by at most a polynomial in the dimension, precision, and original bit lengths. Thus there is no exponential dependence on \(\sigma\) or \(1/\sigma\). Taking internal errors smaller than \(2^{-P}\) by the polynomial number of calls and the fixed margins in (2)–(3) proves the stated bit-time guarantees. This is a proof of a sampler for given mathematical distributions, not a constant-time implementation claim.

## 4. Full canonical prime-power shape

For \(p\) prime, the power-basis trace Gram at index \(p\) is \(pI-\mathbf1\mathbf1^T\) on \(p-1\) coordinates: the trace of a nontrivial \(p\)-th root is \(-1\). Therefore \(R_p\) is isometric to \(\sqrt p\,A_{p-1}^*\) and \(R_p^\vee\) to \(A_{p-1}/\sqrt p\), under the canonical convention counting all embeddings. The latter follows by trace/metric duality or by the map \(v\mapsto p^{-1}\sum_i v_i\zeta_p^i\) on the zero-sum vectors. These are precisely the classical identifications of [Espitau–Wallet–Yu §2](https://opencryptology.org/2023/1654/versions/20260428T172000Z.pdf). The path basis written there also underlies the separate [relative field-lifting optimization](ring-lwe-relative-codifferent-path-bases.md); it is not a new basis here.

For \(p^a\), write \(h=p^{a-1}\). The decomposition into \(\zeta_{p^a}^j R_p\), \(0\le j<h\), is a direct orthogonal sum in the trace metric: the relative trace of \(\zeta_{p^a}^{j-k}\) vanishes for \(j\ne k\) in this range, and the norm on a block is multiplied by \(\sqrt h\). Dualizing gives the reciprocal scaling for the codifferent. Therefore in root coordinates
\[
           R_{p^a}\cong \sqrt{p^a}\,(A_{p-1}^*)^{\perp h},
        \qquad
           R_{p^a}^\vee\cong (A_{p-1})^{\perp h}/\sqrt{p^a}.       \tag{4}
\]
This includes \(p=2\), including the base field \(\mathbb Q\) at \(p^a=2\). The maps, inverses on the stated spaces, and squared scaling factors use explicit rational arithmetic once norms are accounted for. A rational field center is mapped to rational root coordinates. The product of the known block laws is sampled independently, splitting the requested precision across blocks, and the log masses add. This proves the cyclotomic claims without fixing \(p\) or requiring a Gaussian basis-smoothing width in the supplied model.

## 5. Supplying the widened Gaussian law

This part also applies to any other supplied lattice on which the same spherical log-mass and shifted-sampling operations are available. Let the real span dimension be \(d\), take a positive spherical width \(r\), and put
\[
        g_{r^2 I}(u)=r^{-d}e^{-\pi\|u\|^2/r^2},
        \qquad M_r(v)=\sum_{z\in\Lambda} g_{r^2 I}(z-v).
\]
Lattice Poisson summation shows \(M_r(v)\le M_r(0)\) for all centers, and
\[
            U=\det(\Lambda) M_r(0)
                =\sum_{w\in\Lambda^*}e^{-\pi r^2\|w\|^2}\ge1 .
\]
Assume an available bound \(U\le U_0\), with \(U_0\) polynomially bounded. On the lattices of (4) its logarithm can also be computed from the spherical mass at center zero and the explicitly known covolume. This bound imposes no numerical restriction on the subsequent expansion factor.

Let the supplied target width-square matrix be \(S=r^2I+T T^*\succeq r^2 I\), with \(T\) a known real factor of certified polynomial bit approximability. Draw a temporary center \(V=T G\) where \(G\) is a vector of independent width-one continuous Gaussians. Accept with probability \(M_r(V)/M_r(0)\), and on acceptance draw a shifted spherical lattice Gaussian at center \(V\). The joint subprobability of acceptance and output \(z\), conditional on \(V=v\), equals \(g_{r^2 I}(z-v)/M_r(0)\). Consequently after averaging \(V\) the accepted mass at \(z\) is
\[
                     g_S(z)/M_r(0) .
\]
This is an exact Gaussian convolution identity, also valid for degenerate \(T T^*\). The conditional output therefore has exactly the centered \(S\) law on \(\Lambda\). Poisson summation at \(S\) bounds its total probability of acceptance by
\[
 \sum_z g_S(z)/M_r(0)
          \ \ge\ \det(\Lambda)^{-1}/M_r(0)
          \ =\ 1/U\ \ge 1/U_0 .
\]
In particular if \(r\) is at any standard smoothing scale with error at most 1 then \(U_0=2\) suffices. Reweighing by the actual mass rather than discarding it is what makes the continuous construction exact.

For bit complexity one may cap the number of trials at \(O(U_0(P+1))\) and approximate each trial to sufficiently smaller TV. Here is a useful uniform justification for generated centers of limited precision. The law of one success or failure, conditional on \(v\), gives mass \(g_{r^2 I}(z-v)/M_r(0)\) to each possible accepted \(z\) and the remaining mass to failure. Its TV change between \(v,v'\) is at most \(C\,2^{d/2}\|v-v'\|/r\): apply a directional derivative bound
\[
   |\partial_b g_{r^2 I}(u)|\le
      C\,2^{d/2}\|b\|\,g_{2r^2 I}(u)/r
\]
and sum along the line between the centers, using \(M_{\sqrt2 r}(v)\le M_{\sqrt2 r}(0)\le M_r(0)\) by Poisson. Thus the required **number of bits** of center precision is polynomial even when the derivative bound itself is exponential in \(d\). This argument avoids separately demanding any lower bound on \(M_r(v)\) at every possible proposal. Rational approximations in the correct span can be computed by orthogonal projection in the root coordinates. Compute the acceptance probability by subtracting the supplied log masses, and sample the accepted conditional law to the split error budget above. The fixed-trial cap and a union bound give the claimed efficient approximation of the widened law. Exact claims refer to the mathematical continuous rejection experiment, not to a fixed-length fair-bit computation.

For the actual [PRSD Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the widened widths change a single real place or complex conjugate pair relative to the spherical baseline \(r\). Factoring the extra Gaussian is immediate in those known canonical coordinates even if the relative width is exponentially large; its logarithm is part of the supplied bit bound. For the particular known ideal lattices of (4) and their rational multiples, this supplies all the Gaussian input distributions there, under the original lattice smoothing hypothesis and any requested efficient accuracy. It does not remove smoothing from their reduction, extend to arbitrary ideals, provide the decision oracle, or replace their outer quantum reduction. No comparison for unknown centers from observations, decision without the stipulated oracle, or search is made.
