# Sharp log-Sobolev chains retain the exact entropy coefficient under small Euler steps

The contraction of a continuous-time Markov semigroup does not by itself give the exact contraction of a single discrete update. We prove one transfer for fixed finite reversible chains. If the Gross log-Sobolev constant is at its spectral upper bound, then every sufficiently small Euler step has KL contraction exactly equal to its squared leading nontrivial eigenvalue, relative to the fixed stationary reference. This also gives exact coefficients for all sufficiently **narrow** sampled Gaussian kernels on each cyclic group of order at least four, without pretending that the sampled kernels are a semigroup.

## 1. Statement

Let \(\Omega\) be a fixed finite set of at least two points and \(\pi\) a strictly positive probability on it. Let \(L\) be the nonnegative sign of an irreducible reversible generator:
\[
 (Lf)(x)=\sum_y c(x,y)(f(x)-f(y)),\qquad
 c(x,y)\ge0,\quad \pi(x)c(x,y)=\pi(y)c(y,x).
\]
Let \(\mathcal E(f,g)=\langle Lf,g\rangle_\pi\) and let \(\gamma>0\) be the smallest nonzero eigenvalue of \(L\). Write \(\mathrm{Ent}_\pi(F)=\mathbb E_\pi[F\log F]-\mathbb E_\pi F\log\mathbb E_\pi F\) for \(F\ge0\). Assume the Gross inequality with its largest possible constant:
\[
       \mathcal E(g,g)\ge \frac{\gamma}{2}\mathrm{Ent}_\pi(g^2)
       \qquad\text{for all real }g.
\tag{1}
\]
The normalization \(\gamma/2\) is checked by expanding \(g=1+\tau x\) in a \(\gamma\)-eigendirection.

**Theorem.** For some \(h_0>0\), for every \(0<h\le h_0\) the Markov step \(P_h=I-hL\) has
\[
 \eta_{\mathrm{KL}}(\pi,P_h)
   =\sup_{\substack{f\ge0,\ \mathbb E_\pi f=1\\ f\ne1}}
       \frac{\mathrm{Ent}_\pi(P_h f)}{\mathrm{Ent}_\pi(f)}
   =(1-h\gamma)^2.
\tag{2}
\]
The inequality is strict for each \(f\ne1\); the supremum is approached by perturbations of the constant density along the first eigenspace. Reversibility identifies the linear operator on densities with the one on functions. The threshold is for the fixed chain; no uniform claim over growing chains is made.

## 2. A uniform deficit for the continuous generator

For normalized \(f\), put \(D(f)=\mathrm{Ent}_\pi(f)\) and \(J(f)=\mathcal E(f,\log f)\). When \(f\) has a zero adjacent to a positive value, take \(J(f)=+\infty\); define a pair of two zeros to have zero contribution. For positive \(a,b\), set \(v=(a-b)/(a+b)\). Then
\[
  (a^2-b^2)(\log a^2-\log b^2)-4(a-b)^2
      =4(a-b)^2\left(\frac{\operatorname{arctanh}v}{v}-1\right)
      \ge \frac{4(a-b)^4}{3(a+b)^2},
\tag{3}
\]
with the equal-value case by continuity. The series for \(\operatorname{arctanh}\) proves the inequality. Use \(a=\sqrt{f(x)}\), \(b=\sqrt{f(y)}\). Put \(M=\pi_{\min}^{-1}\). The scalar lower bound is at least \((f(x)-f(y))^4/(48M^3)\) because \(f(x)-f(y)=(a-b)(a+b)\) and \(a+b\le2\sqrt M\). Summing with the ordered reversible edge weights \(\pi(x)c(x,y)/2\) and using Cauchy–Schwarz shows \(J(f)-4\mathcal E(\sqrt f,\sqrt f)\ge\mathcal E(f,f)^2/(48M^3 W)\), where \(W=\sum_{x\ne y}\pi(x)c(x,y)/2>0\). By (1) and the spectral gap this yields
\[
       J(f)-2\gamma D(f)\ \ge\ c_0\|f-1\|_{2,\pi}^4
\tag{4}
\]
for all normalized \(f\), with a fixed \(c_0>0\). Boundary cases follow by the stated convention; irreducibility implies some edge crosses from the support to its complement if there are zeros.

