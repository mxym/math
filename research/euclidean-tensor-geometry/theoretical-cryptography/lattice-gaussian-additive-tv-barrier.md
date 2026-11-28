# Additive correction of a lattice Gaussian: a sharp exponential barrier

We compare one-dimensional, fully specified unwrapped discrete Gaussian noise laws. The correcting variable can have **any** integer-valued distribution, so a lower bound for using a Gaussian correction alone is not sufficient. A pole of the Fourier quotient gives a negative coefficient that any probability correction must avoid. This yields a sharp scale at every even variance parameter ratio, contrasting with the exact corrections that exist at odd ratios.

## 1. Statement

For \(T>0\), write \(D_{T,c}\) for the law on \(\mathbb Z\) proportional to
\(e^{-\pi(j-c)^2/T}\), and \(D_T=D_{T,0}\). Thus \(T\) is the squared width parameter, not the exact discrete variance. Fix \(r>1\) and set
\[
 \delta_r(T)=\inf_{H\ {\rm probability\ on}\ \mathbb Z}
                  d_{\rm TV}(D_T*H,D_{rT}) .
\]
There is no restriction on support, moments, or symmetry of \(H\), other than its independence in the convolution. For a fixed \(r\) that is not an odd integer, define
\[
 a(r)=\left|\operatorname{Re}\operatorname{sech}
              \!\left(\frac{\pi(r-1)}2-\frac{\pi ir}2\right)\right|>0 .
\]
Then
\[
        \liminf_{T\to\infty} e^{\pi rT/4}\delta_r(T)\ge a(r).             \tag{1}
\]
On the other hand, for every positive integer \(m<r\),
\[
        \delta_r(T)=O_r(e^{-\pi T m(r-m)/r}).                             \tag{2}
\]
The constant may be chosen over the finitely many such integers. For a fixed even integer \(r\), take \(m=r/2\); thus \(\delta_r(T)=\Theta_r(e^{-\pi rT/4})\), with normalized limsup at most 1. For a fixed odd integer \(r>1\), \(\delta_r(T)=0\) at every \(T>0\). For nonintegral \(r\), (1)–(2) in general leave an exponent gap. For \(r=2\), for example, the normalized liminf lies between \(\operatorname{sech}(\pi/2)\) and 1; no optimal leading constant in this example is claimed.

This is a forward distribution comparison with a prescribed source and prescribed target, not a general Markov conversion, approximation on a finite quotient, or a statement about a cryptographic scheme.

## 2. Fourier quotient and its negative coefficients

Set \(S=rT\), \(\Delta=S-T\), and use the periodic entire function
\[
 A_U(z)=\sum_{k\in\mathbb Z}e^{-\pi U(z+k)^2}.
\]
Poisson summation gives the characteristic function \(\phi_U(z)=A_U(z)/A_U(0)\) of \(D_U\), in the convention \(e^{2\pi ijz}\); its values on the real line are strictly positive. Consider the real-line Fourier quotient \(B(z)=\phi_S(z)/\phi_T(z)\), and its coefficients
\[
 b_j=\int_0^1 B(x)e^{2\pi i jx}\,dx.
\]
The plus sign gives the coefficient at \(-j\) in the characteristic-function convention, which equals the coefficient at \(j\) because \(B\) is even. We show that for every fixed \(K>(r-1)/2\) and any integers \(j=j(T)>0\) with \(j/T\to K\),
\[
 (-1)^j T e^{\pi\Delta/4} b_j
        \ \longrightarrow\
            \operatorname{Re}\operatorname{sech}(\pi K-i\pi r/2).        \tag{3}
\]

