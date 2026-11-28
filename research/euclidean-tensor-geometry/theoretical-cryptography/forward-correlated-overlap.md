# Sharp overlap for correlated inputs to a fixed forward channel

A forward memoryless channel may be fed correlated inputs, so its possible output laws are mixtures of non-identical product laws. How close can they get to a specified product target whose one-coordinate law is outside the convex hull of the channel rows? The Chernoff exponent is known. We determine the full leading multiplier, including periodic effects for arithmetic scores, and characterize exactly when correlation improves it in the nonarithmetic case. The multiplier reduces to a finite Gaussian covariance optimization on a simple active face.

The model uses completely specified forward tables only. For example, \(W_a(y)=\mu(y-a)\) compares a prescribed finite-group noise law with a prescribed target under independent additive padding, permitting arbitrary dependence within the padding. There is no hidden signal or key, and no claims for a deployed scheme or for feedback strategies.

## 1. Setup and exact result

Let \(W_a(y)>0\) be a finite collection of probability rows on a finite alphabet \(Y\) of size \(d+1\). Let \(\nu>0\) be a probability law outside \(K=\operatorname{conv}\{W_a\}\). The best size-\(n\) overlap is
\[
 A_n=\max_{P\in\operatorname{conv}\{\bigotimes_{i=1}^nW_{a_i}\}}
                      \sum_{y^n}\min\{\nu^{\otimes n}(y^n),P(y^n)\}.
\]
This is one minus the best total variation distance. The input (mixing) sequence is generated independently of the channel's per-coordinate randomness.

Define \(H_s(m)=\sum_y\nu(y)^s m(y)^{1-s}\). Minimize \(\max_{m\in K}H_s(m)\) over \(0\le s\le1\), let \(s\) be that minimizer, and let \(m\) attain the inner maximum there. Then \(0<s<1\), \(m\) is unique, and with
\[
 \begin{gathered}
        c=H_s(m)<1,\qquad r(y)=\log(\nu(y)/m(y)),\qquad
        q(y)=m(y)e^{sr(y)}/c,\\
        c_a=\sum_y W_a(y)e^{sr(y)},\qquad Q_a(y)=W_a(y)e^{sr(y)}/c_a,
 \end{gathered}                                                       \tag{1}
\]
one has \(c_a\le c\), and \(q\cdot r=0\). The **active** rows are those with \(c_a=c\). Indeed \(H_s\) is strictly concave in \(m\) for interior \(s\); its supports give \(c_a\le c\). The value function is strictly convex in \(s\): the second derivative of each \(H_s(m)\) is uniformly positive on the compact set, since \(m\ne\nu\). It equals 1 at the endpoints and is \(<1\) inside by strict Hölder. Differentiability at the minimum follows by squeezing difference quotients using the unique maximum and compactness, hence \(q\cdot r=0\). Since \(\sum_a t_a c_a=c\) for any representation of \(m\), only active rows participate; in particular \(q\) is a convex mixture of their tilts \(Q_a\).

