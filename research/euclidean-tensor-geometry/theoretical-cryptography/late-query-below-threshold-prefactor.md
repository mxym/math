# Sharp below-threshold asymptotics for late random table requests

The [exact late-request theorem](https://github.com/mxym/math/blob/0c4ac3ad613f7d41b8d81f4769044c6a764f57e6/research/euclidean-tensor-geometry/theoretical-cryptography/late-quotient-quantum-query.md) and its [critical profile](https://github.com/mxym/math/blob/b83158e873e59ec61a10e8511d0f118317ddd961/research/euclidean-tensor-geometry/theoretical-cryptography/late-query-critical-profiles.md) determine the exponential rate and the central transition for late coordinate requests from a uniformly random symbol table. Here we determine the full prefactor below that transition, including moderate deviations. The mechanism is that the normalized optimal-success matrix becomes rank one in a boundary layer next to the query cutoff.

This is a fully specified abstract oracle model. It does not include a concrete primitive, real service, or request that depends on the table itself.

## 1. Exact equivalent

Use the notation \(P_{N,K}(q,s)\) for \(q\) prior quantum queries and a subsequently revealed uniform \(s\)-subset of coordinates, all of which must be answered correctly. Fix \(K\ge2\), put \(p=(K-1)/K\), \(v=p(1-p)\), and in the formulas below use the exact values
\[
                    x=q/N,\qquad \sigma=s/N,\qquad \rho=1-\sigma.
\]
Suppose \(x\ge a>0,\ \sigma\ge \sigma_0>0,\ x<p\), and \(\sqrt N(p-x)\to\infty\). In particular \(x\) can be at a fixed density below \(p\), or it can approach \(p\) beyond the central window. Let
\[
 g(u)=\frac{pu}{1-p+pu},\qquad  z=\frac{x(1-p)}{p(1-x)},
\]
and let \(u\in(0,1)\) be the unique solution to
\[
                    \rho\,g(u^2)+\sigma\,g(u)=x .
\tag{1}
\]
Define
\[
\begin{split}
 I_1(x)&=x\log z-\log(1-p+pz),\\
 I_2(x,\sigma)&=2x\log u-\rho\log(1-p+pu^2)-2\sigma\log(1-p+pu),\\
 \Delta(x,\sigma)&=I_2-I_1 ,\qquad
 \tau(x,\sigma)=-\log(u^2/z),\\
 v_c&=g(u^2)(1-g(u^2)),\qquad v_a=g(u)(1-g(u)),\\
 \Sigma&=\begin{pmatrix}
             \rho v_c+\sigma v_a&\rho v_c\\
             \rho v_c&\rho v_c+\sigma v_a
          \end{pmatrix}.
\end{split}
\tag{2}
\]
Then
\[
  P_{N,K}(q,s)\ \sim\
 \frac{\sqrt{x(1-x)}}{\sqrt{2\pi N}\,\sqrt{\det\Sigma}\,
                              (1-e^{-\tau(x,\sigma)})}
                      \exp[-N\Delta(x,\sigma)] .
\tag{3}
\]
The rate uses the finite-\(N\) fractions \(q/N,s/N\), not merely their limits. The slope \(\tau>0\) and its factor \(1/(1-e^{-\tau})\) account for using all the weight levels at the allowed boundary rather than only one. In the full request case \(s=N\) this reduces to the usual binomial lower-tail equivalent.

The exact equivalent is for a proportional number of requests with the query density bounded away from zero. It is not a claim for the fixed-\(q\) edge or all possible simultaneous scalings of \(K,N,s\).

## 2. Reversible representation and exponential tilting

In frequency weight the exact success matrix is the positive symmetric form of the binomial heat-bath matrix cut to \(0\le k,\ell\le q\). Denote the mass of the stationary binomial \(\operatorname{Bin}(N,p)\) by \(\pi(k)\). A stationary pair of consecutive weights is
\[
                 (X,Y)=(C+A,C+B),
\]
where \(C,A,B\) are independent binomials with the same success parameter \(p\) and respective numbers of trials \(N-s,s,s\). Indeed there are \(N-s\) coordinates not resampled, and the two independent versions of the \(s\) resampled coordinates. Therefore, if \(J(k,\ell)=\Pr(X=k,Y=\ell)\), then the symmetric matrix on the allowed weight levels is
\[
                        R_{k\ell}=\frac{J(k,\ell)}
                                             {\sqrt{\pi(k)\pi(\ell)}}.
\tag{4}
\]
It is positive semidefinite, with norm \(P_{N,K}(q,s)\), by the exact query theorem. Write \(D_k=R_{kk}\).

Tilt \(J\) by \(u^{k+\ell}\). The shared binomial \(C\) then has parameter \(g(u^2)\), and the two replacements have parameter \(g(u)\). Its normalizer is
\[
        \exp[N\Lambda_2]
            =(1-p+pu^2)^{N-s}(1-p+pu)^{2s}.
\]
The tilted vector has mean \((q,q)\) by (1) and covariance \(N\Sigma\). It remains nondegenerate uniformly over the stated range: both new replacement binomials have \(\sigma N\) trials with parameters in a fixed compact subinterval of \((0,1)\). To see the compact parameter bound, \(x>0\) implies \(g(u)\ge x\ge a\), hence \(u\) stays bounded below, and \(u\le1\).

The tilted mass at \((q,q)\) is asymptotic to \(1/(2\pi N\sqrt{\det\Sigma})\), uniformly, and the same equivalent holds when each coordinate is shifted by \(o(\sqrt N)\). For a proof, Fourier inversion on \([-\pi,\pi]^2\) includes the two independent replacement factors whose characteristic moduli are bounded by \(\exp[-cN(t_1^2+t_2^2)]\) there, because \(\sigma\ge\sigma_0\) and the success parameters are bounded away from zero and one. At \(t_i=y_i/\sqrt N\), the centered logarithm is \(-y^{\mathsf T}\Sigma y/2+O(|y|^3/\sqrt N)\) uniformly on compact sets. An offset \(o(\sqrt N)\) has Fourier phase tending to one uniformly on compact sets. Gaussian domination and inversion give the claimed formula, with parameters allowed to vary on their compact ranges. The same one-dimensional calculation, or Stirling's estimate, gives \(\pi(q)\sim e^{-NI_1}/\sqrt{2\pi N x(1-x)}\) after tilting by \(z^k\). Thus
\[
                D_q\sim
                 \frac{\sqrt{x(1-x)}}{\sqrt{2\pi N}\sqrt{\det\Sigma}}\,
                            e^{-N\Delta(x,\sigma)}.
\tag{5}
\]
These equivalents are uniform for \(x\) in any closed interval of positive densities up to \(p\), and \(\sigma\in[\sigma_0,1]\).

## 3. The boundary matrix is rank one after normalization

For \(0<x<p\), \(0<u<1\) and \(g(u^2)<x\le g(u)\), with strict first inequality because \(\sigma>0\). Because \(g(z)=x\), we have \(u^2<z\le u\) and \(\tau=-\log(u^2/z)>0\). Differentiating the two Legendre expressions in (2) at fixed \(\sigma\) gives
\[
                       \partial_x\Delta(x,\sigma)
                           =2\log u-\log z=-\tau(x,\sigma).
\tag{6}
\]
For the first derivative in \(I_2\), terms differentiating \(u\) cancel by (1), and the derivative of \(I_1\) is \(\log z\) by \(g(z)=x\).

On any range \(x\in[b,p)\) with \(b>0\), \(\sigma\ge\sigma_0>0\), one has \(\tau\asymp p-x\) with uniform constants. Away from \(p\) this is compactness and strict positivity. At \(p\), writing \(\delta=p-x\) and expanding \(g(e^t)=p+vt+O(t^2)\) gives
\[
   \log u=-\frac{\delta}{v(1+\rho)}+O(\delta^2),
   \qquad \log z=-\frac{\delta}{v}+O(\delta^2),
   \qquad
   \tau=\frac{(1-\rho)\delta}{v(1+\rho)}+O(\delta^2).
\tag{7}
\]
In particular \(\tau\sqrt N\to\infty\) under the assumptions.

Let indices \(i,j\) count distance below \(q\). At \(0\le i,j\le L/\tau\) for fixed \(L\), both are \(o(\sqrt N)\). By the bivariate tilted local limit above,
\[
          \frac{J(q-i,q-j)}{J(q,q)}
                    =u^{i+j}(1+o(1))
\]
uniformly in this range: the tilt has the same central density on shifts \(o(\sqrt N)\). The exact binomial adjacent-mass ratios give
\[
                    \frac{\pi(q-i)}{\pi(q)}
                              = z^i \exp(O((i+i^2)/N)).
\]
Indeed at step \(q-h\) the ratio to its predecessor is obtained from \((q-h)/(N-q+h+1)\cdot(1-p)/p\); each step differs in log from \(\log z\) by \(O((h+1)/N)\) in this range. Substituting in (4) yields
\[
   \frac{R_{q-i,q-j}}{D_q}=
            e^{-\tau(i+j)/2}\,(1+o(1))\qquad (i,j\le L/\tau).
\tag{8}
\]

We justify passing from this local kernel to the full norm. For \(k/N\) in any fixed \([b,p]\), the uniform diagonal equivalent (5) applied at \(k/N\) gives
\[
 \frac{D_k}{D_q}\le C
           \exp[-N(\Delta(k/N,\sigma)-\Delta(x,\sigma))]
       \le C e^{-c(p-x)(q-k)},\qquad k\le q .
\tag{9}
\]
The second inequality integrates (6) and uses the uniform lower bound on \(\tau(y,\sigma)/(p-y)\) for \(y\in[b,p]\). For \(k/N<b\) we can take \(b\) sufficiently small that these diagonals are exponentially smaller than \(D_q\), uniformly. To see this without estimating their local masses, use \(D_k\le P_{N,K}(k,s)\le b_p(k/N)^s\) from the finite exponential bound in the [critical profile note](https://github.com/mxym/math/blob/b83158e873e59ec61a10e8511d0f118317ddd961/research/euclidean-tensor-geometry/theoretical-cryptography/late-query-critical-profiles.md), where \(b_p(y)=(\sqrt{py}+\sqrt{(1-p)(1-y)})^2\). This bound tends in rate to \(-\sigma\log K\) as \(b\downarrow0\). On the other hand \(\Delta(0,\sigma)=\sigma\log K\) by the formulas, because \(u,z\) are comparable to \(x\) near zero when \(\sigma\ge\sigma_0\), and the log terms multiplied by \(x\) vanish. By (6), \(\Delta(a,\sigma)<\Delta(0,\sigma)\) with a uniform strictly positive gap by continuity and compactness in \(\sigma\). Also \(\Delta(x,\sigma)\le\Delta(a,\sigma)\). Thus one can take \(b<a\) uniformly small, with \(D_k/D_q\le C\sqrt N e^{-cN}\) for all \(k/N<b\).

Put \(S_\tau=(1-e^{-\tau})^{-1}\), which is comparable to \((p-x)^{-1}\) throughout the range. Equation (9) and the exponentially small region show the total trace of \(R/D_q\) is \(O(S_\tau)\), and the trace on levels \(i>L/\tau\) is
\[
                      O(S_\tau e^{-c'L})+o(1).
\tag{10}
\]
Since \(R\) is positive semidefinite, \(|R_{k\ell}|^2\le D_kD_\ell\); hence deleting all rows and columns in that tail changes the matrix norm by at most the Hilbert–Schmidt bound given by the square root of twice the product of the total trace and the deleted trace (with \(D_q\) divided out).

The rank-one comparator in (8) has full norm \(\sum_{i=0}^q e^{-\tau i}\sim S_\tau\), since \(q\tau\to\infty\). Its discarded trace has the same negligible bound in \(L\). On \(i,j\le L/\tau\), the uniform relative error in (8) changes the norm by \(o(S_\tau)\): bound its Hilbert–Schmidt norm using the rank-one entry pattern. Taking \(N\to\infty\) with fixed \(L\), then \(L\to\infty\), proves \(P_{N,K}(q,s)\sim D_q S_\tau\). Equation (5) gives (3).

## 4. Matching the Gaussian tail and prior ingredients

The same expansion as (7) gives
\[
                   \Delta(x,\sigma)=
             \frac{1-\rho}{2v(1+\rho)}(p-x)^2+O((p-x)^3)
\]
since \(\Delta(p,\sigma)=0\) and its slope is \(-\tau\). At \(x\uparrow p\), \(\det\Sigma\to v^2(1-\rho^2)\) with uniform additive error \(O(p-x)\). Accordingly, in the overlap regime \(\sqrt N(p-x)\to\infty,\ N(p-x)^3\to0\), Eq. (3) gives exactly the far-left Gaussian profile equivalent from the [critical window calculation](https://github.com/mxym/math/blob/b83158e873e59ec61a10e8511d0f118317ddd961/research/euclidean-tensor-geometry/theoretical-cryptography/late-query-critical-profiles.md), with the current \(\rho=1-s/N\) and normalized deficit \((p-x)\sqrt{N/v}\). In particular the factor due to optimized mass across neighboring weight levels is necessary to recover the Gaussian constant.

The uncompressed binomial chain itself is the classical one in [Diaconis–Khare–Saloff-Coste, §5.1](https://arxiv.org/abs/0808.3852). The tilt, binomial local limits, and the scalar full-table endpoint are standard ingredients. The additional calculation here is the norm asymptotic for the **cut** optimal-success matrix, including its boundary-layer factor and the overlap of moderate and central asymptotics. All assertions are about the specified late independent request model.

The supplementary checker tests the stationary joint/tilt identities and the exact heat-bath diagonals on synthetic parameters. It includes a finite numerical convergence illustration separate from the proof.