In particular the cubic moments of the first eigenspace are zero. For a real \(x\) with \(Lx=\gamma x\), \(\mathbb E_\pi x=0\), expand at \(f=1+\tau x\). The cubic term of \(J(f)-2\gamma D(f)\) is \(-\gamma\tau^3\mathbb E_\pi x^3/6\); the quadratic terms cancel. Since either sign of small \(\tau\) is allowed, (4) forces \(\mathbb E_\pi x^3=0\).

Write \(u=f-1=x+y\), with \(x\) in the first eigenspace and \(y\) in its orthogonal complement in the mean-zero space. Below, all norms are in \(L^2(\pi)\), and constants are fixed-chain constants. Near the constant density we strengthen (4) to
\[
       J(f)-2\gamma D(f)\ \ge\ c_1(\|x\|^4+\|y\|^2).
\tag{5}
\]
Indeed, Taylor expansion gives quadratic term \(\langle (L-\gamma)u,u\rangle_\pi\), which is at least \(g\|y\|^2\) for the fixed gap \(g>0\) to the other nonconstant eigenvalues (omit the \(y\) part when absent). The pure \(x\) term of the cubic polynomial vanishes. Mixed cubic terms are bounded by \(C(\|x\|^2\|y\|+\|x\|\|y\|^2+\|y\|^3)\), and the remainder is \(O(\|u\|^4)\); this uses only finite-dimensional norm equivalence. For small \(\|u\|\), Young's inequality therefore gives a second bound \(g\|y\|^2/2-C'\|x\|^4\), after possibly decreasing the neighborhood. A suitably small positive convex combination of this bound with (4) gives (5).

## 3. The single-step comparison

For small \(\|u\|\), Taylor's formula in the step size, with an integral remainder, yields the exact identity
\[
\begin{split}
 (1-h\gamma)^2D(f)-D(f-hLu)
  ={}& h[J(f)-2\gamma D(f)]\\
 &+h^2\left[\gamma^2D(f)-
         \int_0^1(1-s)\mathbb E_\pi
                   \frac{(Lu)^2}{1+u-shLu}\,ds\right].
\end{split}
\tag{6}
\]
Choose the neighborhood so the denominator is at least \(1/2\), uniformly for all sufficiently small \(h\). The bracket in (6) is bounded in absolute value by \(C(\|x\|^4+\|y\|^2)\), uniformly in \(h\). To check this, its quadratic part is \(\frac12(\gamma^2\|u\|^2-\|Lu\|^2)\), supported on \(y\). Expand \((1+u-shLu)^{-1}=1-(u-shLu)+O(\|u\|^2)\) pointwise in the fixed finite space. The pure \(x\) cubic terms are multiples of \(\mathbb E_\pi x^3=0\), since \(Lx=\gamma x\). Each remaining cubic has a \(y\) factor, with the mixed bound used above. The quartic remainders have size \(O(\|u\|^4)\). These facts prove the bracket estimate. Equations (5) and (6) imply the desired strict inequality near 1 for all sufficiently small \(h>0\).

For the other densities, compactness works without any positive lower bound on \(f\). The Markov steps are valid for \(0<h\le h_1\) with \(h_1\) fixed small enough. Define
\[
     Q_h(f)=\frac{D(f)-D(f-hLf)}{h}-2\gamma D(f).
\]
This is continuous in \(f\) at every fixed \(h>0\), including the boundary. As \(h\downarrow0\) it is nondecreasing by convexity of \(D(f-hLf)\) in \(h\); its limit is \(J(f)-2\gamma D(f)\), possibly \(+\infty\). At a boundary point the divergent derivative comes from any zero coordinate receiving positive mass in the step. On the compact set away from 1 the latter limit is bounded below by a positive constant by (4). Each point has a neighborhood on which \(Q_h\) is positive for one fixed step. Take a finite cover and the smallest step, then use monotonicity for all smaller steps. The gap in (6) divided by \(h\), equivalently \(Q_h(f)+h\gamma^2D(f)\), is strictly positive there as well. This proves the global inequality. The matching supremum follows by taking \(f=1+\tau x\) with \(\tau\to0\) in the first eigenspace. This proof does not interchange the \(\tau\) and \(h\) limits without first proving the uniform near-constant estimate.

## 4. Sampled cyclic Gaussians at narrow width

