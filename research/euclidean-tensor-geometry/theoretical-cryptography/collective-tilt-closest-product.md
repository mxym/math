# Closest product laws for known collective tilts

We give a finite-dimensional total-variation variational principle for a known high-dimensional law: a tilt through finitely many delocalized linear modes and one diffuse quadratic score. The competing products can have any marginals, even singular or without moments. The reduction leads to a sharp symmetry-breaking threshold for the closest product to a symmetric mixture of two nearby independent laws.

## 1. Product approximation reduces to collective mean shifts

For each \(n\) let \(R_n=\bigotimes_i R_{n,i}\) be centered independent real blocks of bounded dimensions, with a common subgaussian bound \(\mathbb E e^{u\cdot X_i}\le e^{K^2\|u\|^2/2}\). Let \(\Sigma_n\) be their block-diagonal covariance. In the concatenated real coordinates let \(A_n\) be a supplied real matrix with a fixed number \(r\) of columns, and let \(E_n=E_n^{\mathsf T}\) be a supplied real symmetric matrix with zero diagonal blocks. Assume
\[
\begin{gathered}
 \|A_n\|_{\mathrm F}+\|E_n\|_{\mathrm F}=O(1),\qquad
       \max_i\|(A_n)_i\|_{\mathrm F}+\|E_n\|_{\rm op}\to0,\\
 C_n=A_n^{\mathsf T}\Sigma_n A_n\longrightarrow C>0,\qquad
 v_n=\tfrac12\|\Sigma_n^{1/2}E_n\Sigma_n^{1/2}\|_{\mathrm F}^2\longrightarrow v.
\end{gathered}                                                           \tag{1}
\]
Zero linear modes (\(r=0\)) are allowed with the empty matrix convention. For the known scores write
\[
  Z_n=A_n^{\mathsf T}X,\qquad S_n=-X^{\mathsf T}E_n X/2,\qquad
  dP_n/dR_n= W(Z_n,S_n)/\mathbb E_{R_n} W(Z_n,S_n).
\]
Here \(W\) is a fixed continuous nonnegative function, with \(\sup_n \mathbb E_{R_n} W(Z_n,S_n)^p<\infty\) for some \(p>1\), after discarding any finite initial segment if needed. Write \(R_*=N_r(0,C)\otimes N(0,v)\), with \(N(0,0)\) a point mass, assume \(\mathbb E_{R_*}W>0\), and put \(dP_*=W\,dR_*/\mathbb E_{R_*}W\).

Then the exact limiting closest-product distance is
\[
 \boxed{\displaystyle
 \lim_{n\to\infty}\inf_{Q_n\ {\rm block\ product}}\|P_n-Q_n\|_{\rm TV}
     =\min_{m\in\mathbb R^r}
         \|P_*-N_r(m,C)\otimes N(0,v)\|_{\rm TV}.}                       \tag{2}
\]
For every mean on the right, an independent common-direction exponential tilt of the reference block factors attains its limiting distance. Under these hypotheses an arbitrary product may change the means of the delocalized linear modes, but cannot change their limiting covariance or the diffuse score at leading order on its overlap with \(P_n\).

This concerns fully specified forward laws. Neither a hidden parameter nor unknown samples enter (1) or (2).

## 2. Joint Gaussian reference limit and the easy direction

Under \(R_n\), \((Z_n,S_n)\Rightarrow R_*\). For a fixed characteristic-function argument, the exponent \(i t\cdot Z_n+i u S_n\) is affine in each block separately. Set \(\rho_i=\|(A_n)_i\|_{\mathrm F}+\|(E_n)_{i,*}\|_{\mathrm F}\). Its random linear coefficient in block \(i\) has third absolute moment at most \(C_{t,u}\rho_i^3\) by subgaussianity of the other independent blocks. Replacing the blocks one at a time by centered Gaussian blocks with their same covariance cancels the first two Taylor terms and costs \(O(\sum_i\rho_i^3)=o(1)\); here \(\sup_i\rho_i=o(1)\) and \(\sum_i\rho_i^2=O(1)\).

