# The eight-dimensional cutoff for the conductor profile of a radialized product Gaussian

**Scope.** This is a distribution theorem for a fully specified, coefficient-independent discrete Gaussian and a specified radial averaging operation. It concerns an abstract local quotient, not a reconstruction problem or a choice of cryptographic parameters.

Fix a prime \(p\), an exponent \(e\ge1\), and a coordinate dimension \(d\ge1\). On \(\mathbb Z^d\) take independent coordinates of width \(s>0\), with mass proportional to \(\exp(-\pi\|z\|^2/s^2)\). Reduce modulo \(p^e\) and average by a uniform element of \(\operatorname{GL}_d(\mathbb Z/p^e)\), obtaining a law \(\mu\) on \(R_{\mathrm{add}}=(\mathbb Z/p^e)^d\). Equivalently, equip this additive group with the unramified ring structure
\[
 R=(\mathbb Z/p^e)[T]/(P)
\]
for any monic degree-\(d\) polynomial \(P\) irreducible modulo \(p\), in the coefficient basis, and multiply the original reduced vector by a uniform unit of \(R\). In either averaging, the orbit of an element is precisely all points with the same truncated coordinate content (the largest \(j\le e\) for which it is in \(p^j R\)). For linear changes this follows by sending a primitive vector to the first standard basis vector modulo \(p^e\). For the ring, a point of content \(j<e\) is \(p^j\) times an element not in \(pR\), hence a unit (an inverse modulo \(p\) lifts over the nilpotent ideal \(pR\)); this gives the same orbit.

The additive Fourier spectrum of \(\mu\) is constant on each conductor shell: conductor \(r\) means the character is trivial on \(p^r R\) but not on \(p^{r-1}R\), with \(r=0\) for the trivial character. Denote that real Fourier value by \(F_r\).

**Main theorem.**

1. The uniform assertion \(F_{r+1}>F_r\) for every prime \(p\), width \(s\), and \(1\le r<e\), holds in exactly dimensions \(1,\ldots,8\). In every integer dimension \(d\ge9\) it is reversed at any prescribed adjacent pair by taking \(s/p^r=1\). More precisely, at any fixed \(p\) and normalized width \(t=s/p^r>0\), there is a unique real threshold \(d_*(p,t)>8\) with
   \[
    F_{r+1}>F_r\ \Longleftrightarrow\ d<d_*(p,t);
   \]
   equality and strict decrease occur at and above that threshold (for integer \(d\)). The threshold is invariant under \(t\mapsto1/t\).
2. An exact decomposition into a convolution of independent factors each mixing zero and a uniform ideal exists precisely when the entire sequence \(F_0,\ldots,F_e\) is nonincreasing. Thus for \(2\le e\) and \(d\le8\) it never holds for the averaged Gaussian, while for \(d\ge9,\ e=2,\ s=p\) it does hold. The minimal summed extra activation intensity of any convolution by ideal mixtures that brings the given law into this class is
   \[
     V=\sum_{r=1}^{e-1}\big[\log(F_{r+1}/F_r)\big]_+.
   \]
   This minimum is among extra convolutions of the stated kind, not among arbitrary changes of the given law.
3. For fixed \(p,d\), in the broad-width regime \(s/p^e\to\infty\) the law tends to uniform even in pointwise relative error, but its minimal extra intensity is
   \[
       V=\pi s^2(p^{-2}-p^{-2e})-d(e-1)\log p+o(1).
       \tag{1}
   \]
   This is uniform along such sequences even if \(e\) grows. In particular for fixed \(e\ge2\) the intensity diverges. Exact membership in the ideal-activation model is not implied by closeness to uniform.

## 1. The conductor spectrum and its sign problem

Write
\[
 \Theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2/t^2},\qquad
 H(t)=\Theta(1/t),\qquad \Theta(t)=tH(t),
