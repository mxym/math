# Circuit compression for wrapped Gaussian laws and the marked sparse-graph transition

**Scope.** All coefficient matrices, edge widths and input laws below are supplied. The paper is about forward probability laws on compact tori and their distance to Haar measure, not recovery, a hardness assumption, or any cryptographic scheme.

## 1. A finite circuit compression theorem

Write \(\mathbb T=\mathbb R/\mathbb Z\) with Haar probability, and
\[
 k_a(x)=\sum_{j\in\mathbb Z}a^{j^2}e^{2\pi i jx},\qquad
 \theta(a)=k_a(0),\qquad 0<a<1 .
\]
The first is the strictly positive wrapped Gaussian density with Fourier parameter \(a\). Let \(A\) be a totally unimodular integer matrix with \(N\) columns, and let \(\mu\) be the image of independent coordinates with densities \(k_{q_e}\) on
\[
 X_A=\mathbb T^N/\operatorname{im}( A^{\mathsf T}:\mathbb T^{\operatorname{rows}(A)}\to\mathbb T^N).
\]
Its dual is \(L_A=\ker(A:\mathbb Z^N\to\mathbb Z^{\operatorname{rows}(A)})\). Write \(F\) for the Haar density of \(\mu\). Its Fourier coefficient at \(u\in L_A\) is \(\prod_e q_e^{u_e^2}\). These coefficients are absolutely summable, as are their squares, by a product bound on all of \(\mathbb Z^N\).

A circuit \(C\) means a support-minimal nonzero dependency, taken once with an arbitrary orientation \(c_C\); each nonzero coordinate of \(c_C\) is \(1\) or \(-1\). Write \(a_C=\prod_{e\in C}q_e\) and let \(S\) be any family of pairwise coordinate-disjoint circuits. Let \(F_S\) be the conditional expectation of \(F\) given the characters \(x\mapsto\langle c_C,x\rangle\bmod 1\), \(C\in S\). Define
\[
 P_S=\prod_{C\in S}\theta(a_C^2),\qquad
 R_S=-2\sum_{C\notin S}\log(1-a_C^2).
\]
**Finite theorem.** The Haar phases of \(S\) are independent uniform circles,
\[
 F_S(x)=\prod_{C\in S} k_{a_C}(\langle c_C,x\rangle),\qquad
 \|F-F_S\|_2^2\le P_S(e^{R_S}-1).                       \tag{1}
\]
In particular the two TV distances to Haar, for the full and compressed laws, differ by at most \(\frac12\sqrt{P_S(e^{R_S}-1)}\). Without the small-tail hypothesis the compressed TV is still always a lower bound for the full TV. For \(R_S=0\) the factorization is exact.

To prove this, first note that each integer null vector \(u\) is a sum of unit circuit vectors with no coordinate cancellations. For completeness, intersect the real nullspace with the orthant and support of \(u\). The intersection is a pointed polyhedral cone. If its extreme ray has a dependency on its support independent of the ray, adding and subtracting a sufficiently small multiple preserves the signs and contradicts extremality. Hence an extreme ray is support-minimal. For such a support, omit one column and choose independent rows for the others. Setting the omitted coefficient to \(1\), Cramer's rule and total unimodularity give all other coefficients in \(\{1,-1\}\) (none is zero by minimality). This includes the one-column zero case. Subtract the primitive signed vector on any conformal extreme ray; no magnitude becomes negative, all coordinates stay integral, and the \(\ell^1\) norm decreases. Iteration proves the assertion.

The circuit characters in \(S\) have no nontrivial integral relation by disjointness, so the Haar law on their output is Haar on \(\mathbb T^{|S|}\) (equivalently, all nonzero Fourier coefficients vanish). Conditional expectation onto them is Fourier projection onto frequencies in \(\sum_{C\in S}\mathbb Z c_C\). At such a frequency the squared energy separates exactly across the disjoint supports, giving the displayed product and \(\|F_S\|_2^2=P_S\).

