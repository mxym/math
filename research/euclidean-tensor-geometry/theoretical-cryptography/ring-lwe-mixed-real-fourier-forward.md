# A mixed real–Fourier approximation certificate for known wrapped ring laws

A narrow wrapped Gaussian should be summed over nearby grid symbols, while a broad one should be summed over small Fourier frequencies. The two choices can be made **at different output coordinates of the same specified affine law**. The algebraic coupling is a bicharacter on two separate modules. Over a composite modulus this is not in general a bilinear form with integer coefficients modulo \(q\); allowing a rational lift is essential. A small local weighted-neighborhood condition after this change of representation yields deterministic polynomial-bit forward evaluation, even with unbounded graph degree and a binary-encoded unfactored modulus.

## 1. Scope and statement

Let \(q\ge2\), let \(C\le(\mathbb Z/q)^N\) be a fully supplied additive subgroup by a generator matrix, and let \(\xi\in(\mathbb Z/q)^N\) be a supplied translation. The forward law is uniform on \(\xi+C\), divided by \(q\) and convolved coordinatewise on \(\mathbb R^N/\mathbb Z^N\) with independent wrapped Gaussians. Its density is
\[
 F(y)=\frac1{|C|}\sum_{c\in C}\prod_{i=1}^N
 f_{t_i}(y_i-(\xi_i+c_i)/q),\qquad
 f_t(x)=\sum_{m\in\mathbb Z}e^{-tm^2}e^{2\pi i m x}.                 \tag{1}
\]
The heats \(t_i>0\) and the evaluation point \(y\) are rationals in binary. Set \(\phi=y-\xi/q\bmod1\) and choose its shortest scalar representatives. The reference grid point \(\xi/q\) is specified as part of the forward model; the computation does not find or choose such a point from observations.

Partition the coordinates into real coordinates \(P\) and Fourier coordinates \(D\). Let
\[
 U=\operatorname{pr}_P C,\quad K=\{b:(0,b)\in C\},\quad V=K^\perp
\]
with orthogonality under the ordinary \(\mathbb Z/q\) dot product. Choose modular checks for \(U,V\) and a rational matrix \(B\) that lifts \(U\) through \(C\): for every integer \(a\) with \(\bar a\in U\), \(Ba\) is integer and \((\bar a,\overline{Ba})\in C\). Such data are computable in bit-polynomial time without factoring \(q\); the proof gives a construction. Define \(G\) on the \(N\) coordinates by:
- completing each check support for \(U\) or \(V\) to a clique on its own side;
- joining \(i\in P\) to \(j\in D\) when \(B_{ji}/q\) is not integer.

One may use any supergraph instead. Define rational \(w_i\), integer \(l_i\), and dyadic \(b_i\) by
\[
 w_i=\begin{cases}(1-2q|\phi_i|)/(q^2t_i),& i\in P,\\t_i,& i\in D,\end{cases}
 \qquad l_i=\lfloor w_i/2\rfloor,\qquad b_i=2^{-l_i}.
\]
Suppose the following:
\[
 |\phi_i|<1/(2q)\quad(i\in P),\qquad
 \max_i\sum_{j\in N_G[i]}b_j\le 2^{-12}.                            \tag{2}
\]
The cold-coordinate bound incorporates distance to the boundary of the specified reference cell; there is no restriction on \(\phi_j\) for \(j\in D\). For any rational \(0<\varepsilon<1\) there is a deterministic algorithm returning \(\widetilde L\in\mathbb Q\) such that
\[
                         |\widetilde L-\log F(y)|\le\varepsilon     \tag{3}
\]
in time polynomial in input bit length and \(1/\varepsilon\). The polynomial exponent is absolute, independent of \(q\), graph degree, and graph width. Thus the answer specified in log scale is a multiplicative approximation; one cannot in general demand an ordinary rational for \(F\) with polynomial-length numerator and denominator when the rational heat is very small.

**Ring specialization.** For \(R_q=(\mathbb Z/q)[X]/(X^n+1)\), the coefficient image \(C=\{(A_1s,\dots,A_\ell s):s\in R_q\}\) of any supplied rows is one instance, including independently uniform public rows with the stipulated uniform input law. The coordinate model is the ordinary wrapped product Gaussian; for a power-of-two cyclotomic basis a canonical spherical Gaussian is a coefficient-spherical Gaussian after deterministic scaling. The present computation can have different row or coordinate widths. For any ring row design, even a complete \(G\) satisfies (2) if \(l_i\ge 12+\lceil\log_2 N\rceil\) for every \(i\). In particular, one or more thin rows, within, for example, \(1/(4q)\) of a fixed supplied forward grid point coordinatewise, can coexist with arbitrary evaluations on broad rows; there is no sparsity hypothesis on the public multiplications in this example and no statistical accuracy floor in (3). Its thin-row evaluation region is explicitly restricted, and these widths do not describe the general same-width Ring-LWE experiment. The theorem is neither a search algorithm nor a decision procedure for standard Ring-LWE. It computes a known density on a promised region, no matter how the public rows were chosen.