\]
the last equality by Poisson summation. The characters of conductor at most \(r\) form the annihilator of \(p^rR\), of size \(p^{dr}\). Summing the unaveraged characteristic function over that annihilator gives \(p^{dr}\Pr(X\in p^rR)\). Subtract the corresponding \(r-1\) sum and divide by the number of conductor-\(r\) characters. As the product Gaussian has \(\Pr(X\in p^rR)=(\Theta(s/p^r)/\Theta(s))^d\), this proves the formula
\[
 F_r=\frac{p^d\Theta(s/p^r)^d-\Theta(s/p^{r-1})^d}
              {(p^d-1)\Theta(s)^d},\qquad 1\le r\le e.
 \tag{2}
\]
Here shell averaging is valid on the dual since the action of \(\operatorname{GL}_d\) by inverse transpose is transitive on each dual content class, and its content class is the conductor shell with the corresponding complementary exponent. Each unaveraged Fourier coefficient is strictly positive by the Gaussian Poisson formula; it is strictly below 1 at a nontrivial character since the reduced law has full support. The same holds for the averages.

Set \(t=s/p^r\) and
\[
 u=\frac{\Theta(t/p)}{\Theta(t)},\qquad
 v=\frac{\Theta(pt)}{p\Theta(t)},\qquad w=p^{-1}.
\]
By strict increase of \(\Theta\) and the Poisson identity, \(w<u,v<1\); inversion of \(t\) swaps \(u,v\). The sign of \(F_{r+1}-F_r\) in (2) is exactly the sign of
\[
 u^d+v^d-1-w^d. \tag{3}
\]
To analyze changes with \(d>0\), order \(u\ge v\) by symmetry and put \(a=-\log u,\ b=-\log v,\ c=-\log w\), so \(0<a\le b<c\). Then
\[
 \frac{1-u^d}{v^d-w^d}=\frac{\int_0^a e^{-dx}\,dx}{\int_b^c e^{-dx}\,dx}.
\]
The ratio strictly increases with \(d\): the derivative of its logarithm is the exponential-weighted mean of \(x\) on \([b,c]\) minus that on \([0,a]\), strictly positive. It tends to infinity since the numerator integrates a neighborhood of zero and the denominator starts at \(b>0\). Thus it suffices to prove (3) positive at \(d=8\) for all \(p,t\), and negative at \(d=9,t=1\). This also produces the unique threshold by continuity, rather than just the integer cutoff.

## 2. The uniform dimension-eight inequality

We prove the inequality for every real \(p\ge2\), so prime-specific phenomena are not used in this step. By inversion it suffices to take \(t\ge1\). Equivalently the desired sign is
\[
 \Theta(t/p)^8+(\Theta(pt)/p)^8>(1+p^{-8})\Theta(t)^8. \tag{4}
\]
Let \(B(t)=t^8(H(t)^8-1)=\Theta(t)^8-t^8\).

**A monotonic bound on the correction.** Put \(b=\pi t^2\). Termwise differentiation yields \(-tH'(t)\ge2b(H(t)-1)\). It follows that \(B'(t)<0\) if \(\sum_{j=0}^7 H(t)^{-j}<2b\). To see the latter, it suffices to replace \(H(t)\) by \(1+2e^{-b}\). Write \(S(b)=\sum_{j=0}^7(1+2e^{-b})^{-j}\). We have \(2e^{-\pi}\in(0.086,0.087)\), hence \(S(\pi)\le\sum_{j=0}^7 1.086^{-j}<2\pi\). For \(b\ge\pi\),
\[
 S'(b)=\sum_{j=1}^7 \frac{j(2e^{-b})}{(1+2e^{-b})^{j+1}}.
\]
Each summand decreases with \(b\), because \(x/(1+x)^{j+1}\) increases for \(0<x<1/j\). At \(b=\pi\) the sum is bounded above by \(0.087(6+22/1.086^5)<2\), splitting \(j=1,2,3\) from \(j=4,5,6,7\). So \(S(b)<2b\) for the full range as needed.