In the Gaussian reference write \(X=\Sigma_n^{1/2}G\) for standard \(G\). Let \(H=\Sigma_n^{1/2}E_n\Sigma_n^{1/2}\) and \(F\) project onto the column span of \(\Sigma_n^{1/2}A_n\). Replacing \(H\) by \((I-F)H(I-F)\) changes the quadratic score by \(o_{L^2}(1)\), since their difference has rank at most \(2r\) and operator norm \(O(\|H\|_{\rm op})=o(1)\). The resulting score is independent of \(Z_n\), its mean is \(o(1)\) since the trace of \(H\) was zero, and its variance is \(v_n+o(1)\). The Gaussian eigenvalue expansion gives the scalar Gaussian limit (even for \(v=0\)) since the maximum eigenvalue in absolute value tends to zero. This proves the joint limit. The moment assumption on \(W\) makes \(W\) uniformly integrable and gives convergence of the normalizing constants to \(\mathbb E_{R_*}W>0\), so the joint score law under \(P_n\) converges weakly to \(P_*\).

For a proposed \(m\) take \(h=C^{-1}m\) and
\[
         dQ_{n,h}/dR_n=e^{h\cdot Z_n}/\mathbb E_{R_n}e^{h\cdot Z_n}.
\]
This is a product exactly. The normalizer tends to \(e^{h^{\mathsf T}Ch/2}\), since \(h\cdot Z_n\) is uniformly subgaussian by (1). The TV distance of \(P_n,Q_{n,h}\) is half the \(R_n\)-expectation of the absolute difference of their normalized likelihoods. Weak convergence of the joint score and uniform integrability imply convergence of this absolute difference to its \(R_*\) expectation. The latter is the distance on the right of (2) at mean \(m\). The minimum exists: the distance is continuous in \(m\) by Gaussian \(L^1\) translation continuity, tends to one at infinity by tightness, and at zero is strictly below one because \(P_*\ll R_*\).

## 3. Why arbitrary products cannot do better

