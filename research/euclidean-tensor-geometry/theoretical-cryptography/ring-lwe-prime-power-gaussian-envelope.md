# A computable Gaussian translation envelope on prime-power cyclotomic tori

We bound a full-dimensional integral of a maximum of **prescribed translated densities**, without evaluating a maximum or recovering a translate at any supplied observation. A positive geometric comparison isolates the possible effect of wrapping in one Gaussian tail. For a prime-power cyclotomic codifferent the two bounds reduce to a single ordinary normal-range integral, computable at bit precision. In the critical regime the wrap error vanishes and the normalized envelope has explicit profiles including the growing-block crossover.

## 1. The envelope and a general positive bound

Let \(\Lambda\) be a given full lattice in a Euclidean space of dimension \(n\), \(q\ge2\) an integer, and \(Z\) a spherical Gaussian of real variance \(\sigma^2>0\) per orthonormal direction. Translate this law by \(s\) and reduce modulo \(q\Lambda\). Take the \(|\Lambda/q\Lambda|=q^n\) **prescribed** translates \(s\in\Lambda/q\Lambda\). Use Lebesgue measure on the torus and let \(p_s\) be the resulting density. Define the normalized translation envelope
\[
       {\cal B}_{\Lambda,q}(\sigma)
            =\frac{1}{q^n}\int_{\mathbb R^n/(q\Lambda)}
                                      \max_s p_s(y)\,dy .
\]
The unnormalized integral is unchanged if Haar probability and the respective probability densities are used instead. It is the uniform-translate version of the density-envelope quantity on the right side of [Lin–Wang–Zhuang–Wang, §3.2, Lemma 13](https://pure.tudelft.nl/ws/portalfiles/portal/186654080/1-s2.0-S0304397524001683-main.pdf); it is also the exponential of the continuous-output order-infinity information envelope for a full-support input, before the normalization by \(q^n\), as in [Issa–Wagner–Kamath, Theorem 7](https://arxiv.org/abs/1807.07878). Here the only quantity evaluated is an integral of known laws.

Write \(V\) for the Euclidean Voronoi cell of the origin in \(\Lambda\). Its boundary and the lattice translates of the boundary have zero Gaussian and Lebesgue measure. Put \(w_1=\Pr(Z\in V)\) and \(w_q=\Pr(Z\in qV)\). Then
\[
       \max(q^{-n},w_1)\ \le\ {\cal B}_{\Lambda,q}(\sigma)\
                         \le\ \min(1,w_1+1-w_q).                         \tag{1}
\]
This does not assume that the maximizing translate of a *wrapped* Gaussian is the nearest lattice point. The term \(1-w_q\) is an upper bound on the total mass of additional aliases, rather than a pointwise estimate on an individual theta sum.

To prove (1), write \(g\) for the unwrapped centered Gaussian density. The envelope is \(\Lambda\)-periodic and hence \({\cal B}=\int_V \max_s p_s(y)\,dy\). One way to check the normalization without choosing compatible fundamental parallelepipeds is to use \(q^n\) translates of \(V\), one per coset of \(q\Lambda\) in \(\Lambda\), as a fundamental region of \(q\Lambda\). For \(y\in V\), the summand \(g(y)\) occurs for the zero coset. In any coset \(s+q\Lambda\), let \(z_s\) be a nearest representative to \(y\), for the purpose of the proof. Its Gaussian contribution is at most \(g(y)\), as \(y\in V\). Every other summand \(g(y-z)\) in that same coset has \(y-z\notin qV\) except at a tie on a measure-zero face, since \(qV\) is the Voronoi cell of \(q\Lambda\). Consequently
\[
   g(y)\le \max_s p_s(y)
       \le g(y)+\sum_{z\in\Lambda}g(y-z)\mathbf1_{\{y-z\notin qV\}} .
\]
The translates \(V-z\) tile space, so the additional integral is exactly \(\Pr(Z\notin qV)\). The two remaining bounds \(q^{-n}\le{\cal B}\le1\) follow by comparing the maximum with the average and the sum of the \(q^n\) probability densities. No optimization at a numerical input \(y\) is required to compute either bound in (1).

## 2. Prime-power codifferent and one-dimensional formula

Let \(K=\mathbb Q(\zeta_m)\), \(m=p^a\) for a prime \(p\) and \(a\ge1\), \(R=\mathcal O_K\), and use the canonical norm \(\|x\|^2=\operatorname{Tr}(x\overline x)\), including both conjugates. Let \(\Lambda=(R^\vee)^d\) for a declared product of \(d\ge1\) copies; its real dimension is \(n=d(p-1)p^{a-1}\). In the normalization above the torus is \(K_{\mathbb R}^d/(qR^\vee)^d\), the one in the proof of the source envelope. The version with torus modulo \(R^\vee\) and center \(s/q\) simply divides coordinates and \(\sigma\) by \(q\).

Put \(N_0=d\,p^{a-1}\) and \(r=(\sigma\sqrt m)^{-1}\). For independent \(G_1,\dots,G_p\sim N(0,1)\) set
\[
 W_p(r)=\Pr\{\max_i G_i-\min_i G_i\le r\}
       =p\int_\mathbb R \phi(x)[\Phi(x+r)-\Phi(x)]^{p-1}\,dx,               \tag{2}
\]
where \(\phi,\Phi\) are standard normal density and CDF. Then exactly
\[
                           w_1=W_p(r)^{N_0},\qquad
                           w_q=W_p(qr)^{N_0}.                              \tag{3}
\]
Here (2) chooses the unique minimum of a continuous iid list and integrates its value; it is not a formula on any observed residue response.

For the geometry, the integer power basis of \(R\) groups into \(p^{a-1}\) sets \(\zeta_m^j\zeta_p^i\), with fixed \(0\le j<p^{a-1}\) and \(0\le i<p-1\). Distinct sets are orthogonal because the trace of a root power is zero unless its exponent is a multiple of \(p^{a-1}\). In one set the Euclidean Gram is \(m(\delta_{i,i'}-1/p)\): the trace is \(m(1-1/p)\) for identical columns and \(-m/p\) otherwise. This is the Gram of \(\sqrt m\) times the first \(p-1\) projected coordinate vectors \(\Pi_p e_i\), with \(\Pi_p\) orthogonal projection onto \(\mathbf1^\perp\) in \(\mathbb R^p\). The omitted vector is minus the sum of the others. Thus each block of \(R\) is \(\sqrt m A_{p-1}^*\), where \(A_{p-1}=\{z\in\mathbb Z^p:\sum z_i=0\}\). Its Euclidean dual block is \(m^{-1/2}A_{p-1}\). Conjugation preserves the codifferent, so trace dual agrees with the Euclidean dual as a lattice here. This uses the same canonical trace convention as [Toolkit, Lemmas 2.15–2.16](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf).

The Voronoi cell of \(A_{p-1}\) in its span consists exactly of vectors with coordinate range at most one. For necessity compare with the lattice vectors \(e_i-e_j\). For sufficiency, if \(x\) has range at most one and \(z\in A_{p-1}\), then
\[
        x\cdot z
         \le \sum_{i:z_i>0} z_i
         =\tfrac12\sum_i|z_i|\le\tfrac12\sum_i z_i^2 .
\]
These are all Voronoi inequalities. The root-lattice Voronoi set was previously used e.g. in [McKilliam–Subramanian–Viterbo–Clarkson, §§IV–V](https://arxiv.org/abs/1111.6334) to integrate Gaussian mass by moments. In the present computation, a spherical Gaussian in this hyperplane is \(\sigma\Pi_p G\) for a standard Gaussian list \(G\); subtraction of its mean leaves its range unchanged. The Gaussian blocks are independent. This proves (3).

### Classical log precision

For any positive rational \(r\) and integer \(P\ge1\), \(\log W_p(r)\) can be computed to absolute error \(2^{-P}\) deterministically in bit time polynomial in \(p,P\) and the binary input length of \(r\), including numerically very small or very large \(r\). Thus the **two bounds** in (1) can be computed to any such additive precision in time polynomial in the explicit total \(n,P,\log q\) and width bit length, without evaluating a ring decision or sampling oracle. Log precision here concerns the positive range probabilities; the upper bracket may be loose if the alias mass is not small.

Proof details follow to distinguish precision from sampling. Factor out \(r_0^{p-1}\) from (2), with \(r_0=\min(1,r)\). Define
\[
 F_r(z)=\phi(z)\left(\frac1{r_0}\int_0^r\phi(z+t)\,dt\right)^{p-1}.
\]
This is entire. On the complex strip \(|\operatorname{Im}z|\le1\), one has \(|\phi(z+t)|=e^{(\operatorname{Im}z)^2/2}\phi(\operatorname{Re}z+t)\). The normalized interval integral is at most \(e^{1/2}\) using a supremum for \(r\le1\) and the integrated normal probability for \(r\ge1\). Thus \(|F_r(z)|\le2^p\). On the real line \(0\le F_r\le\phi\); by considering \(x\in[-1/2,0]\) and the first \(\min(1,r)\) part of the interval one also has \(\int F_r\ge (1/2)5^{-p}\), since \(\phi\ge1/5\) on \([-1,1]\). These statements are uniform even when \(r\) is exponentially small. To get relative accuracy in \(\int F_r\) it suffices to get absolute accuracy \(2^{-P-Cp-10}\), for a fixed \(C\); the tails outside a rational box \([-B,B]\) with \(B\ge 8\sqrt{P+p+5}\) and \(B=O(\sqrt{P+p+5})\) are negligible by the normal tail bound.

On \([-B,B]\) split into intervals of length at most \(1/2\), and integrate the Taylor polynomial at each midpoint. Cauchy's coefficient bound in a disk of radius 1 gives tail at most \(2^p 4^{-D-1}/(1-1/4)\) at degree \(D\) on each subinterval. Taking \(D=O(P+p+\log(B+1))\) with a large enough constant makes the integrated tail smaller than the allocated absolute error. Taylor coefficients of \(\phi\) at any real \(z_0\) are obtained from \(c_0=\phi(z_0)\), \(c_{-1}=0\), and \((j+1)c_{j+1}=-z_0 c_j-c_{j-1}\). For the interval function, compute its constant coefficient \(\Phi(z_0+r)-\Phi(z_0)\); the other coefficients come by differentiating to \(\phi(z_0+r)-\phi(z_0)\) and integrating the two Taylor polynomials. Division by \(r_0\) and powering by \(p-1\) use truncated polynomial arithmetic. Real scalar \(\phi,\Phi\) at these arguments are computable at binary accuracy: once a tail bound is below the error budget it suffices to use 0 or 1 for the CDF and zero for the density as appropriate, while on the remaining bounded argument interval the exponential series integrated from zero gives convergence at degree polynomial in the requested precision and in the argument squared. Keep polynomially many guard bits. For example the density recurrence amplifies errors by at most \((2+|z_0|+r)^{O(D)}\); the interval normalization costs at most \(\log_2(1/r_0)\) more bits, and the strip bound gives a \(2^{O(p)}(D+1)^{O(p)}\) crude guard for the final \(p-1\) products. The logarithms of these factors are polynomial in the given lengths. Finally add \(\log p+(p-1)\log r_0\) to \(\log\int F_r\). To form (3) multiply a \(\log W_p\) approximation by \(N_0\), using \(O(\log(N_0+1))\) additional precision bits, and exponentiate or clip an appropriately tiny result to zero with its error bound. There is no relative-accuracy claim for subtraction of \(1-W_p(qr)^{N_0}\) when that tail is tiny; additive precision suffices for the bracket.

For a rational squared Gaussian width rather than rational \(r\), ideal algebraic square roots can be approximated to relative precision. The elementary scaling inequality for the Gaussian in a convex body containing zero gives
\[
            |\log W_p(r')-\log W_p(r)|
                      \le(p-1)|\log(r'/r)|.
\]
Indeed at \(r'<r\), scaling the \(p-1\) dimensional root cell by \(r'/r\) incurs the stated volume factor, and the Gaussian factor only increases. This proves the same bit claim in either natural encoding. In the original Gaussian convention \(D_\alpha\propto e^{-\pi\|x\|^2/\alpha^2}\) use \(\sigma=\alpha/\sqrt{2\pi}\).

## 3. Three scale regimes for the normalized envelope

Write \(z_L\) for the positive standard-normal tail quantile determined by \(L(1-\Phi(z_L))=1\) for \(L>2\), and let \(G,G'\) below be independent standard Gumbel variables, with distribution function \(e^{-e^{-x}}\). All limits are uniform with respect to any choice of integers \(q\ge2\), because the wrap error is bounded using \(q=2\) as the worst case. They concern the normalized integral, not its unnormalized exponential scale far outside the window.

1. **Bounded number of growing blocks.** If \(p\to\infty\), \(N_0\ge1\) is fixed, and \(r=2z_p+x/z_p\) for fixed \(x\in\mathbb R\), then
   \[
             {\cal B}_{\Lambda,q}(\sigma)\longrightarrow
                         \Pr(G+G'\le x)^{N_0}.                              \tag{4}
   \]
2. **Growing blocks below the pooled-pair scale.** If \(p,N_0\to\infty\), with \(\log N_0=o(z_p)\), let
   \[
             r=2z_p+\frac{\log N_0+\log\log N_0+x}{z_p}.
   \]
   Then the limit is \(e^{-e^{-x}}\). The \(\log\log N_0\) displacement is necessary here.
3. **Pooled pairs, including the crossover.** Let \(N_0\to\infty\), \(L=N_0p(p-1)\), and \(r=\sqrt2(z_L+x/z_L)\). If \(p\) is fixed, use \(c=\infty\). If \(p\to\infty\), suppose \(\log N_0/z_p\to c\in(0,\infty]\). Then
   \[
       {\cal B}_{\Lambda,q}(\sigma)\longrightarrow
         \exp\big[-(2\Phi(c/\sqrt2)-1)e^{-x}\big],                             \tag{5}
   \]
   with \(2\Phi(\infty)-1=1\). Thus every growing-prime power with \(a\ge2\) enters the full pooled-pair limit. Already a subpolynomial number of blocks can enter the crossover. At \(c=0\) use statement 2 rather than the pooled scale. The three statements and taking subsequences cover bounded or growing \(p,N_0\) with joint dimension tending to infinity.

For (4), the joint law of the maximum and the negative minimum has asymptotically independent Gumbel limits after subtracting \(z_p\) and multiplying by \(z_p\). Indeed requiring them both at the respective thresholds \(z_p+u/z_p,z_p+v/z_p\) is the probability that all \(p\) observations lie in a fixed interval, equal to the \(p\)-th power of one minus the two tails. The normal Mills ratio gives \(p(1-\Phi(z_p+u/z_p))\to e^{-u}\) and its version for \(v\). Their sum is the range. The convention for unscaled \(G_i\) in (2) is unchanged.

For statement 2 a relative, not just a weak, moderate-deviation estimate is needed:
\[
    1-W_p(2z_p+s/z_p)\sim s e^{-s}\qquad
               (s\to\infty,\quad s=o(z_p)).                                 \tag{6}
\]
Let \(u,v\) be the scaled centered maximum and negative minimum of the same block. Multiplying their joint \(u,v\) density by the Jacobian gives
\[
 \frac{p(p-1)}{z_p^2}\,
 \phi(z_p+u/z_p)\phi(z_p+v/z_p)
 \left[1-\overline\Phi(z_p+u/z_p)-\overline\Phi(z_p+v/z_p)\right]^{p-2}
\]
when the interval is ordered (otherwise the density is zero). This follows by selecting the two distinct extremal indices and putting the remaining coordinates inside their interval. The prefactor of \(e^{-u-v}\) in its density factor tends to one, because \(p\phi(z_p)/z_p\to1\); the other density factor is \(e^{-(u^2+v^2)/(2z_p^2)}\le1\). Integrating over \(u,v\ge0\), \(u+v>s\), bounds this part above by \((1+o(1))(s+1)e^{-s}\). The part with \(u<0\), or with \(v<0\), costs at most \(2p\,\overline\Phi(z_p+s/z_p)\le2e^{-s}\); the inequality follows by shifting the normal integral and using \(p\overline\Phi(z_p)=1\). For a matching lower bound restrict to \(u,v\ge A\), \(s<u+v<s+\sqrt s\) at a fixed \(A>0\). The quadratic density factor tends to one uniformly, and the bracketed power is at least \(1-2e^{-A}\) by the same shifted-tail inequality and Bernoulli's inequality. The integral of \(e^{-u-v}\) on this region is asymptotic to \(s e^{-s}\) for each fixed \(A\). Letting \(A\to\infty\) proves (6). With \(s=\log N_0+\log\log N_0+x\), the block count times (6) tends to \(e^{-x}\), proving the stated limit for the unwrapped probability.

For (5), choose an ordered pair \(i\ne j\), and let \(D=G_i-G_j\) and \(M=(G_i+G_j)/2\). These are independent \(N(0,2)\) and \(N(0,1/2)\). Condition on \(D\ge r\). If \(p\) is fixed and \(r\to\infty\), with conditional probability tending to one \(G_i\ge r/4\), \(G_j\le-r/4\), and all other coordinates are between them. If \(p\to\infty\), the maximum of the other \(p-2\) coordinates and their negative minimum both equal \(z_p+o_{\mathbb P}(1)\): the limits at thresholds \(z_p\pm\epsilon\) for every fixed \(\epsilon>0\) follow from Mills ratios. They are independent of the conditioned pair. The overshoot satisfies \(D-r=o_{\mathbb P}(1)\) conditional on \(D\ge r\), again by the ratio of two normal tails separated by a fixed positive constant. Now
\[
 \frac r2-z_p\longrightarrow c/2\quad(c<\infty),\qquad
 \frac r2-z_p\longrightarrow\infty\quad(c=\infty).
\]
For finite \(c\), use \(z_L^2=2\log L-\log\log L-\log(4\pi)+o(1)\), the same formula for \(p\), and \(\log L=2\log p+\log N_0+o(1)\). Then \(z_L^2/2-z_p^2=\log N_0+O(\log\log p)\) and \(z_L/\sqrt2+z_p\sim2z_p\), giving \(c/2\). The extra \(x/z_L\) contributes \(o(1)\). At \(c=\infty\) the claim follows by comparison with a fixed arbitrary finite \(c'\), increasing the block count and thus the quantile.

In the growing-\(p\) case the pair's coordinates are \(D/2+M\) and \(D/2-M\) after reversing the sign of the minimum. Both exceed the corresponding extrema of the other coordinates, conditionally, with probability tending to \(\Pr(|M|\le c/2)=2\Phi(c/\sqrt2)-1\). For finite positive \(c\) this follows by bounding with the two intervals whose endpoints differ by \(\epsilon\) and using continuity of the normal law of \(M\); the unbounded case follows by truncating \(M\). The chosen pair is then the unique global maximum/minimum pair. These extreme-pair events are disjoint, which is essential: ordinary exceedances of pairs sharing a coordinate need not be independent. Summing the disjoint events therefore multiplies the single ordered-pair tail \(\overline\Phi(r/\sqrt2)\) by \(p(p-1)\) and by the limiting coefficient above, to relative \(1+o(1)\) for \(c>0\). The normal quantile gives \(L\overline\Phi(z_L+x/z_L)\to e^{-x}\), and raising one-block success to the independent block count proves the unwrapped part of (5).

In every case, wrap error in (1) is at most \(N_0 p(p-1)\overline\Phi(qr/\sqrt2)\) by union over ordered pairs and blocks. For (4) and statement 2, \(r=2z_p+o(1)\) or lies within \(O(1/z_p)\) of \(2z_p\), and \(N_0=p^{o(1)}\), so this bound tends to zero already for \(q=2\). For (5) it is at most \(L\overline\Phi(2(z_L+x/z_L))=o(1)\). Hence the actual torus envelope has exactly all three unwrapped limits, without locating a maximizing translate on the torus.

## 4. Scope of the source interface

Lin–Wang–Zhuang–Wang use the integral of the maximum of known additive translates to upper bound a conditional information loss term. Their Lemma 13 uses a peak theta bound with a sufficient width assumption. Equations (1)–(3) instead give a finite computable upper bound for that one integral on the stated fields and a matching critical profile when the explicit alias tail tends to zero. They do not require the source proof's peak-theta estimate for this term. They neither establish its other premises for arbitrary input distributions nor improve a general Ring-LWE oracle reduction. The numerical input is the declared number-field geometry, width, modulus and product size, not samples, an unknown parameter, a black-box likelihood or an implementation.

For the preceding public-lift question there is a separate distinction. In the internal \(H_1,H_2,H_3\) experiments of Lin–Wang–Zhuang–Wang, Theorem 5, a draw of the residue \(\bar F\) is independent of the stipulated input and of a freshly drawn narrow Gaussian. If the analysis chooses an alternate integral lift of \(\bar F\) using independent coins and compensates with the covariance of that lift, on a fixed norm-success event depending only on \(\bar F\) and the coins the resulting total Gaussian law is independent of them and of all public matrices, by its constant conditional law. That interface can choose a lift without changing the public residue before any abort. The abort event's probability must be evaluated for the new lift rule; no equality to the original norm-filtered hybrid is automatic. However the source distinguishing assumption used for the change \(H_0\) to \(H_1\) reveals a masked matrix \(BC+\bar F\), not \(\bar F\). It does not provide a public lift interface on that challenge; and the tall-matrix hypothesis and original Gaussian-width bound give no general improvement from replacing its representative. Likewise [Toolkit, Lemma 2.24](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) already multiplies a discretized pivot in the finite quotient, while [PRSD, Lemma 6.8](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) uses an actual discrete-Gaussian input, not a freely choosable residue representative. No recovery, deployment, cryptanalytic use or new decision/search algorithm follows.

The companion checker verifies exact finite geometry, alias counting and the independent-block and interval normalizations on abstract fixtures. It is not an optimizer of a response or a proof of the asymptotic estimates by simulation.