For each vector \(u\) choose one conformal decomposition and record its signed multiplicities \((m_C)_C\). A circuit cannot appear with both signs; and the tuple determines \(u\), hence this choice is injective. With \(u_S=\sum_{C\in S}m_Cc_C\), for each coordinate
\[
 u_e^2\ \ge\ (u_S)_e^2+\sum_{C\notin S}|m_C|\,1_{e\in C}.
\]
Indeed the values add without cancellation, and \((x+y)^2\ge x^2+y\) for nonnegative integers \(x,y\). Thus the squared Fourier weight is bounded by \(\prod_{C\in S}a_C^{2m_C^2}\prod_{C\notin S}a_C^{2|m_C|}\). Every frequency outside the retained span requires at least one nonzero omitted multiplicity. Summing over all tuples overbounds their total squared weight by
\[
 P_S\left[\prod_{C\notin S}\frac{1+a_C^2}{1-a_C^2}-1\right]\le P_S(e^{R_S}-1).
\]
Parseval proves (1). For an oriented graph incidence matrix, the circuits are exactly the unoriented simple cycles with arbitrary chosen orientation; the two orientations are accounted for by signed multiplicity. The result is not restricted to graphic matrices.

## 2. Independent marked weights on a random regular graph

Fix \(d\ge3\). Let \(G_n\) be uniformly random among labeled simple \(d\)-regular graphs on \(n\) vertices, along admissible \(n\). On its edges, independently of the graph, put independent marks \(B_e\) with \(0<B_e\le b<\infty\) almost surely. For a positive common scale \(t\) with \(tb<1\), put \(q_e=tB_e\) in Section 1. Let
\[
 z=(d-1)t^2\mathbb E B^2,\qquad t_*=\big((d-1)\mathbb E B^2\big)^{-1/2},
\]
and assume \(t_*b<1\). For this section and Section 3, \(\mathcal D_n(t)\) denotes TV on the graph quotient, **conditional on the graph and its marks**.

Take independent \(C_\ell\sim\operatorname{Pois}(\lambda_\ell)\), \(\lambda_\ell=(d-1)^\ell/(2\ell)\), for \(\ell\ge3\). To each occurrence attach an independent list \(B_{\ell i j}\) of \(\ell\) edge marks. Abbreviate \(a_{\ell i}(t)=t^\ell\prod_{j=1}^{\ell}B_{\ell i j}\). At \(0<z<1\) define the random variable
\[
 \mathcal D(t)=\frac12\mathbb E_U\left|
                  \prod_{\ell\ge3,\ i\le C_\ell} k_{a_{\ell i}(t)}(U_{\ell i})-1
                                  \right|,                         \tag{2}
\]
where the expectation is only over the independent uniform circles \(U_{\ell i}\). The limit exists in \(L^2(U)\) for almost every Poisson-and-mark environment.

**Transition.** For fixed \(0<z<1\), \(\mathcal D_n(t)\) converges in distribution to the nonconstant variable \(\mathcal D(t)\), which lies strictly between \(0\) and \(1\) almost surely. For fixed \(z\ge1\) (still \(tb<1\)), \(\mathcal D_n(t)\to1\) in probability. Thus replacing the squares of the marks by the square of the mean mark would in general locate a different transition.