From the Jacobi triple product for
\(A_T(z)=T^{-1/2}\sum_j e^{-\pi j^2/T}e^{2\pi ijz}\), the upper-half-strip zeros of \(A_T\) modulo real-translation by 1 are simple, at
\[
 z_l=\tfrac12+i y_l,\qquad y_l=(l+\tfrac12)/T,\quad l=0,1,\ldots .
\]
The estimates at these zeros can also be seen directly from the original Gaussian series. Pair terms with indices \(k,-k-1\), \(k\ge0\), on the line \(z=\frac12+iy\). At each \(y_l\) the denominator terms cancel in pairs. On differentiating, the pair \(k=0,-1\) yields the leading term and the others have relative size \(O(e^{-2\pi T})\), uniformly in \(l\):
\[
 \begin{split}
   A_T'(z_l)
      &=2\pi i T(-1)^l e^{-\pi T/4+\pi T y_l^2}
                                    (1+O(e^{-2\pi T})),\\
   A_S(z_l)
      &=2e^{-\pi S/4+\pi S y_l^2}
                            \big(\cos(\pi S y_l)+O(e^{-2\pi S})\big).
 \end{split}                                                          \tag{4}
\]
For the derivative, the common differentiation term proportional to \(iy_l\) vanishes at the root. The phase for the \(k\)-th nonnegative index in a pair is \(-i(-1)^{k+l}\), and the nonzero real part \(k+\frac12\) of \(z_l+k\) gives the extra derivative factor \(2k+1\) relative to the first pair. For the numerator the two first terms have phases \(e^{\mp \pi i S y_l}\). Also \(A_T(0)/A_S(0)=1+O_r(e^{-\pi T})\). Equations (4) therefore give
\[
 2\pi i\,\operatorname{Res}_{z=z_l}
                      [B(z)e^{2\pi ijz}]
    =(-1)^{j+l}\frac2T e^{-\pi\Delta/4}
            e^{-2\pi j y_l+\pi\Delta y_l^2}
       \big(\cos(\pi r(l+\tfrac12))+O_r(e^{-\pi T})\big).               \tag{5}
\]
For a removable singularity its residue is zero; the same estimate remains valid.

Shift the integration over \(0\le x\le1\) to height \(Y=\lfloor T/2\rfloor/T\). No pole lies on the new horizontal segment. The two vertical sides cancel because the integrand is periodic, and the bottom integral equals the new integral plus the \(2\pi i\) residues with \(y_l<Y\). To bound the new integral, \(TY\) is integer, so the Gaussian series gives the exact relation
\(\lvert A_T(x+iY)\rvert=e^{\pi T Y^2}A_T(x)\), as the factors \(e^{-2\pi iTY k}\) are all one. The corresponding numerator bound is \(\lvert A_S(x+iY)\rvert\le e^{\pi S Y^2}A_S(x)\). For real \(x\), \(A_S(x)/A_T(x)\le1\) term by term because \(S>T\). The new integral is consequently \(O_r(e^{\pi\Delta Y^2-2\pi jY})=o(T^{-1}e^{-\pi\Delta/4})\). The last assertion follows from \(Y\to1/2\) and \(K>(r-1)/2\).

In (5), for all \(l\) with \(y_l<Y\) the factor \(e^{-2\pi j y_l+\pi\Delta y_l^2}\) is bounded by \(e^{-\kappa(l+1/2)}\) for a fixed \(\kappa>0\), since it equals \(\exp[-\pi(2j/T-(r-1)y_l)(l+1/2)]\). For each fixed \(l\) it tends to \(e^{-2\pi K(l+1/2)}\). Dominated convergence turns the normalized residue sum into
\[
 2\sum_{l\ge0}(-1)^l e^{-2\pi K(l+1/2)}
          \cos(\pi r(l+\tfrac12))
      =\operatorname{Re}\operatorname{sech}(\pi K-i\pi r/2)
\]
by the geometric series. This proves (3). The real part is nonzero for every such \(K\) when \(r\) is not odd integral: \(\operatorname{Re}\cosh(x-iy)=\cosh(x)\cos(y)\). Choose the parity of \(j(T)\) so that the right side multiplied by \((-1)^j\) is negative. Then \(b_j<0\) eventually.

## 3. The lower bound holds for arbitrary probability corrections

If \(H\) is any probability law on \(\mathbb Z\), compare its characteristic function \(\psi\) to \(B\). The Fourier coefficient of \(\psi\) at either sign of \(j\) is nonnegative. From \(|\phi_T\psi-\phi_S|\le 2d_{\rm TV}(D_T*H,D_S)\) pointwise, at the index chosen above,
\[
 -b_j\le \int_0^1|\psi(x)-B(x)|\,dx
       \le 2d_{\rm TV}(D_T*H,D_S)\int_0^1\frac{dx}{\phi_T(x)} .          \tag{6}
\]
No off-real-axis extension of \(\psi\) is used. The integral has the exact boundary-layer asymptotic
\[
                \int_0^1\phi_T(x)^{-1}\,dx
                    \sim \frac{1}{2T}e^{\pi T/4}.                    \tag{7}
\]
Indeed set \(x=1/2+u/T\). For fixed \(u\) the first two aliases give
\(e^{\pi T/4}\phi_T(x)\to 2\cosh(\pi u)\). Uniformly for \(|u|\le T/2\), the two nearest positive terms also give
\(e^{-\pi T/4}\phi_T(x)^{-1}\le C e^{-\pi |u|+\pi u^2/T}\le C e^{-\pi |u|/2}\).
Now apply dominated convergence and \(\int_{\mathbb R}\operatorname{sech}(\pi u)\,du=1\). Combining (3), (6) and (7), uniformly in \(H\), proves
\[
 \liminf_{T\to\infty} e^{\pi S/4}\delta_r(T)
       \ge\big|\operatorname{Re}\operatorname{sech}(\pi K-i\pi r/2)\big|
                 \qquad(K>(r-1)/2).
\]
Taking \(K\downarrow(r-1)/2\) gives (1).