## 2. Partial Fourier identity and the lift

Write \(W_i(a)=f_{t_i}(\phi_i-a/q)\) and, for \(j\in D\), set
\[
 \widehat W_j(k)=q^{-1}\sum_{a\bmod q}W_j(a)e^{2\pi i k a/q}
   =\sum_{m\equiv k\bmod q}e^{-t_jm^2}e^{2\pi i m\phi_j}.           \tag{4}
\]
It follows in particular that \(\widehat W_j(0)=f_{q^2t_j}(q\phi_j)>0\).
For each \(\bar a\in U\), the hot fiber is \(\overline{Ba}+K\). Character orthogonality and \(|C|=|U||K|\) give
\[
 F(y)=\frac{\prod_{i\in P}W_i(0)\prod_{j\in D}\widehat W_j(0)}
                  {|U|}\ Z(1),                                  \tag{5}
\]
where, using one shortest signed representative for every residue including at an even tie,
\[
 Z(z)=\sum_{a\in U,\,k\in V}
 e^{-2\pi i k^{\mathsf T}Ba/q}
 \prod_{i\in P}\frac{W_i(a_i)}{W_i(0)}
 \prod_{j\in D}\frac{\widehat W_j(k_j)}{\widehat W_j(0)}
 z^{\sum_{i\in P}l_i a_i^2+\sum_{j\in D}l_j k_j^2}.               \tag{6}
\]
The phase itself is independent of representatives: \(Ba\) is integral on the inverse image of \(U\), and \(Bqe_i\bmod q\in K\), since \(qe_i\bmod q=0\). Thus (6) is a partial Fourier transform, not a replacement of the affine code by an unrestricted product. The \(z\) insertion uses the fixed representative. Conjugate hot terms are paired (even tie symbols have the same cost), so \(Z(z)\) has real coefficients.

For the lift, use the inverse-image lattice \(L_U=\{a\in\mathbb Z^P:\bar a\in U\}\) with full integer column basis \(P_0\) obtained from its generators and \(qI\). Using the public generator of \(C\), lift each column \(p_i\) to \((\bar p_i,\bar h_i)\in C\), and put \(B=H P_0^{-1}\) for the integer column matrix \(H=(h_i)\). This establishes the required property and \(qB\) integral. For instance, if \(q=4\) and \(C=\langle(2,1)\rangle\), then \(U=V=2\mathbb Z/4\) and \(B=1/2\) gives phase \(-1\) at \((a,k)=(2,2)\). Every integer \(B\) would incorrectly give \(+1\). Empty sides require only the checks of the other side.

Membership and common-fiber calculations are ordinary systems of linear congruences, implemented by adjoining \(qI\) to integer generator matrices and using Hermite or Smith form. For example, lifted basis vectors are solved by the same integer system with the coefficients of the original generators retained; a congruence kernel is the projection of an integer kernel \([G\mid -qI]\) and its image generates \(K\). Checks for a subgroup follow from integer generators for its annihilator, since the standard character pairing is perfect. Finally \(|U|=q^{|P|}/\det L_U\) has polynomial bit length. These operations have bit-polynomial algorithms for binary matrices; no factorization of \(q\) is assumed.

## 3. A common cost bound for both sides

Write \(d=|a|_q\) for shortest residue magnitude. Under (2), \(l_i\ge12\), hence \(w_i\ge24\). For each nonzero label the normalized scalar weight in (6) has magnitude at most
\[
                              4 e^{-w_i d^2}.                     \tag{7}
\]
For \(i\in P\), use Poisson's real formula, with \(v=q\phi_i\), \(|v|<1/2\), and \(A=\pi^2/(q^2t_i)\). Keeping the zero lift in the denominator gives
\[
 \frac{W_i(a)}{W_i(0)}
 \le \sum_{m\equiv a\bmod q}\exp[-A(m^2-2mv)]
 \le \sum_{|m|\ge d}e^{-\pi^2w_i m^2}
 \le \frac{2e^{-\pi^2w_i d^2}}{1-e^{-\pi^2w_i}}\le 4e^{-w_i d^2}.
\]
The bounds use \(m^2-2mv\ge(1-2|v|)m^2\) for nonzero integer \(m\), and integer spacing with \(d\ge1\). For \(j\in D\), bound the numerator of (4) by \(2e^{-t_jd^2}/(1-e^{-t_j})\), and use
\(\widehat W_j(0)\ge1-2e^{-q^2t_j}/(1-e^{-q^2t_j})\); with \(t_j\ge24\), their ratio is at most \(4e^{-t_j d^2}\). Zero labels have normalized weight one.