Here are the cycle estimates and their use. For any fixed \(K\), or \(K=\lfloor c\log_{d-1} n\rfloor\) for fixed \(0<c<\tfrac12\), the joint law of the counts of lengths \(3,\ldots,K\) is at TV \(o(1)\) from the corresponding independent Poissons, by [McKay–Wormald–Wysocka, Theorem 1](https://users.monash.edu/~nwormald/papers/girth.pdf). Their equation (2.9) gives that these cycles are edge-disjoint with probability \(1-o(1)\). On this event their iid attached marks have the required list law; one can couple the marked arrays by first coupling counts, and use identical fresh lists on the disjoint event. Only edge-disjointness is needed.

We also need a bound at **all** lengths. In the configuration model the exact expectation at \(3\le\ell\le n\) equals
\[
 \frac{(n)_\ell[d(d-1)]^\ell}{2\ell\prod_{j=0}^{\ell-1}(dn-2j-1)}
   \le (1-1/(dn))^{-1}\frac{(d-1)^\ell}{2\ell}.                    \tag{3}
\]
The inequality follows factor by factor after the first factor since \(dj\ge2j+1\) when \(j\ge1,d\ge3\). Conditioning on simplicity costs only a bounded factor for fixed \(d\), by the classical pairing-model simplicity probability. Consequently the expected weighted sum of \(a_C^2\) over the simple cycles of length \(>K\) is at most a constant times \(\sum_{\ell>K}z^\ell/\ell\).

For fixed \(z<1\), the sum of \(a_{\ell i}^2\) in the Poisson model is almost surely finite by its finite expectation. The partial products in (2) form an \(L^2\)-bounded mean-one martingale (use \(\log\theta(a^2)=O(a^2)\), uniformly for \(a\le(tb)^3<1\)). For finite graphs, retain the circuits of length at most \(K\) on the disjointness event. Then \(P_S\) is tight, uniformly in \(K,n\), since its logarithm is bounded by a constant times the sum of \(a_C^2\), with bounded expectation from (3). The omitted \(R_S\) tends to zero in probability uniformly as \(K\to\infty\), again by (3). Inequality (1) and the marked finite-cycle convergence prove (2). The mean-one nonnegative limit density has positive overlap with the reference, so the distance is \(<1\). Almost surely some mark is positive on an occurring cycle, whose nonconstant marginal gives a strictly positive distance. For nonconstancy, the event of no occurrences up through any chosen \(K\) has positive probability; independently the remaining squared mark sum is arbitrarily small with positive probability when \(K\) is large. Thus the distribution has mass arbitrarily near zero. A triangle with marks bounded below by a positive constant, an event of positive probability, gives a distance bounded below by a fixed positive number.

For the other half, let \(W_\ell=\sum_{i\le C_\ell}a_{\ell i}^2\), with mean \(z^\ell/(2\ell)\). Compound Poisson variance gives
\[
 \frac{\operatorname{Var}W_\ell}{(\mathbb EW_\ell)^2}
       =2\ell\left(\frac{\mathbb E B^4}{(d-1)(\mathbb EB^2)^2}\right)^\ell
       \le 2\ell(t_*b)^{2\ell}.
\]
Chebyshev and Borel–Cantelli imply that eventually \(W_\ell\ge z^\ell/(4\ell)\) almost surely. Since \(z\ge1\), their sum diverges. On one circle the Hellinger affinity \(\int\sqrt{k_a}\) is \(1-a^2/4+O(a^3)\); this follows by expansion using orthogonality of the first harmonics. The affinities of the finite product therefore tend to zero as \(K\to\infty\). Its overlap \(1-\mathrm{TV}\) is at most its affinity. Transfer first at fixed \(K\) to the finite graph marginals and then let \(K\to\infty\), proving the assertion. No inference about dependence among the omitted long cycles was needed.

## 3. The approach to the transition and a simultaneous range

Use the **same** Poisson-and-mark arrays at all \(t\), and write
\[
 a^*_{\ell i}=a_{\ell i}(t_*),\quad
 \lambda_\ell=(d-1)^\ell/(2\ell),\quad
 Z=\sum_{\ell\ge3}\left(\sum_{i\le C_\ell}(a^*_{\ell i})^2-\frac1{2\ell}\right),
\]
\[
 H_*=\sum_{\ell\ge3,\ i\le C_\ell}
   \left[\log\int_{\mathbb T}\sqrt{k_{a^*_{\ell i}}(x)}\,dx+\frac{(a^*_{\ell i})^2}{4}\right].
\]
Both series converge absolutely almost surely and in \(L^1\). Indeed the expected absolute deviation of the \(\ell\)-th summand of \(Z\) is at most the standard deviation, which is at most \((t_*b)^\ell/\sqrt{2\ell}\). And the absolute remainder at each mark for \(H_*\) is \(O((a^*)^3)\); \(\sum_{\ell,i}\mathbb E (a^*)^3<\infty\), since \(a^*\le (t_*b)^\ell\) and the expected sum of \((a^*)^2\) at length \(\ell\) is \(1/(2\ell)\).

Put \(L=\log(1/(1-z))\). As \(t\uparrow t_*\),
\[
 \frac{1-\mathcal D(t)}{(1-z)^{1/8}/\sqrt L}
       \longrightarrow
       2\sqrt{2/\pi}\ \exp\!\left(H_*-\tfrac14(Z-\tfrac34)\right)
                      \quad\text{almost surely}.                  \tag{4}
\]
The limit is positive and finite. The same normalized overlap for \(\mathcal D_n(t_n)\) converges in distribution to the right side whenever \(z_n<1\), \(z_n\to1\), and
\[
      \frac{(1-z_n)\log n}{\log(1/(1-z_n))}\longrightarrow\infty.    \tag{5}
\]
At the exact endpoint \(t=t_*\) a one-sided statement is
\[
 1-\mathcal D_n(t_*)=O_{\mathbb P}\!\left(
           \frac{(\log n)^{-1/8}}{\sqrt{\log\log n}}\right).        \tag{6}
\]
No matching finite-size endpoint lower bound, and no narrower window, is claimed.

**Product estimate.** We give the overlap argument to distinguish (4) from a mere Hellinger estimate. For a list of circle parameters \(a\) with finite squared sum \(M=\sum a^2\), write
\[
 m_a(u)=\log\int k_a^u,\qquad
 A=\sum[m_a(1/2)+a^2/4].
\]
For \(a\le a_0<1\), expansion near \(a=0\) gives
\[
 m_a(u)=u(u-1)a^2+O(a^3)
\]
with its first two \(u\)-derivatives uniformly in a fixed neighborhood of \(1/2\). Namely \(k_a=1+2a\cos(2\pi x)+O(a^4)\), its linear term has Haar mean zero, and the mean square of its first harmonic is \(2a^2\). Bounded strict positivity on every compact \(0\le a\le a_0\) extends the remainder bounds to the whole interval. Also the centered absolute third moment of \(\log k_a\) under the probability density \(k_a^{1/2}e^{-m_a(1/2)}\) is \(O(a^3)\), by the uniform \(O(a)\) bound on \(\log k_a\).

Under those independent tilted probabilities the sum \(V=\sum\log k_a\) has mean \(O(\sum a^3)\), variance \(2M+O(\sum a^3)\), and summed centered third moments \(O(\sum a^3)\). For every fixed finite list, change of measure gives its overlap as
\[
 \exp(-M/4+A)\ \mathbb E_{\rm tilt}e^{-|V|/2}.                     \tag{7}
\]
For a countable list with \(M<\infty\), apply this to partial lists. Their product densities converge in \(L^2\) under Haar, so their overlaps converge. Tilted logarithm sums converge in \(L^2\) under the single consistent product of tilted probabilities, by summability of means and variances. Thus (7) and Berry–Esseen extend by passing to limits of the finite lists.

Along any sequence of finite or countable lists with \(M\to\infty\) and \(\sum a^3\) bounded, [Berry–Esseen for independent nonidentical variables](https://arxiv.org/abs/2602.06234v2) gives a Kolmogorov error \(O(M^{-3/2})\) from \(N(O(1),2M+O(1))\) (using the actual mean and variance). The function \(x\mapsto e^{-|x|/2}\) has bounded total variation \(2\), so its expectation differs from its Gaussian expectation by \(O(M^{-3/2})\). Integrating against the Gaussian density and using dominated convergence after multiplying by \(\sqrt M\) gives \( (2/\sqrt{\pi M})(1+o(1))\), since the integral of the test with respect to Lebesgue is \(4\). It follows that the overlap is asymptotic to
\[
                 \frac{2}{\sqrt{\pi M}}\exp(-M/4+A).               \tag{8}
\]

For the critical Poisson environment, \(\sum (a^*)^3\) is almost surely finite as above. For \(z<1\) the varying scale satisfies \(a_{\ell i}(t)^2=z^\ell(a^*_{\ell i})^2\), so
\[
 M=\frac12\sum_{\ell\ge3}\frac{z^\ell}{\ell}+Z+o(1)
   =\frac L2-\frac34+Z+o(1),\qquad A=H_*+o(1).
\]
The limits follow from the absolute summability just proved. Inserting these formulas into (8) proves (4).

For simultaneous transfer, choose \(K=\lfloor c\log_{d-1}n\rfloor\) as in Section 2. The marked coupling handles the laws of the two compressed TV variables with error probability \(o(1)\); this need not be a relative error estimate. By (3) and \(-\log(1-a_C^2)\le O(a_C^2)\) uniformly near \(t_*\),
\[
 \mathbb E R_S\le C\frac{z_n^{K+1}}{(1-z_n)(K+1)}
                        =o((1-z_n)^r)\quad\text{for every fixed }r>0
\]
on the short-cycle disjoint event, taking \(R_S\) there. The deterministic upper bound on that event is the sum over lengths \(>K\), so its expectation restricted to the event obeys the displayed bound. Condition (5) yields the last equality. The same estimate applies to the omitted marked Poisson sum of \(a_{\ell i}^2\). The retained squared sum is \(O_{\mathbb P}(1)+L/2\) as an upper bound by the coupling and the infinite Poisson formula; the fourth-power sum is \(O_{\mathbb P}(1)\) by its finite critical first moment. Thus \(P_S=O_{\mathbb P}(e^L)\), since \(\log\theta(a^2)=2a^2+O(a^4)\). Equation (1) shows that finite full versus finite retained overlap differs by \(o_{\mathbb P}((1-z_n)^{1/8}/\sqrt L)\). The infinite Poisson product also differs from its truncation by this order, by the \(L^2\) product martingale and the same tail/retained estimates there. This proves the transfer via (4).

At \(t=t_*\), use only the lower bound for the full TV from its short-cycle image, with the same \(K\). In the coupled finite Poisson prefix, \(M=(\log K)/2+O(1)\) almost surely and \(A\) converges, by the summability of \(Z,H_*\). Equation (8) yields \(O_{\mathbb P}(K^{-1/8}/\sqrt{\log K})\) for its overlap, proving (6) since \(K\asymp\log n\). Using only the lower bound for TV at this step is essential; (1) does not give a vanishing omitted error in this window.

## Sources and reproducibility

- [McKay, Wormald and Wysocka](https://users.monash.edu/~nwormald/papers/girth.pdf) give short-cycle Poisson approximation and overlap control, not the wrapped-noise compression and TV limits. The bounded inverse probability of simplicity is standard from the pairing model; see [Wormald, Models of random regular graphs, Section 2](https://users.monash.edu/~nwormald/papers/regsurveyfull.pdf).
- [Guido, Isola and Lapidus](https://preprints.ihes.fr/storage/LapidusM37.pdf) give the Ihara Euler product for prime nonbacktracking closed walks. This proof instead uses support-minimal circuits, exact Gaussian multiplicities on the retained disjoint family, and a one-sided loss of energy only on omitted circuits.
- [Dubédat and Falconet, Random clusters in the Villain and XY models](https://arxiv.org/abs/2210.03620) concern graph circle-spin models and their percolative reformulations. The quantity here is conditional TV on a specified quotient torus, with marked sparse Poisson limit and direct near-critical overlap.
- The [dense bipartite torus theorem](bipartite-cycle-torus.md) in this repository uses a Gaussian log-likelihood limit for dense two-factor graphs and a vanishing edge Fourier parameter. The sparse fixed-degree result above has a random marked product limit for a fixed edge scale; (1) also works for non-graphic totally unimodular matrices.
- Run **verify-sparse-circuit-torus.py** for exact finite circuit/flow inequalities and numerical near-critical product constants. The checks illustrate the identities; the limiting arguments are analytic.