We will use \(B(1)<0.95\), \(B(13/10)<0.68\), and \(H(t)^8-1<17e^{-\pi t^2}\) for \(t\ge17/10\). To check them, if \(z=e^{-\pi t^2}\) then
\[
 H(t)\le1+\frac{2z}{1-z^3},
\]
using consecutive square gaps at least 3. At \(t=1\), \(z<0.04322\) gives \(H(1)<1.087\) and hence the first bound. At \(13/10\), \(z<1/200\) gives the second. At \(17/10\) and above, \(z<1/8000\), and the bound \(H(t)\le1+2.001z\) and the mean-value inequality for the eighth power give the last bound. All decimal bounds in this proof denote rational numbers; the accompanying checker certifies their comparisons with the required exponentials by rational series bounds.

* If \(1\le t\le13/10\), then \(\Theta(t/p)^8+(\Theta(pt)/p)^8\ge1+t^8\), using \(\Theta(y)\ge\max(1,y)\). The right side of (4) is at most \(t^8+(13/20)^8+(257/256)0.95<t^8+1\).
* If \(13/10\le t\le17p/20\), use the same lower bound. Now the right side is at most \(t^8+(17/20)^8+(257/256)0.68<t^8+1\).
* If \(t\ge17p/20\) then \(t\ge17/10\). By Poisson and the binomial inequality,
  \[
    t^{-8}\Theta(t/p)^8=p^{-8}H(t/p)^8
       \ge p^{-8}(1+16e^{-\pi(t/p)^2}).
  \]
  Also \(t^{-8}(\Theta(pt)/p)^8=H(pt)^8\ge1\). After canceling \(1+p^{-8}\), (4) follows if \(e^{\pi t^2(1-p^{-2})}>(17/16)(p^8+1)\). This holds already at \(t=17p/20\): at \(p=2\) the left side exceeds \(e^6>300\), the right side is less than \(274\), and the logarithmic gap increases thereafter since its derivative in \(p\) is at least \(2\pi(17/20)^2p-8/p>0\).

These ranges prove (4). At \(t=1\), \(u=v=\Theta(1/p)/\Theta(1)<1.00001/1.086\); indeed \(H(2)=\Theta(1/2)<1.00001\) by the same series bound. Consequently \(2u^9<1\), making (3) negative for all \(d\ge9\) at this width. This completes the sharp cutoff.

## 3. Exact representation and minimum additional convolution

For any radial law with strictly positive shell values and \(F_0=1\), consider a factor
\[
  \eta_j=e^{-\lambda_j}\delta_0+(1-e^{-\lambda_j})U_{p^jR},
       \qquad \lambda_j\ge0,\quad 0\le j<e.
\]
At conductor \(r\), its Fourier value is 1 for \(r\le j\) and \(e^{-\lambda_j}\) for \(r>j\). Multiple factors at the same ideal combine by adding their intensities. Thus matching a given radial law with such factors forces
\[
   F_r=\exp\Big(-\sum_{j<r}\lambda_j\Big),
       \qquad \lambda_j=\log(F_j/F_{j+1}).
 \tag{5}
\]
Conversely, when these intensities are nonnegative, the resulting convolution has exactly the same Fourier spectrum and hence the same law. Allowing a factor with zero Fourier value cannot help represent any strictly positive spectrum; the zero ideal contributes nothing.

When the law itself need not satisfy (5) with nonnegative intensities, an additional ideal-mixture convolution with intensities \(b_j\ge0\) changes the formal vector in (5) to \(\lambda_j+b_j\). To make it nonnegative, each \(b_j\) must be at least \([-\lambda_j]_+\), and those choices suffice, proving minimality of the claimed sum \(V\). This repair moves the law in total variation by at most \(1-e^{-V}\), by coupling and noting that no extra ideal activates with probability \(e^{-V}\). For \(d\le8,\ e\ge2\), the repaired spectrum is \(F_1\) on all nontrivial conductors, so the repaired law is just \(F_1\delta_0+(1-F_1)U_R\). In dimension at least nine with \(e=2,\ s=p\) the original spectrum is already strictly decreasing, so both factors can be used without repair.