We detail the part that rules out large, heavy, or singular changes to the factors. The cutoff device is related to the [weak quadratic result](https://github.com/mxym/math/blob/3c5bcc30eda14af54a217bc5dbc3bbd1bbf8d642/research/euclidean-tensor-geometry/theoretical-cryptography/weak-quadratic-closest-product-tv.md), but the continuum of possible collective mean shifts survives here.

Let \(Q_n\) be any products whose distance from \(P_n\) is \(\le1-\delta\) along a subsequence. With \(L=dP_n/dR_n\), the Hellinger affinity satisfies
\[
 \delta\le {\mathcal A}(P_n,Q_n)
    \le \|L\|_p^{1/2}{\mathcal A}(R_n,Q_n)^{1-1/p}.
\]
Indeed restrict \(Q_n\) to its \(R_n\)-absolutely continuous component, write the affinity as \(\mathbb E_{R_n}\sqrt L\,u\) and interpolate \(u=\sqrt{dQ_{n,\rm ac}/dR_n}\) between \(L^1\) norm \({\mathcal A}(R_n,Q_n)\) and \(L^2\) norm at most one after Hölder. The right prefactor is bounded by the uniform \(p\)-moment and the positive limiting normalizer. Thus the sum of squared Hellinger distances of the marginal factors to \(R_{n,i}\) is \(O_\delta(1)\) by affinity factorization and \(1-a\le-\log a\).

Omit any block with \(\rho_i=0\) by projection, and fix \(0<\gamma<1/2\), \(T_i=\rho_i^{-\gamma}\). For \({\cal D}=\{\|X_i\|\le T_i \text{ for all }i\}\), the subgaussian union bound gives \(R_n({\cal D}^c)=o(1)\), since each marginal tail is \(o(\rho_i^2)\) uniformly. Hölder gives \(P_n({\cal D}^c)=o(1)\), so \(Q_n({\cal D})\ge\delta-o(1)\). The conditioned \(Q_n'\) is product. The sum of squared marginal Hellinger distances between \(Q_n\) and \(Q_n'\) is at most \(-\log Q_n({\cal D})\): each marginal affinity is the square root of its cutoff mass. The triangle inequality now gives \(\sum_i h_i^2=O_\delta(1)\) for \(h_i=h(R_{n,i},Q_{n,i}')\).

Independently per block, maximally couple \(X_i\sim Q_{n,i}'\) with \(X_i^0\sim R_{n,i}\), put \(m_i=\mathbb E X_i\), \(Y_i=X_i-m_i\), and \(D_i=Y_i-X_i^0\). Let \(d_i=\mathbb E\|D_i\|^2\). Under a common dominating measure, \(q-r=(\sqrt q-\sqrt r)^2+2\sqrt r(\sqrt q-\sqrt r)\) implies
\[
   d_i\le C(h_i+h_i^2 T_i^2+\rho_i^2),\qquad
   m_i=b_i+c_i,\quad \|b_i\|\le C(h_i+\rho_i^2),\quad
   \|c_i\|\le h_i^2 T_i.                                                \tag{3}
\]
For the signed linear part of the density difference, use Cauchy–Schwarz against the reference second or fourth moment. For the square term use the cutoff on the ball and the reference moment tail outside, \(O(\rho_i^2)\). The second-moment bound controls the squared coupling difference on the mismatch event by twice the corresponding total variation-weighted second moment of the residual marginals. Centering cannot increase its second moment.

It follows that \(\sum_i\rho_i^2d_i=o(1)\) by Cauchy–Schwarz and \(\max_i \rho_i=o(1)\). Thus \(A_n^{\mathsf T}Y-A_n^{\mathsf T}X^0\to0\) in \(L^2\), and \(A_n^{\mathsf T}m\) is bounded because \(\|b\|=O(1)\) and \(\sum_i\rho_i\|c_i\|=o(1)\). For the quadratic score, centered terms from distinct unordered pairs of blocks are uncorrelated. Expanding \(Y_i=X_i^0+D_i\) shows that the centered score difference has variance bounded by a constant times
\[
             \sum_{i\ne j}\|(E_n)_{ij}\|_{\mathrm F}^2(d_i+d_j+d_id_j)=o(1).
\]
In the double term the bounded portions \(O(h_i+\rho_i^2)\) reduce to the single-term bound, and products of the remaining \(h_i^2T_i^2\) terms cost at most \(\rho_*^{2-4\gamma}(\sum_i h_i^2)^2=o(1)\), for \(\rho_*=\max_i\rho_i\), by \(\|(E_n)_{ij}\|_{\mathrm F}\le\min(\rho_i,\rho_j)\). Adding back the means does not change the leading score. Indeed (3) gives \(\|E_n m\|\le\|E_n\|_{\rm op}\|b\|+\sum_j\rho_j\|c_j\|=o(1)\) and \(\|(E_n m)_i\|\le C\rho_i^{1-\gamma}\), by \(\min(\rho_i,\rho_j)\rho_j^{-\gamma}\le\rho_i^{1-\gamma}\). Thus \(|m^{\mathsf T}E_n m|\le\|b\|\|E_n m\|+\sum_i\|c_i\|\|(E_n m)_i\|=o(1)\). By independence, the variance of \(m^{\mathsf T}E_nY\) is at most \(C\sum_i(1+d_i)\|(E_n m)_i\|^2=o(1)\), using (3) and the same \(\rho_*^{2-4\gamma}\) estimate.

On a further subsequence \(A_n^{\mathsf T}m\to m_*\). The coupling proves that the score law under \(Q_n'\) tends to \(N_r(m_*,C)\otimes N(0,v)\). For any continuous \(0\le f\le1\) of the two scores, test on the full space with \(1_{\cal D} f(Z_n,S_n)\). Under \(P_n\) the cutoff costs \(o(1)\). Under \(Q_n\) the expectation is at most that under \(Q_n'\). Taking the limit and the supremum over continuous \(f\) gives at least the limiting score TV distance, since Borel probability measures on finite-dimensional Euclidean space are regular. This gives the required lower bound on every subsequence bounded away from one; sequences tending to one already satisfy it. Along with Section 2 this proves (2).

## 4. Nonvanishing quadratic modes and centering

Take \(W(z,s)=\exp(s-z^{\mathsf T}Bz/2)\), where \(B\) is a supplied symmetric \(r\times r\) matrix and \(C^{-1}+B>0\). For a subgaussian reference the uniform \(p\)-moment is ensured, for instance, by \(K^2(\sup_n\|A_n\|_{\rm op}^2)\|B_-\|_{\rm op}<1\): choose a \(p>1\) and Hölder exponents sufficiently close to one for the negative quadratic mode, use a Gaussian auxiliary bound for that mode and the bounded exponential moments of the diffuse score. The latter follow by decoupling the zero-block-diagonal matrix across a random block bipartition and computing the subgaussian determinant moment, as in Section 2 of the linked weak quadratic result. For Gaussian references the strict condition \(C^{-1}+B>0\) itself implies the uniform moment: choose \(p>1\) with \(I+p C^{1/2}B C^{1/2}>0\), then choose its small slack to apply Hölder with the diffuse term. These claims need no smallness of the positive part of \(B\).

Now \(P_*=N(0,(C^{-1}+B)^{-1})\otimes N(v,v)\). In (2) the centering \(m=0\) is optimal. For a fixed value of the second score the level sets of the two densities in \(z\) are centrally symmetric ellipsoids (one translated by \(m\)). The overlap integral of two densities is the integral of intersection volumes of their same-level sets. For symmetric convex sets \(K,L\), \(\operatorname{vol}(K\cap(L+m))\le\operatorname{vol}(K\cap L)\): the midpoint Minkowski sum of \(K\cap(L+m)\) and its negative is contained in \(K\cap L\), and Brunn–Minkowski applies. This proves the assertion, also when the second score is a point mass, and more generally whenever the first density's relevant slices have symmetric convex level sets. Thus (2) recovers the diffuse Gaussian profile and extends it to finite nonvanishing delocalized quadratic modes.

## 5. A sharp symmetry-breaking threshold

A symmetric forward tilt need not have its optimal product centered. For example fix scalar linear covariance \(C=1\), \(E_n=0\), and take \(W(z)=\cosh(az)\), \(a\ge0\). For symmetric reference factors this is exactly an equal mixture of two pure product exponential tilts in opposite directions. It applies to fair signs with \(Z_n=n^{-1/2}\sum_i X_i\), or independent centered discrete Gaussians standardized to variance one. The limiting problem is to approximate
\[
 P_*=\tfrac12 N(a,1)+\tfrac12 N(-a,1)
\quad\text{by a location translate }N(m,1)\text{ in TV}.
\]
Let \(t_c\) be the unique positive solution
\[
                  2\,\log\cosh(t_c)\,\tanh(t_c)=t_c,\qquad
             a_c=\sqrt{t_c/\tanh(t_c)}\approx1.271774.                   \tag{4}
\]
For \(0\le a\le a_c\) the unique minimizing mean is zero. For \(a>a_c\) there are precisely two minimizing means \(\pm m_a\), with \(0<m_a<a\). One branch starts at zero at \(a_c\), with \(m_a\) asymptotic to a positive constant times \(\sqrt{a-a_c}\) from the right. These statements give the optimal **whole law** product limit, not the distance of a fixed marginal or to a prespecified product.

Here is the proof of the scalar optimization. Let \(D_a(m)\) denote the TV, and consider \(m\ge0\) by symmetry. For \(a=0\) the statement is immediate. For \(0<m<a\), put \(y=x-m\); the log likelihood ratio of the mixture density to the approximant is
\[
       g_m(y)=\log\cosh(a(m+y))-my-(a^2+m^2)/2.
\]
This is strictly convex, is negative at zero, and tends to infinity at both ends. Its roots are \(-r_-\) and \(r_+\) with positive radii. The signed integral between the crossing points gives
\[
                       D_a'(m)=\varphi(r_-)-\varphi(r_+),
\]
where \(\varphi\) is the standard Gaussian density; moving boundary terms cancel because the densities agree there. For \(m\ge a\) the ratio as a function of \(x\) is strictly decreasing, with one crossing, giving increasing distance. This includes the \(m=a\) boundary by continuity. For \(0<m<a\),
\[
   g_m(y)-g_m(-y)
     =2\big[\operatorname{atanh}(\tanh(am)\tanh(ay))-my\big].
\]
The ratio \(\tanh(my)/\tanh(ay)\) is strictly increasing on \(y>0\), from \(m/a\) to one, by taking its logarithmic derivative and using monotonicity of \(z/\sinh z\). If \(a\tanh(am)\le m\) then the last displayed difference is strictly negative for all \(y>0\), so \(r_+>r_-\) and \(D_a'(m)>0\). If \(a\tanh(am)>m\), there is exactly one positive radius \(r=r(m)\) where the difference vanishes. It is positive before this radius and negative after. Comparing the two roots shows that \(D_a'(m)\) has the opposite sign to
\[
     G(m)=g_m(r(m))=g_m(-r(m))
       =\tfrac12\log(1+\sinh^2(am)+\sinh^2(ar(m)))-(a^2+m^2)/2.         \tag{5}
\]
Indeed if \(G>0\) both roots' radii are below \(r\), and there \(g_m(y)>g_m(-y)\) implies \(r_+<r_-\). If \(G<0\) both are above \(r\), giving the reverse; \(G=0\) puts the two at the same radius.

For \(a\le1\) the no-positive-radius case holds for all \(m>0\). For \(a>1\) let \(m_0\in(0,a)\) be the unique positive solution \(a\tanh(am_0)=m_0\), which exists by strict concavity of \(a\tanh(am)\) on \(m>0\). On \(0<m<m_0\), the curve
\[
                  \tanh(mr)=\tanh(am)\tanh(ar)                         \tag{6}
\]
has \(0<r<a\), since at \(r=a\) the ratio \(\tanh(mr)/\tanh(ar)\) is strictly above \(\tanh(am)\). It is strictly decreasing: \(\tanh(mr)/[\tanh(am)\tanh(ar)]\) is strictly increasing in each of \(m,r\) when both are in \((0,a)\), by the same log derivative used above. Its two limiting radii are \(m_0\) at \(m=0\), and zero at \(m=m_0\); these follow from (6), dividing by \(m\) at the first endpoint. It crosses \(r=m\) exactly once. When \(r\le m\), the first term of (5) is at most \(am\): write it as \(\tfrac12\log(\cosh(a(m+r))\cosh(a(m-r)))\) and use \(\log\cosh(x)\le|x|\). Thus \(G(m)<0\) there.

For \(m<r\) we next show the first term of (5) is strictly decreasing along the curve. This is the ingredient that rules out a discontinuous jump or a second pair of minima. Write \(x=am\), \(y=ar\), \(b=a^2\), \(T=xy/b\), and \(H=\tfrac12\log(1+\sinh^2 x+\sinh^2 y)\). Implicitly differentiating \(\log(\tanh T/(\tanh x\,\tanh y))=0\), the condition \(dH/dx<0\) is
\[
    A B(yB-xA)> b L(B^2-A^2),\qquad
          A=\sinh(2x),\ B=\sinh(2y),\ L=\sinh(2T).                     \tag{7}
\]
For example \(-y'=(B/A)(yA/b-L)/(xB/b-L)\); both subtracted numerators are positive by the preceding log derivative. To see (7), set \(p=\tanh x,q=\tanh y\) and \(u=p^2,w=q^2\) with \(0<u<w<1\). Substituting \(T=\operatorname{atanh}(pq)\) from (6) and \(b=xy/T\), it becomes
\[
          (w-u)f(uw)<w(1-u)f(u)-u(1-w)f(w),\qquad
              f(z)=\sqrt z/\operatorname{atanh}\sqrt z.               \tag{8}
\]
To verify (8), expand \(f(z)=1-\sum_{k\ge1}c_k z^k\) with all \(c_k\ge0\) and \(c_2>0\). This sign follows directly: the inverse series has coefficients \(a_k=1/(2k+1)\) and \(c_n=a_n-\sum_{j=1}^{n-1}c_j a_{n-j}\). Since \(a_\ell/a_{\ell-1}\) strictly increases in \(\ell\), comparison with \(a_{n-1}=\sum_{j=1}^{n-1}c_j a_{n-1-j}\) gives \(c_n\ge0\) by induction, strict from \(n=2\); \(c_n\le a_n\) gives convergence. A constant satisfies (8) with equality. For \(z^k\) the reversed inequality holds, strictly when \(k\ge2\), because after division by \((uw)^k\) and rearrangement it says
\[
    \frac{w^{-(k-1)}-1}{1-w}\le
    \frac{u^{-(k-1)}-1}{1-u},
\]
the sum of decreasing negative powers. Subtracting the monomials with the nonnegative coefficients proves (8).

Hence \(G\) is strictly decreasing until the diagonal \(m=r(m)\), and then negative. Its initial value is \(\log\cosh(am_0)-a^2/2\). Put \(t=am_0\), so \(a^2=t/\tanh t\), strictly increasing from one. The sign of the initial value is the sign of \(2(\log\cosh t/t)\tanh t-1\), strictly increasing from a negative value to a positive one: both positive factors increase strictly on \(t>0\), the first by convexity and vanishing at zero. This proves (4) and the claimed uniqueness/sign regimes. In the supercritical case \(m_a\) is the unique positive zero of (5) before \(m=r(m)\).

Finally near \(a_c\), dividing (6) by \(m\) and taking its analytic even extension shows \(r=r(a,m)\) is analytic in \(a,m^2\) near \((a_c,0)\). The implicit derivative in \(r\) is nonzero at the positive \(m_0\), since \(a\tanh(ar)-r\) crosses zero there with negative derivative. Thus \(G(a,m)=G(a,0)-c(a)m^2+O(m^4)\) locally. The monotonicity of \(H\) on the curve gives \(c(a)\ge1/2\); the derivative in \(a\) of \(G(a,0)\) at \(a_c\) is positive by the strict derivative of the explicit expression in (4). The unique minimizing branch tends to zero by the strict negativity away from zero at \(a_c\) and continuity. Solving (5) then gives \(m_a^2\sim \partial_aG(a_c,0)(a-a_c)/c(a_c)\).

## 6. Relation to previous results and scope

[Curie–Weiss propagation of chaos](https://arxiv.org/abs/2307.05335) gives macroscopic marginal TV limits against a specified product and mixtures in the broken-symmetry regime. [Mean-field variational approximation](https://proceedings.mlr.press/v75/jain18b/jain18b.pdf) concerns a free-energy criterion, and [Davies–Mazumdar–Pal–Rashtchian](https://proceedings.mlr.press/v167/davies22a.html) give bounds for TV between given Gaussian mixtures. Our criterion is the exact TV distance of an entire supplied law to the best arbitrary block product, with the additional explicit optimizer transition in this local two-tilt model. The assumptions limit (2) to fixed linear mode dimension, vanishing individual mode leverage and diffuse operator norm, and the given uniform moment regime. There is no inference task, no general low-temperature assertion, and no scheme or hardness conclusion.

The companion verifier checks rational sign coefficients and inequalities in (8), exact finite-sign mixture masses, as well as floating-point crossings, the optimizer scaling, and finite-sign convergence examples. The analytic proof gives the asymptotic and uniqueness conclusions independently of these spot checks.
