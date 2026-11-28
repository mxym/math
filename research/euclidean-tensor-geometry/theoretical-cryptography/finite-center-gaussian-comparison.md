# Exact Gaussian comparison on any finite set of lattice centers

Fix a full-rank lattice \(\Lambda\subset\mathbb R^d\) and a supplied nonempty finite set \(A\subset\Lambda\) of \(k\) distinct centers. At center \(\theta\in A\) the input has density
\[
                    g_t(x-\theta)=t^{-d}e^{-\pi\|x-\theta\|^2/t^2}.
\]
The required output at that center is the discrete Gaussian \(\theta+D_{\Lambda,s}\), with mass proportional to \(e^{-\pi\|j-\theta\|^2/s^2}\) at \(j\in\Lambda\). We compare these two families of distributions, with the requirement that a common Markov kernel maps each supplied source law to its corresponding target law exactly.

**Theorem.** On \(\mathbb Z\), such a kernel exists for every \(t>0\) whenever \(s^2-t^2\ge k+2\). More generally for each fixed \(\Lambda\) there is a finite \(a_\Lambda\) such that it exists whenever
\[
                              s^2-t^2\ge a_\Lambda(k+2).
\]
The cardinality bound is independent of the locations and mutual distances of the centers. A geometry-sensitive sufficient bound is \(s^2-t^2\ge a'_\Lambda M_A\), where
\[
               M_A=\max_{\nu\in\Lambda^*\setminus\{0\}}
                       \frac{|\{\nu\cdot\theta:\theta\in A\}|+2}{\|\nu\|}.
\]
In particular \(M_A\le\min((k+2)/\lambda,\,\operatorname{diam}(A)+3/\lambda)\) for shortest dual length \(\lambda\). For a fixed rectangular lattice with axis steps \(h_i\), one also has the sufficient bound \(\max_i h_i^2(k_i+2)\), where \(k_i\) counts different supplied coordinate projections on that axis. Even for varying sets, either \(k=o(t^2)\) or \(\operatorname{diam}(A)=o(t^2)\) suffices for a squared-width ratio \(1+o(1)\) in a fixed lattice.

This is a sufficient bound, not a claim of optimal linear growth in \(k\). For two fixed centers on the line there is a much sharper [binary threshold](binary-gaussian-exact-width.md). Conversely, requiring one kernel for every center in the infinite lattice has the different leading ratio \(4/3\). The kernel here may depend on the entire supplied finite set. No claim is made about efficient implementation, inference of a center, or a real scheme.

## 1. The Gaussian columns already have the required integrals

Let \(V\) be the covolume of \(\Lambda\), \(\Gamma=\Lambda^*\) its dual, and \(\Delta=s^2-t^2>0\). Put \(C_s=s^d/(V\sum_{j\in\Lambda}e^{-\pi\|j\|^2/s^2})\). Start with the nonnegative columns
\[
                          K_j^0(x)=V C_s g_{\sqrt\Delta}(j-x).
\]
Gaussian convolution gives exactly the desired output mass after integrating each of these against \(g_t(x-\theta)\), for every lattice center. The defect is only that their sum need not be one. By Poisson summation of the two Gaussians this defect is the absolutely convergent periodic series
\[
  1-\sum_j K^0_j(x)
    =C_s\sum_{\nu\in\Gamma\setminus\{0\}}
          e^{-\pi\Delta\|\nu\|^2}
             \left(e^{-\pi t^2\|\nu\|^2}-e^{2\pi i\nu\cdot x}\right).
                                                        \tag{1}
\]
For each mode define the density-weighted term
\[
            f_\nu(x)=g_t(x)\left(e^{2\pi i\nu\cdot x}
                             -e^{-\pi t^2\|\nu\|^2}\right).
\]
Its exponential moments at all the prescribed lattice translations vanish. We will split \(f_\nu\) into local pieces that preserve each of those exact zero moments. The pieces are supported near the individual output columns, where a small correction cannot destroy positivity.

## 2. Uniform inverses from vertical contours

The needed one-dimensional lemma applies to any \(t>0\), frequency \(\omega\ne0\), and distinct real numbers \(\lambda_i=2\pi h_i/t^2\) with \(\omega h_i\in\mathbb Z\). In this section \(g_t\) denotes the one-dimensional density. Let \(T_\lambda=\partial_x+\lambda\) and, for a Gaussian-bounded function \(f\), its left inverse
\[
            I_\lambda f(x)=e^{-\lambda x}\int_{-\infty}^x
                                            e^{\lambda y}f(y)\,dy.
\]
If the full weighted integral is zero, the same expression is the negative right-tail integral. For such an \(f\) with \(|f|\le M g_t\), comparison with the tilted Gaussian (whose mean is \(\lambda t^2/(2\pi)\)) gives \(|I_\lambda f|\le C t M g_t\): use the left tail below its mean and the right tail above its mean, and the usual Gaussian tail-to-density bound on the decreasing side, whose maximum is at the center. Equivalently that bound follows by writing the appropriate tail-to-density ratio as an integral of \(e^{-\pi(u^2+2|x-h|u)/t^2}\) for \(u\ge0\). If \(f\) also has weighted integral zero at \(\mu\ne\lambda\), so does \(I_\lambda f\), since integration by parts gives
\[
        \int e^{\mu x} f(x)\,dx=(\lambda-\mu)\int e^{\mu x}I_\lambda f(x)\,dx .
\]
Gaussian bounds justify the integration and boundary limits. Hence taking inverses successively at distinct moment arguments is legitimate. The inverses commute on these inputs, either by the left-integral formulas and Fubini or by their half-line convolution kernels. Absolute convergence for each fixed \(x\) follows from the Gaussian tail.

For the particular oscillatory input \(f=g_t(x)(e^{2\pi i\omega x}-e^{-\pi t^2\omega^2})\), there is a stronger estimate, with no factor \(t\):
\[
       \left| I_{\lambda_r}\cdots I_{\lambda_1}f(x)\right|
                       \le \frac{g_t(x)}{(\pi|\omega|)^r}
                     \quad (1\le r\le k).                       \tag{2}
\]
For a vertical displacement \(u\in i\mathbb R\), contour translation gives the identity
\[
 I_\lambda\big(g_t(\cdot+u)-e^{-\lambda u}g_t\big)(x)
                  =\int_0^u e^{\lambda(z-u)}g_t(x+z)\,dz.        \tag{3}
\]
Indeed, shift the path by \(u\) in the first tilted integral; the left vertical edge at \(-R\) vanishes as \(R\to\infty\) by Gaussian decay. The corresponding full tilted integral of \(g_t(\cdot+u)\) is \(e^{-\lambda u}\) times the full integral of \(g_t\). These arguments work for every fixed compact vertical segment.

Completing a square writes \(f=e^{-\pi t^2\omega^2}\big(g_t(\cdot+u_0)-g_t\big)\), where \(u_0=-i\omega t^2\). Because \(e^{-\lambda_i u_0}=1\), this has zero tilted integral at every prescribed moment argument. After the first inverse (3) it is a vertical integral of shifted Gaussians with a unit-modulus phase factor. At each later inverse, the expanded expression still has zero total tilted integral at that next argument by the preceding integration-by-parts identity. Thus in each integrand shift \(u\) one may subtract \(e^{-\lambda u}g_t\): the added baseline terms sum to zero by the full tilted-integral formula. Apply (3) again. Induction yields an \(r\)-fold integral along nested vertical segments from \(0\) to \(u_0\), with product of unit-modulus phase factors. All interchanges are over finite vertical paths and convergent Gaussian integrals.

Let \(M=|\omega|t^2\). For terminal vertical distance \(y\in[0,M]\), the other \(r-1\) integration variables occupy an ordered simplex of volume \((M-y)^{r-1}/(r-1)!\), and \(|g_t(x+iy)|=g_t(x)e^{\pi y^2/t^2}\). The resulting bound is
\[
 \frac{|I_{\lambda_r}\cdots I_{\lambda_1}f(x)|}{g_t(x)}
 \le\int_0^M\frac{(M-y)^{r-1}}{(r-1)!}
              e^{-\pi (M^2-y^2)/t^2}\,dy
 \le\int_0^\infty\frac{z^{r-1}}{(r-1)!}e^{-\pi|\omega|z}\,dz.
\]
This equals the bound in (2). Also \(|f|/g_t\le2\) when no inverse is taken. Both bounds are uniform in the moment arguments, independent of separation between the centers.

## 3. Local pieces with exact zero moments

Choose a basis matrix \(B\) for \(\Lambda\). Let \(b_{k+2}\) be the \((k+2)\)-fold convolution of the uniform density on \([-1/2,1/2]\). It is a cardinal B-spline with support in \([-(k+2)/2,(k+2)/2]\), is \(C^k\), and has
\[
      \sum_{\ell\in\mathbb Z} b_{k+2}(u-\ell)=1,\qquad
                \|b_{k+2}^{(r)}\|_\infty\le2^r\quad(0\le r\le k).
\]
The partition identity follows by periodizing one box and convolving with the other boxes. For the derivative bound, the derivative of each differentiated box is a signed pair of endpoint atoms; after differentiating \(r\) boxes the remaining convolution has supremum at most one. There are at least two remaining boxes, ensuring the asserted derivative continuity. Define a locally finite \(C^k\) partition of unity
\[
               w_j(x)=\prod_{\ell=1}^d
                         b_{k+2}((B^{-1}(x-j))_\ell),\qquad j\in\Lambda .
\]
For some constants \(R=(1/2)\sum_\ell\|B e_\ell\|\) and \(D=\sup_{\|e\|=1}\|B^{-1}e\|_1\), its support obeys \(\|x-j\|\le R(k+2)\), and
\(\|\partial_e^r w_j\|_\infty\le(2D)^r\) for any unit \(e\), by the multinomial derivative rule.

For each \(\nu\ne0\), use the line direction \(e=\nu/\|\nu\|\), write \(x=y+\xi e\) with \(y\perp e\), and set \(\omega=\|\nu\|\). The density \(f_\nu\) factors into the perpendicular Gaussian times the oscillatory function of \(\xi\) from Section 2. Use \(h_i=\theta\cdot e\) for the supplied centers and discard repetitions of those projections. The requirement \(\omega h_i\in\mathbb Z\) holds since \(\nu\in\Gamma\). Section 2 applies along every such line. With \(\mathcal T_\nu=\prod_i(\partial_e+\lambda_i)\), let \(Q_\nu\) be the full composition of the line inverses on \(f_\nu\), so \(\mathcal T_\nu Q_\nu=f_\nu\). Put
\[
                    f_{\nu,j}=\mathcal T_\nu(w_j Q_\nu).
\]
Then \(\sum_j f_{\nu,j}=f_\nu\), since the partition is locally finite and sums to one. Each \(f_{\nu,j}\) is supported within the bounded support of \(w_j\). With its compact support, integration by parts in the line direction proves
\[
                     \int_{\mathbb R^d}
                        e^{2\pi\theta\cdot x/t^2} f_{\nu,j}(x)\,dx=0
                            \quad(\theta\in A).                 \tag{4}
\]
Indeed the product includes exactly the factor \(\partial_e+2\pi\theta\cdot e/t^2\) needed to vanish against the displayed tilted exponential. Repetition among projected centers does not change the corresponding condition.

To bound the correction, expand \(\mathcal T_\nu(w_jQ_\nu)\) by Leibniz, choosing the subset of directional derivatives that hit \(w_j\). The remaining factors on \(Q_\nu\) cancel the corresponding inverses; for a subset of size \(r\) the result on \(Q_\nu\) is the \(r\)-fold inverse on \(f_\nu\), in any order by commutativity. Thus (2) and the partition derivative bounds give, with \(k_\nu\le k\) distinct projection arguments,
\[
 \frac{|f_{\nu,j}(x)|}{g_t(x)}
    \le 2+\sum_{r=1}^{k_\nu}\binom{k_\nu}{r}
                           \left(\frac{2D}{\pi\|\nu\|}\right)^r
    =1+\left(1+\frac{2D}{\pi\|\nu\|}\right)^{k_\nu}.              \tag{5}
\]
The \(2\) here accounts for the undifferentiated oscillatory mode.

## 4. Close the correction and preserve positivity

Define
\[
 K_j(x)=K_j^0(x)-
           C_s\operatorname{Re}\sum_{\nu\in\Gamma\setminus\{0\}}
                  e^{-\pi\Delta\|\nu\|^2}\frac{f_{\nu,j}(x)}{g_t(x)}.
                                                               \tag{6}
\]
The sum is absolutely bounded by (5) times a Gaussian lattice sum. It is permissible to take real parts, since the full defect (1) is real, and all desired weighted moments remain zero. Equations (1) and (4) imply respectively that the columns in (6) sum to one and that their integrals against each source density still have exactly the desired value. Convergence under integration follows from the uniform bound (5) times summable mode weights; at fixed \(x\) only finitely many \(j\) have nonzero corrections. It remains to show positivity.

Let \(\lambda>0\) be the shortest nonzero dual length. For \(\Delta\ge1\), the sum of the nonzero Gaussian dual weights is at most \(M_\Lambda e^{-\pi\Delta\lambda^2}\), by factoring out the shortest length and bounding the remaining convergent sum at \(\Delta=1\). Thus after canceling \(C_s\), the correction in absolute value is at most
\[
        2M_\Lambda e^{-\pi\Delta\lambda^2}
                          \left(1+\frac{2D}{\pi\lambda}\right)^k .
\]
Within a correction support, \(K_j^0(x)/C_s\) is at least
\[
          V\Delta^{-d/2}\exp\!\left(-\frac{\pi R^2(k+2)^2}{\Delta}\right).
\]
Take \(\Delta=a_\Lambda(k+2)\). The ratio of the preceding upper bound to the latter lower bound is at most
\[
 \frac{2M_\Lambda}{V} [a_\Lambda(k+2)]^{d/2}
  \exp\!\left\{-(k+2)(\pi\lambda^2 a_\Lambda-\pi R^2/a_\Lambda)
               +k\log(1+2D/(\pi\lambda))\right\}.
\]
A sufficiently large \(a_\Lambda\) makes this less than one for all \(k\ge1\), by, for example, \(\log(k+2)\le k+2\) and \(\log a_\Lambda=o(a_\Lambda)\). This proves positivity on the support; off it the uncorrected column is nonnegative.

For the explicit line constant, \(R=1/2,D=1,V=1,\lambda=1\). In (5) note the slightly more precise bound \(1+(1+2/(\pi|\nu|))^k\le2(1+2/\pi)^k\). At \(\Delta=k+2\), the nonzero dual sum is at most \(2e^{-\pi\Delta}/(1-e^{-\pi\Delta})\). The ratio between the correction and the base column is therefore at most
\[
       \frac{4}{1-e^{-\pi\Delta}}\sqrt\Delta
                            e^{-3\pi\Delta/4}(1+2/\pi)^k <1 .
\]
For instance, \(4/(1-e^{-\pi\Delta})<5\) for \(\Delta\ge3\), \(\sqrt\Delta\le e^{\Delta/2}\), \((1+2/\pi)^k\le e^k\), and \(3\pi/4>9/4\). These give the strict bound \(5e^{-3\Delta/4}<1\).

A larger target squared-width increment is obtained by first adding independent continuous Gaussian noise so that the remaining increment is exactly the sufficient one. For a rectangular lattice, each coordinate projects the supplied center set onto at most \(k\) allowed values of its own step. Apply the line construction after scaling each step to one and combine independent coordinate kernels; the maximum of the increments \(h_i^2(k_i+2)\) dominates the needed increments in all coordinates.

## 5. Use the number of projections at each dual mode

We can adapt the localization to the mode rather than take the same order for all modes. In Sections 3–4 replace \(w_j\) for a given \(\nu\) by the same tensor spline of order \(k_\nu+2\), where \(k_\nu=|\{\nu\cdot\theta:\theta\in A\}|\). Its derivatives up to the relevant order have the same bounds, while its correction support radius is \(R(k_\nu+2)\). For each \(\nu\) its localized pieces still sum to \(f_\nu\) and satisfy (4). The same convergence proof applies, since \(k_\nu\le k\) uniformly.

Dividing the absolute corrections by the base column at a given \(x\), and counting a \(\nu\)-term only on its support, bounds the total relative correction by
\[
 \frac{2\Delta^{d/2}}V\sum_{\nu\ne0}
 \exp\left(-\pi\Delta\|\nu\|^2
        +\frac{\pi R^2(k_\nu+2)^2}{\Delta}
        +\frac{2Dk_\nu}{\pi\|\nu\|}\right).                     \tag{7}
\]
Here \(\log(1+z)\le z\) was used. If \(\Delta\ge a'_\Lambda M_A\), then
\[
 \frac{(k_\nu+2)^2}{\Delta}\ \le\
           \frac{\Delta\|\nu\|^2}{(a'_\Lambda)^2},
 \qquad
 \frac{k_\nu}{\|\nu\|}\le \frac{\Delta}{a'_\Lambda}.
\]
Choose \(a'_\Lambda\ge2R\) and large enough that \(2D/(\pi a'_\Lambda)\le\pi\lambda^2/4\). The exponent in (7) is at most \(-\pi\Delta\|\nu\|^2/2\) for every nonzero \(\nu\). Also \(M_A\ge3/\lambda\) from a shortest dual mode. Increasing \(a'_\Lambda\) further thus makes (7) less than one throughout the required range, by the same summable Gaussian tail bound as in Section 4. This proves the stated geometry-sensitive condition. The maximum in \(M_A\) exists because the numerators are bounded for a fixed \(A\), and nonzero dual lengths tend to infinity outside a finite set. Since \(\nu\cdot A\) consists of integers in an interval of length at most \(\|\nu\|\operatorname{diam}(A)\), the number of these projections is at most \(1+\|\nu\|\operatorname{diam}(A)\). This yields the diameter estimate.

## Prior tools and exact scope

The [cardinal B-spline identities](https://pages.cs.wisc.edu/~deboor/toast/pages005.html) and Poisson summation are standard. The new ingredient here is the oscillatory inverse bound (2), using nested imaginary paths and exact cancellation of all prescribed exponential moments when localizing. The distinct randomized rounding results of [Peikert](https://web.eecs.umich.edu/~cpeikert/pubs/pargauss.pdf) and the [LPR toolkit](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) address statistical approximation instead. The [binary threshold](binary-gaussian-exact-width.md) concerns the optimum for two fixed one-dimensional centers; the [infinite lattice lower bound](exact-gaussian-four-thirds-obstruction.md) concerns one transform satisfying countably many constraints, and cannot be inferred from the finite-support construction.

The verifier addresses bounded spline and contour identities and conservative positivity constants. It does not implement a real system or a way to infer the index of a source distribution.