Define \(Z_S(z)\) by allowing nonzero labels only in \(S\subseteq[N]\). For \(|z|\le2\), the sum of absolute scalar contributions over nonzero labels at site \(i\) is at most
\[
                 4\sum_{m\ne0}b_i^{m^2}\le 12 b_i=:A_i.
\]
Indeed \(e^{-w_i}2^{l_i}\le 2^{-l_i}\). This integer cost simultaneously controls analytic convergence and finite enumeration. For each support component \(\gamma\) of \(G[S]\), the associated exact support activity is the sum of the terms whose support is exactly \(\gamma\). No check meets two disconnected occupied components; if it meets one, outside coordinates contribute zero. Every nontrivial bridge phase uses an occupied edge. Consequently admissibility and all weights factor over support components. This holds also for a rational lift because each individually allowed component already belongs to \(U\times V\). Its own phase is therefore well defined. The activity modulus is at most \(\prod_{i\in\gamma}A_i\).

For clarity we give the zero-free and error argument directly. Put \(A_*=\max_i\sum_{j\in N_G[i]}A_j\le 12/4096<1/32\). Inductively, for every \(i\in S\), \(Z_S\) is nonzero on \(|z|\le2\) and
\[
                         |Z_S/Z_{S-i}-1|\le 4A_i.                \tag{8}
\]
The component containing \(i\) in a nonzero term is either absent or some connected \(\gamma\ni i\). Divide the deletion recurrence by \(Z_{S-i}\); by successive application of (8) on smaller sets, the term from \(\gamma\) involves a quotient of modulus at most
\[
 \prod_{j\in N_G[\gamma]\setminus i}(1-4A_j)^{-1}
 \le \exp((32/7)A_*|\gamma|)\le 2^{|\gamma|}.
\]
Here \(4A_j\le1/8\). For connected \(r\)-sets through \(i\), the sum of products of \(A_j\) is at most \(A_i(4A_*)^{r-1}\): give each a rooted ordered spanning tree, count at most \(4^{r-1}\) shapes, and sum even non-injective assignments to neighboring vertices by eliminating leaves. Thus the total ratio correction is at most \(2A_i/(1-8A_*)<4A_i\). The base is \(Z_\varnothing=1\); (8) completes the induction.

The branch of \(\log Z_S\) equal to zero at the origin is bounded in modulus by \(N\) on this disk, by summing the power-series logarithms of the vertex-deletion ratios in (8). The Cauchy estimate gives
\[
 \left|\log Z(1)-\sum_{r=1}^{L}[z^r]\log Z(z)\right|
       \le N2^{-L}.                                               \tag{9}
\]
Real coefficients and nonvanishing ensure the selected branch at 1 is the real log; (5) also shows positivity there.

## 4. Enumeration and finite-bit output

Let \(L=\lceil\log_2(8N/\varepsilon)\rceil\). For a coordinate set \(W\), the contribution
\[
                      \sum_{S\subseteq W}(-1)^{|W\setminus S|}\log Z_S
\]
vanishes if \(W\) is disconnected, by additivity on separate components. It has no term of degree at most \(L\) if \(\sum_{i\in W}l_i>L\): in the formal expansion of \(\log(1+(Z_S-1))\), every surviving product must use labels whose union of supports is all of \(W\). Summing these contributions over \(W\) is Boolean inversion. Thus it suffices to list connected \(W\) of this cost at most \(L\), and all subsets \(S\) of each one. There are \(N2^{O(L)}\) such \(W\): the same rooted-tree count with \(b_i\) in place of \(A_i\) bounds the sum of their cost weights by \(O(N)\), and each counted weight is at least \(2^{-L}\). An explicit enumeration starts at singletons, repeatedly adds a neighbor if the cost fits, and deduplicates vertex sets; every feasible connected set is reached in this way and there is only polynomial work per proposed extension. There are at most \(2^L\) subsets per \(W\).