This is the chain version of the elementary product-order inversion: for a positive radial law on several such chains, a factor at ideal exponent vector \(j\) multiplies the spectrum \(F(r)\) by \(e^{-\lambda_j}\) exactly when \(j\not\ge r\). Put \(\ell(r)=-\log F(r)\) and let \(E\) be the top conductor vector. Then
\[
  \ell(E)-\ell(r)=\sum_{j\ge r,\ j\ne E}\lambda_j.
\]
The formal intensities are uniquely obtained by mixed backward inversion of this upper cumulative sum, so exact membership and the minimum added intensity are determined by the sign and negative part of that vector as in the chain case. This observation at full-table size is not a claim of polynomial time in a succinct description of a high-dimensional correlated law.

## 4. Broad width: large exact repair despite uniformity

Fix \(p,d\), and write \(t_r=s/p^r\). Uniformly for \(t_r\ge s/p^e\to\infty\), expansion of the theta series gives
\[
 H(t_r)^d-H(pt_r)^d
     =2d\,e^{-\pi t_r^2}(1+o(1)).
\]
Indeed the first shell term of \(H(t)^d\) is \(2d e^{-\pi t^2}\), with remaining terms \(O_d(e^{-2\pi t^2})\); the term from \(pt_r\) is smaller by an exponentially vanishing relative factor. Substituting in (2) after applying Poisson to both numerator terms gives
\[
 F_r=\frac{2d}{p^d-1}\,p^{-d(r-1)}
                     e^{-\pi(s/p^r)^2}(1+o(1)),
\]
uniformly in \(r\). The log ratio of adjacent values then has positive main part \(\pi(p^2-1)t_{r+1}^2-d\log p\), which tends to infinity uniformly. The summed positive ratios telescope to \(\log(F_e/F_1)\), proving (1) without summing an unbounded number of error terms. For \(e=1\) the sum is empty and the formula gives zero.

On the other hand, before radialization the total Fourier coefficient sum in one coordinate modulo \(p^e\) is \(H(s/p^e)/H(s)\): in the Poisson formula for the coefficient at \(a/p^e\), summing all such residues combines the translates into \((1/p^e)\mathbb Z\). In dimension \(d\) the sum is the \(d\)-th power, and radialization preserves it and nonnegativity. By Fourier inversion,
\[
 \max_x\left||R|\mu(x)-1\right|
    \le \left(\frac{H(s/p^e)}{H(s)}\right)^d-1
    =O_d(e^{-\pi(s/p^e)^2}).
\]
Hence being near Haar does not imply that the *given law* can be placed in the exact ideal-mixture model by a low-intensity ideal convolution. It may still be close to a different law within the class; these are different operations.

## Prior mathematical context

* [Faulhuber–Steinerberger, *Optimal Gabor frame bounds for separable lattices and estimates for Jacobi theta functions*](https://arxiv.org/abs/1601.02972) develops logarithmic derivative and convexity inequalities for Jacobi theta functions in a different optimization setting. The Poisson relation and Gaussian theta machinery used here are classical. The adjacent conductor-shell sign concerns the two-scale inequality (4), with its particular exponent threshold and simultaneous \(p\)-quantifier.
* [Machida–Shibakov, *Scott functions, their representations on domains, and applications to random sets*](https://arxiv.org/abs/1810.03039) gives the general semilattice cumulative-sum and difference perspective. The Fourier criterion is an explicit instance of such inversion applied to the **logarithm** of the conductor profile; no general inversion theory is claimed.
* The [CRT ideal-activation model](crt-ideal-forward-approximation.md) assumed an exact positive independent ideal decomposition. The result above tests that assumption on a different, explicitly specified averaged Gaussian distribution: it often fails, even when the law is arbitrarily close to uniform. No analogous conclusion is asserted for an unaveraged source, ramified/nonuniform coefficient covariance, or a practical parameter set.