## 4. Exact centered/half-centered lifts and the upper bound

For any positive integer \(m\), put \(c_m=0\) if \(m\) is odd, and \(c_m=1/2\) otherwise. The law \(D_{mT,c_m}\) is exactly \(D_T*J_m\) for some probability law \(J_m\). This follows from the same Jacobi product that classifies [exact additive factors](https://github.com/mxym/math/blob/a9c89476ebb8f52f6bca17a10f6165f9c49925db/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-additive-factorization.md). Explicitly, the probability-generating product of \(D_{U,c}\) has signed Bernoulli factors with odds parameters \(e^{-\pi(2l-1-2c)/U}\) in the positive direction and \(e^{-\pi(2l-1+2c)/U}\) in the negative direction, for \(l\ge1\). The factor for a positive direction is \((1+pw)/(1+p)\), and for the negative direction is \((1+pw^{-1})/(1+p)\). For \(U=mT,c=c_m\), each nonzero odd denominator exponent \(2l-1\) at scale \(T\) appears in both corresponding lists at scale \(mT\): \(m(2l-1)\) is odd if \(m\) is odd and positive even otherwise. The target's even positive-direction list includes zero as well, which is harmless. Delete the factors of \(D_T\), leaving a convergent product of Bernoulli probability factors because their nonzero probabilities are summable. This proves the exact factor assertion and the odd \(r\) zero-error case.

Convolve \(D_{mT,c_m}\) with \(D_{(r-m)T,-c_m}\). Completing the square makes its density relative to \(D_{rT}\) a normalized positive periodic factor:
\[
   j\longmapsto
     \frac{\Theta_L(c_m+(m/r)j)}
          {\mathbb E_{J\sim D_{rT}}\Theta_L(c_m+(m/r)J)},\qquad
    \Theta_L(x)=\sum_{z\in\mathbb Z}e^{-\pi(z-x)^2/L},\quad
    L=T\,m(r-m)/r .
\]
By Poisson summation, \(\Theta_L(x)/\sqrt L=1+O(e^{-\pi L})\) uniformly in \(x\), proving (2). For \(r=2m\) the first nonconstant term is \(2(-1)^{j+2c_m}e^{-\pi L}\) and the sum of the higher terms is \(O(e^{-4\pi L})\). Its average under \(D_{rT}\) is \(O(e^{-2\pi L})\) because the parity bias under \(D_{rT}\) is \(O(e^{-\pi rT/4})=O(e^{-\pi L})\). Thus this particular upper construction has TV \((1+o(1))e^{-\pi L}\), as claimed. Optimizing over integers \(m\) in (2) leaves an exponent gap from \(r/4\) of at most \(1/(4r)\), by taking a nearest integer to \(r/2\).

## 5. Scope and precedents

The forward Gaussian convolution upper calculation is the elementary one-dimensional instance of the smoothing methods in [Genise–Micciancio–Peikert–Walter](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) and [Peikert](https://web.eecs.umich.edu/~cpeikert/pubs/pargauss.pdf). Their positive statements with Gaussian inputs do not imply a lower bound over unrestricted probability corrections. The [exact factor classification](https://github.com/mxym/math/blob/a9c89476ebb8f52f6bca17a10f6165f9c49925db/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-additive-factorization.md) yields the centered/half-centered integer lifts; it does not quantify positive error away from them. The distinctive step in (1) is extracting a negative coefficient of the quotient while keeping the exact exponential cost of its bounded real-line dual test. The checker certifies finite algebra for the lift indices, contour exponent margins and residue series; it does not stand in for the estimates above.
