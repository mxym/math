# Several winding sectors can make a supplied path message exponentially multimodal

The [centered circular contraction](ring-lwe-compressed-circular-messages.md), [smooth-message criterion](ring-lwe-smoothed-forest-messages.md), and [unwrapped tilt](ring-lwe-unwrapped-forest-tilt.md) give different positive regimes. The following example explains why their message shapes cannot simply be presumed for arbitrary wrapped phases, even with a single common heat and a path.

## 1. Statement

For every number \(n\ge1\) of edges, there is a supplied signed-difference path, binary even modulus \(q\), and one common rational heat \(t>0\), with a description polynomial in \(n\), whose normalized final tree message has exactly \(2^n\) isolated points above a chosen positive threshold. Every point outside those isolated sites is smaller than that threshold by a fixed factor. The same set of sites is recovered by thresholding **any pointwise factor-two approximation** of the normalized message. Consequently explicit piecewise-monotone intervals, including piecewise log-linear intervals, or a finite linear combination of ordinary circular arc indicators require exponentially many pieces to represent such an approximation in this chart.

This is an obstruction to one uniform approximation representation. It says nothing about polynomial-time forward computation by a different representation, and does not assert hardness, input recovery, or any property of a deployed system.

## 2. Two modes from one equal-heat edge

Let \(p_1,\ldots,p_n\) be distinct odd primes, \(P=\prod_i p_i\), \(q=2P\), and \(t=q^{-4}\). One can take the first \(n\) odd primes, whose sizes are \(O(n\log(2n))\) by [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807). Each edge \(i\) is a plain coefficient difference \(x_{i-1}-x_i\) in \(C_q=\mathbb Z/q\). Give its argument \(z\) the product weight
\[
                       g_i(z)= f_t(z/q)^{p_i-1} f_t(z/q-1/2),     \tag{1}
\]
where \(f_t\) is the scalar circular heat density. Thus edge \(i\) has \(p_i\) explicitly listed scalar factors with the **same** heat, at phases zero or one half. Give the first endpoint one unary \(f_t(x_0/q)\), and no other vertices unary weights. The total number of factors, their phases, and the common heat and modulus in binary have polynomial description length.

For any real argument at distance \(d\in[0,1/2]\) from the integers, the real periodized formula gives
\[
                  f_t(y)=\sqrt{\pi/t}\, e^{-\pi^2 d^2/t}A_t(d),
        \qquad 1\le A_t(d)\le4 \quad (0<t\le1),
\]
as in the [interval summation primitive](ring-lwe-smoothed-forest-messages.md). For \(z\in C_q\) take \(d=\rho(z)/q\), with \(\rho\) circular distance to zero in residue units. The distance of \(z/q-1/2\) to the integers is \(1/2-d\). The energy in (1) is therefore
\[
       (p_i-1)d^2+(1/2-d)^2
             =p_i\left(d-\frac1{2p_i}\right)^2+\frac{p_i-1}{4p_i}.
\]
It has its two sampled minima at \(z=\pm k_i\), \(k_i=P/p_i=q/(2p_i)\), exactly on the grid. Every other point has excess energy at least \(p_i/q^2\). Hence its weight relative to either minimizing site's weight is at most
\[
                         4^{p_i} e^{-\pi^2p_i q^2}.
\]
The two minimizing-site weights are equal by reflection symmetry. After normalization, the resulting law differs from the fair distribution on \(\{\pm k_i\}\) in total variation at most \(q4^{p_i}e^{-\pi^2p_iq^2}\le e^{-q^2}\). The unary normalized law differs from the point mass at zero by at most \(4q e^{-\pi^2q^2}\le e^{-q^2}\) by the same energy gap.

## 3. Convolution and the representation bound

Along the path, with no internal unary factors, the message normalized by its total mass is precisely the convolution of the normalized edge laws and the first unary. This follows by summing the translated kernel over the terminal argument: the uniform averaging constants cancel on normalizing. Convolution with any probability law contracts total variation, so it differs by at most \((n+1)e^{-q^2}<2^{-n-4}\) from the law of the fair signed sum \(\sum_i\epsilon_i k_i\), \(\epsilon_i=\pm1\) independent.

The \(2^n\) sums are distinct modulo \(q\). Reducing a collision modulo \(p_i\) kills all summands except \(k_i\), a unit there, and forces the two signs to agree because \(p_i\) is odd. Every \(k_i\) is odd and \(q\) is even, so all sites have the same parity. Thus they are isolated in the cyclic order, with at least one site not in the support between any two. The ideal law gives each such site probability \(2^{-n}\); for the actual law the pointwise error is at most \(2^{-n-4}\) by its TV bound. Even after a pointwise factor-two approximation the high sites are \(>2^{-n-2}\), and the rest are \(<2^{-n-2}\).

Any monotone function on an interval has a connected superlevel set there; in any explicit such piecewise-monotone representation the total number of superlevel components is at most the number of pieces. Any sum of \(m\) circular arc indicators, even with signed weights, is constant between the at most \(2m\) arc boundaries, and has at most \(m\) superlevel components when both levels occur. Thus these representations cannot have size polynomial in the given binary input.

This example can be embedded among fully given dyadic difference rows: choose a dyadic length at least \(n+1\), take copies of the row \(1-X\), and retain the ordinary path coefficient positions in as many copies as (1) specifies at each edge, omitting the twisted wrap position. One declared coefficient of the identity row supplies the first unary. Each factor is a known wrapped Gaussian at a prescribed rational phase. This is not an assertion about iid random public coefficients. The limiting ideal message itself has a short modular description by its independent signs, so the exponential interval size is especially not evidence of inherent computational hardness.

The standard-library companion `verify_ring_lwe_wrapped_path_multimodality.py` checks exact energy gaps and the CRT/isolation arithmetic on synthetic instances. The analytic tail bound is proved above.
