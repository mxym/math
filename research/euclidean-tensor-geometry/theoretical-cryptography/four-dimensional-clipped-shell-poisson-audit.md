# A Poisson truncation obstruction for the four-dimensional clipped shell

The [four-dimensional clipped count identity](https://github.com/mxym/math/blob/b1a9a90f13dee2e969e80f75e74ae5a9862c0dde/research/euclidean-tensor-geometry/theoretical-cryptography/four-dimensional-unitary-divisor-count-identity.md) leaves an exact lattice count in a thin shell. The Poisson identity applies after ordinary bounded smooth localization, but it does not give a small absolute remainder. For the actual shell family, we prove that retaining \(o(\sqrt N)\) height frequencies can give a value tending to zero when the lattice count is one, **even if all horizontal frequencies at each retained height frequency are included exactly**. This is a limitation of that particular form of dual truncation, not a bit-complexity lower bound for a theta transformation or an arbitrary counting method.

## 1. Smooth localization and the absolute error target

Keep the notation \(B=N^2+1,\ D=NB,\ T=4N^2,\ S=8(T+1)^2\) and
\[
G(z,t)=P(z)-Dt+t^2/S,\quad
P(x,y,u)=D(1+x^2+y^2+u^2)+N(xy-N)+B((x+y)u-1).
\]
Here \(z=(x,y,u)\), \(N\ge 3\), and \(2\le R\le\lfloor\sqrt N\rfloor\). The box is
\(\mathcal B=[2,R]\times[2,N]\times[0,N-1]\times[0,T]\). Let \(W=\mathcal B\cap\{-1/2<G\le 1/2\}\) and \(C=|W\cap\mathbb Z^4|\). The count is finite. By the gap in the pinned identity, inside this box the lattice values are in \([0,1/8)\) when \(P(z)-Dt=0\), and outside \((-1/2,1/2)\) otherwise.

Let \(\mathcal B^+\) enlarge each coordinate interval of \(\mathcal B\) by \(1/4\) at both ends. Fix an absolute constant \(A\ge 1/2\). Consider any \(F\in C^\infty_c(\mathbb R^4)\) such that
\[
|F|\le1,\qquad
\operatorname{supp}F\subset \mathcal B^+\cap\{|G|\le A\},\qquad
F|_{\mathbb Z^4}=\mathbf 1_W|_{\mathbb Z^4}.
\tag{1}
\]
This class is nonempty even for \(A=1/2\): take a smooth plateau equal to 1 on \([0,1/8]\) and supported in \((-1/2,1/2)\), composed with \(G\), and multiply by a bounded smooth box plateau equal to 1 on \(\mathcal B\). The padding introduces no new lattice points, including at fixed or closed-coordinate endpoints. The approximation is exact at lattice points, not just in an integral norm.

Use the transform with exponential \(e^{-2\pi i \xi\cdot x}\). Classical Poisson gives \(C=\sum_{n\in\mathbb Z^4}\widehat F(n)\), absolutely for each \(F\); see [Zhong–Ren–Runborg–Tsai, Lemma 2.1](https://doi.org/10.1007/s10543-024-01051-8). To certify this integer by usual rounding the *total absolute error of the final value* must be strictly less than \(1/2\); an estimated tail that is small only after normalization by a growing quantity does not give that guarantee. For a difference of two approximated counts with independent absolute error bounds, the sum of the two bounds must be less than \(1/2\), unless cancellation is certified separately. The obstruction below concerns the signed remainder for the **single** shell, so it does not assume that the two tails have the same sign or fail to cancel.

## 2. A uniform bound on each whole height-frequency group

For \(k\in\mathbb Z\) define the full group
\[
b_k=\sum_{\ell\in\mathbb Z^3}\widehat F(\ell,k).
\]
This group is an analytic quantity, not a proposed computable primitive. Partial Poisson gives
\[
b_k=\sum_{z\in\mathbb Z^3}\int_{\mathbb R}F(z,t)e^{-2\pi i kt}\,dt.
\tag{2}
\]
For fixed \(k\), the integrated function of \(z\) is compactly supported and smooth, and its three-dimensional transform is precisely \(\widehat F(\cdot,k)\). These hypotheses also justify the ultimate rearrangement \(\sum_k b_k=C\).

On the entire enlarged height interval \([-1/4,T+1/4]\),
\[
-\partial_tG=D-2t/S\ge D-1>0.
\]
For each \(z\), the interval where \(|G(z,t)|\le A\) consequently has length at most \(2A/(D-1)\) after intersecting the enlarged height interval. The number of eligible horizontal integer \(z\)'s is exactly \(M=(R-1)(N-1)N\). Bounding (2) in absolute value yields, uniformly over \(k\), \(F\), and the allowed \(N,R\),
\[
|b_k|\le \frac{2AM}{D-1}.
\tag{3}
\]
In particular, for every finite \(I\subset\mathbb Z\), not necessarily an interval,
\[
\left|C-\sum_{k\in I}b_k\right|\ge C-\frac{2AM}{D-1}|I|.
\tag{4}
\]
The same bound holds for a weighted sum if \(|I|\) is replaced by the sum of absolute weights. The claim about unweighted truncation is for entire groups, not for arbitrary four-dimensional selections retaining only parts of these groups. The bound is on the actual grouped approximation, not merely on an estimate obtained by summing absolute values of the omitted terms.

As an explicit mathematical witness, take \(N=2p\) for an odd prime \(p\ge5\) and \(R=\lfloor\sqrt N\rfloor\). In the pinned count identity \(x=2\) gives the one point; \(p\) and \(2p\) both exceed \(R\). Thus \(C=1\). Already \(N=22,R=4\) gives \((x,y,u,t)=(2,11,17,425)\), with \(P=425D\) and \(0\le 425^2/S<1/8\). The witness is not generated from data with an unknown factor. Because
\[
\frac{D-1}{M}=\Theta(N/R)
\]
uniformly for allowed \(R\), absolute error below \(1/2\) requires more than \((D-1)/(4AM)=\Omega_A(\sqrt N)\) height frequencies in this infinite family. With \(R=3\) and the same \(N=2p\) the full-dimensional boxes instead give \(\Omega_A(N)\). Any symmetric height cutoff with \(o(\sqrt N)\) modes in the first family yields a real value tending to 0 and therefore rounds to the wrong parity. The proof does not use any estimate of phases within the three other directions or any global ellipsoid aspect-ratio comparison.

The same derivative bound gives a simple volume discrepancy for these examples: the unsmoothed real shell has volume at most \((R-2)(N-2)(N-1)/(D-1)=O(R/N)\). This tends to zero in the one-point family despite its exact lattice count of one.

## 3. Clipping changes the Fourier hypothesis, not just the constant

For \(R>2\), each clipped body \(K_\pm=\mathcal B\cap\{G\le\pm1/2\}\) has an entire top face. The inequalities \(P/D>0\) (in fact \(P/D>7\)) and \(P/D\le 3N^2+2+2N\) on the original horizontal box show that the bottom face \(t=0\) is empty and the full horizontal box occurs at \(t=T\). Indeed \(N^2-2N-2\ge1\) for \(N\ge3\), and \(T^2/S<1/8\). Let \(a_\pm(t)\) be the horizontal slice volume for \(0\le t\le T\). For fixed \(y,u\), \(\partial_x P\ge 4D\) on \(x\in[2,R]\). Thus the allowed \(x\)-length is a clipped inverse of a strictly increasing function, Lipschitz with constant at most \(1/(4D)\) in its threshold \(Dt-t^2/S\pm1/2\). The threshold is \(D\)-Lipschitz on \([0,T]\). Integration in \(y,u\) makes \(a_\pm\) Lipschitz. Writing \(V=(R-2)(N-2)(N-1)\), one-dimensional integration by parts and the Riemann–Lebesgue lemma give, at positive integers \(k\) tending to infinity with \(N,R\) fixed,
\[
2\pi i k\,\widehat{\mathbf1}_{K_\pm}(k e_4)
=-V+\int_0^T a_\pm'(t)e^{-2\pi i kt}\,dt
=-V+o(1).
\tag{5}
\]
Here \(e^{-2\pi i kT}=1\) and the bottom endpoint contributes zero. Thus the usual \(O(|k|^{-5/2})\) decay of a smooth, positively curved four-dimensional body fails for either clipped body even at one fixed \(N,R\); compare [Colzani–Gariboldi–Gigante, Lemma 2.2](https://doi.org/10.1007/s12220-020-00479-y). The leading term in (5) **cancels for the difference**, so (5) alone would not establish the shell obstruction. Equations (2)–(4) do.

## 4. What the published theta and shell results do and do not supply

* [NIST DLMF 21.2.1 and 21.5.4](https://dlmf.nist.gov/21.5.E4) give the transformation for the full Riemann theta series with positive-definite imaginary quadratic part. This is an identity for that Gaussian series, not for the Gaussian times a clipping indicator or a compactly supported weight. The absolute tail estimates in [Deconinck–Heil–Bobenko–van Hoeij–Schmies, Theorems 2–3](https://page.math.tu-berlin.de/~bobenko/papers/2003_Bob_DHvHS.pdf) estimate a Riemann theta value (after factoring out its explicit exponential growth) by truncating its Gaussian summand. They estimate neither the clipping/localization bias nor the error of extracting a sharply localized lattice count from theta values. In particular these results do not contradict (4).
* [Buterus–Götze–Hille–Margulis, Theorem 1.9 and Corollary 2.4](https://doi.org/10.1007/s00222-021-01086-6) estimate a Gaussian-weighted shell count and the uncut positive-definite ellipsoid discrepancy respectively, with \(d\ge5\). Theorems of that form have an error with geometric and scale dependence; the quoted assertions have neither the four-dimensional hypothesis nor a certified absolute error below \(1/2\) for this moving clipped family. The facet calculation explains a separate issue with transferring smooth-curvature estimates, even when the curvature literature allows \(d=4\).

Relative asymptotics, average discrepancy, and exact convergent identities should not be interpreted as certified parity for the supplied box. The new content here is (3)–(5) for the prescribed geometric family; the [earlier ball-interface note](https://github.com/mxym/math/blob/3844ac6/research/euclidean-tensor-geometry/theoretical-cryptography/four-dimensional-ellipsoid-ball-interface-audit.md) instead concerns rational affine normalization and documented counting/optimization inputs. None of these bounds excludes a proof using a different resummation, a transformed lattice with another organization, a different representation of the weight, or exact arithmetic cancellation. In particular the number of retained height frequencies in (4) is not a lower bound on general arithmetic operations or on bit time. No counting or recovery procedure is asserted.