Compute \(Z_S\bmod z^{L+1}\) by enumerating signed labels of allowed cost at most \(L\) on \(S\), with the supplied checks and bridge phases. One need try only the zero label and \(|m|\le\sqrt{L/l_i}\) labels at site \(i\), excluding noncanonical representatives. Each extendible prefix is already a full admissible-cost word when the remaining labels are set to zero, ignoring the modular checks until the end. The number of words for one \(S\) is at most
\[
             2^L\prod_{i\in S}\left(1+\sum_{m\ne0}2^{-l_i m^2}\right)
             \le e^{O(L)}.
\]
Thus the enumeration is independent of the numeric value of \(q\); cost comparisons can be made on integer exponents without expanding large dyadic denominators. The certificate (2) itself is checkable in polynomial bits: for each closed neighborhood, collect equal binary exponents and repeatedly carry two copies of \(2^{-a}\) to one copy of \(2^{-(a-1)}\). Each carry reduces the term count, and the resulting sparse binary sum compares to \(2^{-12}\) exactly without expanding gaps. Use the formal log series through degree \(L\), or its coefficient recurrence, on each \(Z_S\) and perform the displayed alternating sums. Entrywise modular tests and phase arguments use only bit-polynomial rational arithmetic.

Here are explicit precision details. In the hot weights, truncating the alias sum (4) at \(|m|=O(\sqrt{p+1})\) suffices for \(p\) binary places, since \(t_i\ge24\). This means iterating over a bounded integer range, not scanning the modulus. The denominator is bounded away from zero. In the cold sums use the nearest integer-period lift after rational reduction, factor out the Gaussian at that lift, and sum a normalized series with leading term one. The omitted terms after \(O(\sqrt{p+1})\) lifts have exponentially small total because \(t_i\le 1/(24q^2)\). The factor \(\sqrt{\pi/t_i}\) cancels in cold normalized weights. In their ratio the nearest-lift exponential of the numerator divided by that of \(W_i(0)\) is at most one: \(|q\phi_i|<1/2\) makes zero the nearest grid symbol. It is evaluated from the exponent difference, never by dividing two tiny floating-point numbers. For \(\log W_i(0)\) in (5), add \(\frac12\log(\pi/t_i)-\pi^2\phi_i^2/t_i\) separately to the log of the normalized period sum. The large term has bit-polynomial integer-part length. The same analysis evaluates hot base logs; the bridge phase reduces a rational angle modulo 1 before evaluating the trigonometric function. Standard convergent series with range reduction evaluate log, exponential and the elementary constants in bit-polynomial time at this precision; exponentially small terms can be discarded by their exponent bounds.

Every coefficient of the truncated \(Z_S\) is bounded by \(e^{O(L)}\), by the word count and (7); the same loose bound applies to sums with each scalar weight perturbed by at most \(2^{-p}\). The degree-\(L\) log calculation uses sums of at most \(e^{O(L^2)}\) products of at most \(L\) bounded coefficients, so the amplification of coefficient errors is at most \(e^{O(L^2)}\) by telescoping products. Including enumeration and alternating-sum factors, \(p=O(L^2+\log(N+1)+\log(1/\varepsilon))\), with a sufficiently large absolute constant, controls the total arithmetic error in \(\log Z\) by \(\varepsilon/4\). One can round elementary inputs to dyadics then perform truncated arithmetic with exact rational real/imaginary pairs: all denominators divide a dyadic power of polynomial bit length times \(\operatorname{lcm}(1,\dots,L)\). Take enough extra places for the \(N+1\) base-log terms to cost \(\varepsilon/4\). With (9) the total is below \(\varepsilon\), establishing (3).

## 5. Comparison and what remains

The underlying Fourier identity is standard character orthogonality in a partial transform, in the spirit of [Forney–Vontobel](https://arxiv.org/abs/1102.0316) and [Mao–Kschischang](https://site.uottawa.ca/~yymao/impact/MaoKschischang05.pdf). Integer algebra uses [Kannan–Bachem](https://doi.org/10.1137/0208040). The zero-free Taylor and connected-set strategy follows [Patel–Regts](https://arxiv.org/abs/1607.01167); this repository's [one-sided weighted Gaussian coset note](weighted-check-gaussian-coset-fptas.md) already gives the weighted-cost version for a broad residue law and a single dual check system. The added point here is a **single mixed representation**, with true residue weights on one side and Fourier alias weights on the other, a rational cross phase over composite moduli, and a bit-polynomial log approximation under one certificate. It makes no novelty claim about the separate tools. The cyclotomic geometry context is [Lyubashevsky–Peikert–Regev](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf).

Unlike the preceding [typical-point product estimate](ring-lwe-typical-forward-and-monotone-width.md), this is pointwise for every supplied evaluation within its region and has freely prescribed accuracy; unlike a fixed-width transfer method it permits high degree and width. Its condition verifies small activities in a chosen representation. It does not certify general same-width data in intermediate heat, infer a missing reference point, produce labels from noisy data, or establish the classical or quantum complexity of ordinary Ring-LWE search or decision. The finite checker validates the mixed identity and composite bridge, exact component and Taylor cancellations, and finite scalar envelopes; the analytic and bit-complexity arguments do not depend on those enumerations.