On \(C_q=\mathbb Z/q\), \(q\ge4\), let \(S\) be translation by \(1\) and take \(L=I-(S+S^{-1})/2\). Write \(\gamma_q=1-\cos(2\pi/q)\). [Frank–Ivanisvili, *The sharp log Sobolev inequality on finite cycles*](https://arxiv.org/abs/2605.29035) prove exactly (1) for this generator and uniform \(\pi\). Consider the integer-Gaussian residue kernel with normalized Fourier coefficients
\[
 \widehat p_{t,q}(k)
 =\frac{\sum_{\ell\in\mathbb Z}e^{-t(k+q\ell)^2}}
        {\sum_{\ell\in\mathbb Z}e^{-tq^2\ell^2}}.
\]
Here \(t>0\); the underlying integer law has mass proportional to \(e^{-\pi j^2/s^2}\) with \(t=\pi s^2/q^2\). By Poisson summation and Jacobi's triple product, putting \(r=e^{-\pi^2/(tq^2)}\) gives the exact factorization
\[
 \widehat p_{t,q}(k)=
 \prod_{j\ge1}\frac{1+2r^{2j-1}\cos(2\pi k/q)+r^{4j-2}}{(1+r^{2j-1})^2}
 =
 \prod_{j\ge1}\left[1-\beta_j(1-\cos(2\pi k/q))\right],
 \qquad \beta_j=\frac{2r^{2j-1}}{(1+r^{2j-1})^2}.
\tag{7}
\]
Indeed Poisson rewrites the normalized coset sum as a normalized theta series with nome \(r\) and argument \(2\pi k/q\) in its Fourier phases; the argument-independent factors in the product cancel. Each factor is the Euler step \(I-\beta_j L\), with \(0<\beta_j\le1/2\) and \(\sum_j\beta_j<\infty\). For every fixed \(q\), \(t\downarrow0\) makes all \(\beta_j\) small uniformly, since \(\beta_j\le2r\). The theorem and composition of contraction bounds then give
\[
      \eta_{\rm KL}(U_q,p_{t,q})=\bigl|\widehat p_{t,q}(1)\bigr|^2
      \quad\text{for }0<t\le t_{\rm narrow}(q)
\tag{8}
\]
with some \(t_{\rm narrow}(q)>0\). To justify the infinite product, apply the bound to every finite product, pass to the limit in the finite-dimensional probability simplex and entropy, then test a perturbation at frequency 1 for the lower bound. The Fourier factorization uses the same first eigenspace for every factor; no common-eigenvector issue is hidden in the lower bound.

The [independent broad-width argument](https://github.com/mxym/math/blob/52c0081ce7133ba6dc994ed3425f02c3bc5c8fa9/research/euclidean-tensor-geometry/theoretical-cryptography/dominant-fourier-entropy-contraction.md) proves the same coefficient for \(t\ge t_{\rm broad}\) uniformly in \(q\ge4\), by a different mechanism. This note fills the opposite end, for each fixed \(q\). It does not close intermediate widths; in particular (7) alone gives no reason to assume spectral sharpness of large individual steps. The binary kernel has exactness at all widths by the even-power entropy series, and the ternary counterexample and its Potts attribution are as in the broad-width note.

## 5. Prior scope

[Caputo–Chen–Gu–Polyanskiy, *Entropy Contractions in Markov Chains: Half-Step, Full-Step and Continuous-Time*](https://arxiv.org/abs/2409.07689), especially §1.3 and Tables 1–2, distinguish the continuous and discrete coefficients and give structural comparisons, including cases where general reverse comparisons fail. Here the premise is not merely a nonzero log-Sobolev rate, but equality of the Gross constant with the spectral upper bound; the conclusion is an exact equality for sufficiently small Euler steps of a fixed generator. The finite-cycle result used above is Dirichlet-form log-Sobolev, not a statement about the sampled Gaussian discrete kernel. The classical theta identity is [NIST DLMF §20.5](https://dlmf.nist.gov/20.5.E3). The contribution is the uniform perturbation transfer (especially the quartic/orthogonal deficit and boundary compactness), and its application to the sampled Gaussian family through the Euler factorization.

Only a fixed stationary reference is compared. No arbitrary-reference contraction, all-width cyclic result, sampler, secret-bearing model, or protocol implication is asserted.