Use a prime to denote the first \(d\) coordinates of a vector indexed by \(Y\), dropping one fixed last symbol. Let \(b=(r(y)-r(\mathrm{last}))_{y\ne\mathrm{last}}\ne0\), \(H=b^\perp\subset\mathbb R^d\), and \(\Sigma_0=\operatorname{diag}(q')-q'(q')^\mathsf T\). Define
\[
 \begin{split}
 \mathcal T&=\bigl\{t:\ t\text{ is a probability vector on active rows},
                                  \ \sum t_a Q_a=q\bigr\},\\
 \mathcal V&=\operatorname{cone}\{Q_a'-q':a\text{ active}\},\\
 \Sigma_t&=\sum_a t_a\{\operatorname{diag}(Q_a')-Q_a'(Q_a')^\mathsf T\}.
 \end{split}
\]
All these covariance matrices are positive definite, including at boundary weights. On \(H\) write \(g_0(x)=\phi_{\Sigma_0}(x)\), the restriction of the \(d\)-dimensional Gaussian density. For a probability \(\pi\) on \(\mathcal T\times\mathcal V\) put
\[
                     g_\pi(x)=\int \phi_{\Sigma_t}(x-v)\,d\pi(t,v).
\]
Their integrals on \(H\) need not equal 1.

**Nonarithmetic case.** If \(b\) is not proportional to a nonzero integer vector, then
\[
 \lim_{n\to\infty}\sqrt n\,c^{-n}A_n
      =\frac{s^{-1}+(1-s)^{-1}}{\|b\|}
                     \max_\pi\int_H g_0(x)^s g_\pi(x)^{1-s}\,dx.      \tag{2}
\]
The iid saddle output \(m^{\otimes n}\) attains its version of (2) with \(g_\pi=g_0\). The right side is **strictly larger** than that version if and only if
\[
                 b^\mathsf T\Sigma_t b < b^\mathsf T\Sigma_0 b
                       \quad\text{for some }t\in\mathcal T .          \tag{3}
\]
Even allowing each coordinate a different marginal in \(K\), with all inputs independent, cannot improve asymptotically on the iid saddle multiplier.

**Arithmetic case.** If \(b=hB\), with \(h>0\) and \(B\in\mathbb Z^d\) primitive, put \(\delta_n=\{nB^\mathsf Tq'\}\). Then
\[
 \sqrt n\,c^{-n}A_n
   =\frac1{\|B\|}\max_\pi\int_H
       \sum_{j\in\mathbb Z}
       \min\{e^{(1-s)h(j-\delta_n)}g_0(x),
                         e^{-s h(j-\delta_n)}g_\pi(x)\}\,dx+o(1).     \tag{4}
\]
The multiplier is continuous as a periodic function of \(\delta_n\), and best independent inputs again have the iid saddle's multiplier, obtained by replacing \(g_\pi\) by \(g_0\). We give no arithmetic analogue of the strictness criterion (3).

In either formula the maximum is attained. In the nonarithmetic case, if \(q\) lies in the relative interior of the active tilted row hull and \(\Sigma_t\) is constant over its representations \(\mathcal T\), \(\mathcal V\) is a linear space and a centered Gaussian on it attains (2). Thus only a positive semidefinite covariance must be optimized, and one may use the Gaussian integral formula in Section 5. In particular this covers an active simplex with the saddle in its relative interior. Fixed alphabets and strictly positive tables are essential hypotheses of the proof.

## 2. Tilted count distributions and the score slab

By symmetrizing the input law over all coordinate permutations, overlap can only increase: the target is invariant and the objective is concave in \(P\). For exchangeable laws, comparing outputs reduces exactly to comparing output type probabilities, since every sequence of a given type has the same mass.

Let \(z\in\mathbb Z^d\) be the counts of the first \(d\) symbols and put
\[
           X_n=(z-nq')/\sqrt n,\qquad L_n=b^\mathsf T(z-nq').
\]
Because \(q\cdot r=0\), \(L_n\) is precisely the sum of the original scores \(r(y)\). Given a deterministic input sequence of type \(t\), let \(M_{n,t}(z)\) be the count distribution from independent tilted rows \(Q_a\); the order in the sequence does not matter. The original count law equals
\[
      c^n e^{-sL_n}\,a_{n,t}M_{n,t}(z),\qquad
      a_{n,t}=\prod_a(c_a/c)^{nt_a}.
\]
The target count probability is \(c^ne^{(1-s)L_n}M_{n,0}(z)\) where \(M_{n,0}\) is iid \(q\). Thus the maximum in \(A_n\) ranges over arbitrary type weights \(\omega_t\), and the tilted mixture \(\sum_t\omega_t a_{n,t}M_{n,t}\) has total mass at most 1. The multinomial multiplicities cancel in these count identities; no probability under a conditioned input type is replaced by an iid input law.

Here are the uniform estimates underlying the limit. For independent categorical variables drawn from any fixed compact set of strictly positive laws, let \(q_t'\) be their average mean and \(\Sigma_t\) their average covariance (not the covariance of their averaged law). Uniformly over arrays and over counts,
\[
 \begin{split}
 n^{d/2} M_{n,t}(z)
      &=\phi_{\Sigma_t}\big((z-nq_t')/\sqrt n\big)+o(1),\\
 n^{d/2} M_{n,t}(z)
      &\le C_1 e^{-c_1\|z-nq_t'\|^2/n}.                              \tag{5}
 \end{split}
\]
For the first claim, in torus Fourier inversion each categorical characteristic function has modulus at most \(e^{-c_2\|\theta\|^2}\) on \([-\pi,\pi]^d\). For example the pairs involving the last symbol give \(\sum_j p_jp_{\mathrm{last}}(1-\cos\theta_j)\) in the modulus-square deficit, uniformly positive in each direction. At \(\theta=u/\sqrt n\) the centered product tends to \(e^{-u^\mathsf T\Sigma_tu/2}\) with uniform vanishing error on bounded balls by the cubic Taylor remainder. Uniform Gaussian domination on the rest of the inversion cube and the uniform positive covariance lower bound give the local formula in \(L^1\) of the Fourier integrand, hence uniform in \(z\). For the second bound, split into two halves. If the total count deviation is \(D\), one half deviates by at least \(D/2\). Use coordinatewise Hoeffding for that half and the uniform maximal point-mass bound from Fourier inversion on the other half. Summing the two alternatives yields (5).

For fixed \(T\), the overlap from \(|L_n|>T\), multiplied by \(\sqrt n\,c^{-n}\), goes to zero uniformly in all mixtures as \(T\to\infty\). The score has a fixed bounded range and uniformly positive variance under all tilted rows, including \(q\). The independent-variable Berry–Esseen inequality bounds the probability of any score-sum interval of length one by \(C_2/\sqrt n\), even when the mean is not zero. On the positive tail bound the minimum by the tilted-mixture term \(e^{-sL_n}\); use \(e^{(1-s)L_n}\) times the reference on the negative tail. Sum the resulting geometric series. On \(|L_n|\le T\), one can then restrict to \(\|X_n\|\le R\) with uniformly vanishing loss as \(R\to\infty\): bound the minimum by the reference and use (5). In a ball of radius \(\sqrt n\,R'\), the slab contains at most \(O_T((1+\sqrt n R')^{d-1})\) integer points (fix the coordinates except one with \(b_j\ne0\)). Summing the Gaussian upper bound in successive annuli proves the assertion. These two tail steps also bound the limits below uniformly over Gaussian mixtures: on score tails use the bounded slice masses of all Gaussian components; on a fixed score window use \(g_0\) for the spatial tail.

On a compact window, \(X_n\) and \(P_H X_n\) differ by \(O(T/\sqrt n)\), where \(P_H\) is orthogonal projection. In the nonarithmetic case the integer count slab has limiting normalized measure
\[
  n^{-(d-1)/2}\!\sum_{z\in\mathbb Z^d}
    F(P_H(z-nq')/\sqrt n, b^\mathsf T(z-nq'))
      \ \longrightarrow\ \frac1{\|b\|}\int_H\int_\mathbb R F(x,l)\,dl\,dx
                                                                         \tag{6}
\]
for compact continuous \(F\). To see this, apply Poisson summation first to smooth compact tests. The Fourier variables of any nonzero integer frequency \(k\) become \((\sqrt n P_H k,\ k\cdot b/\|b\|^2)\). No such \(k\) is parallel to \(b\), so each term tends to zero. The transform decays rapidly and the combined norm is bounded below by a constant times \(\|k\|\), uniformly for \(n\ge1\). Hence dominated summation gives the zero-frequency limit, independent of the translation offsets; the determinant of the coordinate map gives \(1/\|b\|\). Smooth upper and lower approximation on a common compact set gives (6) for continuous tests. For large \(n\) all count points in a fixed window belong to the count simplex since \(q\) is interior.

For \(b=hB\), the score layers are \(h(j-\delta_n)\). Their count lattices in \(H\) are translates of \(H\cap\mathbb Z^d\), of covolume \(\|B\|\): a primitive integer normal admits an integer vector of normal coordinate 1, and adjoining it to a lattice basis of the kernel produces a fundamental parallelepiped of volume 1. Thus along \(\delta_n\to\delta\), (6) instead gives \(\|B\|^{-1}\sum_j\int_H F(x,h(j-\delta))dx\) by Riemann sums. Shifts of the count lattice do not affect the limit. If \(d=1\) the spatial sum is zero-dimensional with the same convention.

## 3. Compactness of the mixture window and exact multipliers

Consider any sequence of input-type mixtures. Let \(\eta=\max_{a:c_a<c}c_a/c<1\) when inactive rows exist. The product weight \(a_{n,t}\) bounds the contribution of input types with more than \(K\) inactive positions by \(\eta^K\) times a uniform density bound in (5). With at most \(K\) inactive positions, normalize the remaining active empirical weights \(\widehat t\) to mass 1 and put
\[
          v_{n,t}=\sqrt n\left(\sum_a\widehat t_a Q_a'-q'\right)\in\mathcal V.
\]
On this cutoff the full tilted covariance differs from \(\Sigma_{\widehat t}\) by \(O(K/n)\), and the full standardized mean differs from \(v_{n,t}\) by \(O(K/\sqrt n)\). Terms with \(\|v_{n,t}\|\) large are uniformly negligible on a fixed compact window by (5). Ignore the type with no active positions, which is exponentially suppressed if present. The weighted measures \(\sum_t\omega_t a_{n,t}\delta_{(\widehat t,v_{n,t})}\) have mass at most 1, so subsequential vague limits exist on the product of the active simplex and \(\mathcal V\) (e.g. compactify the second coordinate by one point). Every finite limit center forces \(\sum_a\widehat t_aQ_a=q\), by the definition of \(v_{n,t}\). Thus the finite part of the limit is a subprobability on \(\mathcal T\times\mathcal V\). By the uniform local estimates, letting the inactive and center bounds tend to infinity gives, along that subsequence, local uniform convergence of the rescaled tilted-mixture point masses to \(g_\pi\). The covariance family is compact positive definite, which supplies the shared continuity and tail bounds for this step.

Conversely any \((t,v)\in\mathcal T\times\mathcal V\) is realizable. Write \(v=\sum_a\lambda_a(Q_a'-q')\) with \(\lambda_a\ge0\) on the active rows. Choose active counts by rounding \(n\) times the probability vector
\[
             (1-n^{-1/2}\textstyle\sum_a\lambda_a)t
                     +n^{-1/2}(\lambda_a)_a
\]
with total \(n\) and bounded integer rounding errors. Its covariance tends to \(\Sigma_t\), its standardized mean to \(v\), and its product weight is 1. This covers boundary \(t\), not only interior weights. Mix finitely many such rounded types to realize finite \(\pi\); approximation and the window/tail bounds cover every \(\pi\).

Use the local limits (5) and the slab sums on smooth-cutoff compact windows of \((P_H X_n,L_n)\). The compactly supported test is the minimum of \(e^{(1-s)l}g_0(x)\) and \(e^{-sl}g_\pi(x)\), times the cutoff. Uniform convergence on that window and the bounded normalized count of the slab justify replacing the exact summands; using continuous cutoffs avoids any arithmetic-seam issues. The tail bounds remove the cutoffs uniformly. On the nonarithmetic slab the scalar integral, including \(a=0\) or \(b'=0\) by continuity, is
\[
       \int_\mathbb R \min(e^{(1-s)l}a,e^{-sl}b')\,dl
                =(s^{-1}+(1-s)^{-1})a^s(b')^{1-s}.
\]
This gives (2); the arithmetic sum gives (4) along every phase subsequence. The maximized phase function is continuous: truncate score and space using the same uniform tails and take the supremum of the uniformly equicontinuous truncated functions of the phase (use a continuous score cutoff). It is periodic by reindexing \(j\); hence the subsequential result implies (4) with the actual \(\delta_n\). For either case, maximizing over subprobabilities is no better than over probabilities because the integrand is nondecreasing in \(g_\pi\). Vague compactification and the same local convergence and tail estimates give a maximizing subprobability, which can be completed by a point mass if necessary. Thus both displayed suprema are maxima.

## 4. When independent inputs lose

A fixed iid input mixture giving \(m\) realizes the reference tilted distribution \(M_{n,0}\) on the two sides of the minimum. Its multiplier is obtained by using \(g_0\) in place of \(g_\pi\). Equivalently in the Gaussian formulation, for any \(t\in\mathcal T\) one has the covariance identity
\[
        \Sigma_0=\Sigma_t+\sum_a t_a(Q_a'-q')(Q_a'-q')^\mathsf T.
                                                                         \tag{7}
\]
A centered Gaussian shift with the second covariance is supported on the span of directions of the positive-weight rows, which is inside the cone \(\mathcal V\): their positive combination is zero. Mixing its shifts gives \(g_0\) exactly by convolution.

No sequence of independent but non-identical input mixtures can do better. Its output is \(\bigotimes_i m_i\) with each \(m_i\in K\). Its overlap is at most \(\prod_i H_s(m_i)\). The uniformly strictly negative Hessian of \(H_s\) on this compact positive hull and the supporting inequality at \(m\) imply \(H_s(m_i)\le c-\kappa\|m_i-m\|^2\) for a fixed \(\kappa>0\). Hence sequences with nonvanishing normalized overlap can be restricted to \(\sum_i\|m_i-m\|^2=O(\log n)\). Symmetrizing gives an upper bound on overlap, and in its tilted count law the rows are independent with distributions proportional to \(m_i e^{sr}\), their individual normalizations at most \(c\). They are in a uniformly positive compact set and their average covariance tends to \(\Sigma_0\) by Cauchy–Schwarz and the preceding bound. Use the same windows and (5). If the tilted standardized mean shift is unbounded, or its total tilted mass tends to zero, its local contribution tends to zero. Otherwise a subsequential tilted local density is \(\theta\phi_{\Sigma_0}(x-v)\) for some \(0<\theta\le1\) and \(v\in\mathbb R^d\). Its integral on \(H\) is at most that of \(g_0\), since shifting a Gaussian away from its central section decreases the normal density there. Nonarithmetic Hölder bounds the resulting integral by \(\int_Hg_0\); in the arithmetic case integrate each minimum and bound it by the minimum of the two corresponding integrals. Both upper bounds are attained by the iid saddle.

For the nonarithmetic strictness criterion, write \(\widehat b=b/\|b\|\). The component at \(t,v\) has slice mass
\[
        \frac{\exp(-(\widehat b\cdot v)^2/(2\sigma_t^2))}
                         {\sqrt{2\pi}\,\sigma_t},
              \qquad \sigma_t^2=\widehat b^\mathsf T\Sigma_t\widehat b .
\]
By (7), \(\sigma_t\le\sigma_0\). If all are equal, no component exceeds the reference mass, and Hölder bounds the objective in (2) by the iid value. If some \(\sigma_t<\sigma_0\), the component at \(t,0\) gives larger slice mass. Starting at \(g_0\), add a small fraction of that component by mixing. The derivative of the integral at fraction zero is \((1-s)(\int_H\phi_{\Sigma_t}-\int_H g_0)>0\); differentiation is justified by the positive initial density and domination by a fixed multiple of the two slice densities for fractions \(\le1/2\). Thus there is a strict gain. This proves (3) and separates independently generated inputs from correlated inputs at the exact leading-constant scale, not at the exponent.

## 5. Reduction of the mixture optimization to Gaussian shifts

Assume now the nonarithmetic case, \(\mathcal V\) a linear space, and \(\Sigma_t=\Sigma_f\) for all \(t\in\mathcal T\). Write \(K_f\) and \(K_0\) for the conditional covariance matrices on \(H\) given zero normal coordinate of the centered Gaussians with covariances \(\Sigma_f,\Sigma_0\). They are positive definite on \(H\), with \(K_0\succeq K_f\) by (7): their inverse forms are the restrictions of the corresponding full precision forms. Write \(\sigma_f,\sigma_0\) for their normal standard deviations along \(\widehat b\). For any \(v\in\mathcal V\) the slice of its translated component is
\[
      \phi_{\Sigma_f}(x-v)=
        c_f e^{-(\widehat b\cdot v)^2/(2\sigma_f^2)}
              \phi_{K_f}(x-Tv),\quad x\in H,\quad
      T v=v-\frac{\Sigma_f\widehat b}{\sigma_f^2}(\widehat b\cdot v),
      \quad c_f=(2\pi\sigma_f^2)^{-1/2}.
\]
For a fixed \(u=Tv\), maximize the weight by minimizing the squared normal displacement on the affine fiber of \(T\) in \(\mathcal V\). The best penalty is \(u^\mathsf T P u/2\) for some \(P\succeq0\) of rank at most one on \(U=T\mathcal V\). Indeed if the kernel of \(T\) allows changing that normal coordinate, make it zero; otherwise it is a linear functional of \(u\). A linear choice of a best \(v\) is possible in either case. Since the objective is nondecreasing in each density value, it is enough to mix the components
\[
                  f_u(x)=c_f e^{-u^\mathsf T P u/2}\phi_{K_f}(x-u),
                  \qquad u\in U .
\]

For a centered Gaussian prior with covariance \(C\succeq0\) on \(U\), its mixture \(g_C\) has mass \(c_f\det(I+CP)^{-1/2}\) on \(H\) and normalized conditional covariance
\[
           K(C)=K_f+C^{1/2}(I+C^{1/2}P C^{1/2})^{-1}C^{1/2},
\]
with the last operator placed on \(U\subseteq H\). This follows by Gaussian tilting before convolution. Define \(c_0=(2\pi\sigma_0^2)^{-1/2}\). The objective of (2) for \(C\) is
\[
 \begin{split}
 F(C)={}&c_0^s c_f^{1-s}\det(I+CP)^{-(1-s)/2}
         \det(K_0)^{-s/2}\det(K(C))^{-(1-s)/2}\\
       &\hspace{26mm}\cdot
         \det\!\left(sK_0^{-1}+(1-s)K(C)^{-1}\right)^{-1/2}.          \tag{8}
 \end{split}
\]
If \(U=0\), there is just its unique point prior. Otherwise \(F(C)\) attains a maximum: whenever \(\|C\|\to\infty\), either the penalty determinant tends to infinity along a subsequence, or along a subsequence where it is bounded the added covariance dominates a fixed multiple of \(C\). In the former case use Hölder and vanishing mass, and in the latter use the divergence of \(\det K(C)\) and the positive lower bound \(sK_0^{-1}\) in the last determinant. This shows vanishing along any sequence escaping to infinity and proves attainment on the closed PSD cone.

To prove global optimality over all priors, let \(C_*\) maximize (8) and \(g_*=g_{C_*}\). The supporting first-variation factor for the objective is \(g_0^s g_*^{-s}\), up to the positive multiplier \(1-s\). Its integral against one component equals
\[
     \Psi(u):=\int_H g_0^s g_*^{-s} f_u\,dx
                        =k\,e^{-u^\mathsf T D u/2},\qquad k>0 ,
\]
for a symmetric \(D\) on \(U\), initially not known to be PSD. Complete the square: the relevant quadratic form in \(x\) is \(K_f^{-1}+sK_0^{-1}-sK(C_*)^{-1}\succ0\) because \(K(C_*)\succeq K_f\). Consequently the center has a genuine quadratic weight and there is no linear term. Averaging \(\Psi\) under the maximizing Gaussian prior is just \(F(C_*)<\infty\), giving
\(I+C_*^{1/2}DC_*^{1/2}\succ0\) by Gaussian integrability on its support.

For a covariance variation \(\Delta\), differentiate the Gaussian objective at \(C_*\). Equivalently differentiate the mixture linearly tested by \(g_0^s g_*^{-s}\), and multiply by \(1-s\). This is justified even when \(C_*\) is singular: \(K(C)=K_f+C(I+PC)^{-1}\) and the mixture prefactor extend smoothly to a neighborhood of \(C_*\), with strictly positive covariance on \(H\); the Gaussian integrands and first variations are dominated there by a polynomial times an integrable Gaussian. The linear test is \(\mathbb E_{N(0,C)}\Psi=k\det(I+CD)^{-1/2}\) on valid nearby PSD covariances, so its derivative in direction \(\Delta\) is
\[
    -\tfrac12 F(C_*)\operatorname{tr}(\mathcal D\Delta),\qquad
    \mathcal D=D(I+C_* D)^{-1}
       =D-D C_*^{1/2}(I+C_*^{1/2}D C_*^{1/2})^{-1}C_*^{1/2}D .
\]
Every rank-one increase is allowed, hence \(\mathcal D\succeq0\); the displayed expression gives \(D\succeq\mathcal D\succeq0\). The direction \(-C_*\) is allowed as well, giving \(\operatorname{tr}(\mathcal D C_*)=0\). For \(D\succeq0\), \(\mathcal D=D^{1/2}(I+D^{1/2}C_*D^{1/2})^{-1}D^{1/2}\) has the same kernel as \(D\), hence \(DC_*=0\). Thus the Gaussian prior has average \(\Psi=k\), the largest possible over all shifts. The pointwise concavity inequality for \(g^{1-s}\), integrated against \(g_0^s\), now gives a global upper bound \(F(C_*)\) on every probability mixture of the components. Finally lift this Gaussian on \(U\) by the linear choice of \(v\) to obtain the stated Gaussian prior on \(\mathcal V\).

## 6. A three-symbol convolution with a strict gain

On \(\mathbb Z/3\), use source \(\mu=(3,2,1)/6\); its translates are
\[
 W_0=(3,2,1)/6,\quad W_1=(1,3,2)/6,\quad W_2=(2,1,3)/6.
\]
Put \(z_*=(2,3,1)\), \(m=(W_0+W_1)/2\), \(q=m z_* /(13/6)\) coordinatewise. The tilted normalizations before a common scale are \(13/6,13/6,10/6\). There is a unique \(k>1\) with
\[
        \frac1k\log\sum_y m(y)z_*(y)^k=\sum_y q(y)\log z_*(y).
\]
Indeed the left side is strictly increasing, starts below the right side at \(k=1\) by \(D(q\|m)>0\), and its limit is the larger \(\log\max z_*\). Set \(\nu(y)\propto m(y)z_*(y)^k\), \(s=1/k\). The normalization condition gives \(q\cdot r=0\). The active-row dot products establish the support inequality at \(m\), proving that \(s,m\) are the stated saddle (convexity in \(s\) and concavity in \(m\)). The target is outside the hull: \(\nu\cdot z_*>m\cdot z_*=13/6\), by positive covariance of \(z_*\) with its strictly increasing power under \(m\), while every hull point has dot product at most \(13/6\).

Here the score is nonarithmetic since \(\log 2/\log 3\) is irrational. With the two active weights \(1/2,1/2\), the conditional tilted score means differ: their difference is proportional to \(4\log2-3\log3\ne0\). Thus (3) is strict by (7). Even this three-point additive convolution admits a correlation advantage in the leading multiplier. For example a mixture of an iid padding law and the law with equal fixed counts of the two active shifts, permuted uniformly, gives a strict asymptotic increase for a sufficiently small positive mixture weight. The finite calculation does not rely on any real system parameters.

## Comparison and replay

* [Brandão–Harrow–Lee–Peres, Adversarial Hypothesis Testing and a Quantum Stein's Lemma for Restricted Measurements](https://arxiv.org/abs/1308.6702), Theorem 7, gives the Chernoff exponent in a broader adversarial model that permits adapting to prior outcomes. The exponent \(c\) is not the novelty here; the sharp multipliers concern the output laws of input mixtures prepared independently of the channel randomness, not that adaptive model.
* [Vera-Sigüenza–Esposito, arXiv:2608.28068v1](https://arxiv.org/html/2608.28068v1), §V-B refine the polynomial order of asymmetric composite bounds for iid classes, and distinguish that from the leading multiplicative constant. Our objective is total overlap over arbitrary correlated open-loop inputs. The score-slab limit, the covariance optimization, and the strict gain condition above address that leading multiplier.
* [Bahadur–Ranga Rao, On Deviations of the Sample Mean](https://doi.org/10.1214/aoms/1177705674) give the classical sharp iid tail asymptotics; the iid specialization here is included for comparison. [Berry, The Accuracy of the Gaussian Approximation to the Sum of Independent Variates](https://doi.org/10.1090/S0002-9947-1941-0003498-3) is used for a uniform interval-mass upper bound after scalar tilting. The lattice-vs-nonlattice constant is obtained here by the count-slab summation in (6), not inferred from a scalar weak central limit theorem.

Run **verify-forward-correlated-overlap.py** to check the tilted count identities, the three-symbol strictness example, finite count-slab sums and the scalar score integral. The asymptotic theorem and the Gaussian optimality argument are analytic; the script is not used to infer a limit from finite data.
