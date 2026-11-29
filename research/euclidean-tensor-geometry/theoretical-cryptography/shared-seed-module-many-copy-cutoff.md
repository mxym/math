# A many-copy Gumbel cutoff for shared-seed hashing of finite modules

**Scope.** This compares fully specified classical forward distributions. A public random linear map is applied to many independent input blocks. The result is about total variation, not secrecy assumptions, inversion, or a specific protocol.

Let \(R\) be a fixed finite ring and \(M\) a nontrivial finite left \(R\)-module. Let \((X,Y)\) be a fixed probability law with \(X\in M\) and \(Y\) classical on a finite alphabet. Each input block is \(m\) iid copies of this pair; there are \(B=B_m\) independent blocks. Draw one independent uniform matrix \(A\in R^{n\times m}\) and apply it to the \(X\)-vector in every block. Given \(A\), write \(P_A\) for the law of one output block together with its visible \(Y\)-vector; write \(Q=U_{M^n}\otimes P_Y^{\otimes m}\) for the benchmark. We study the entire conditional distance
\[
          D_A=d_{\rm TV}(P_A^{\otimes B},Q^{\otimes B}).
\]
All logs are natural.

For each proper submodule \(J\lneq M\), define one-site quantities
\[
 \ell_J=\log|M/J|,\qquad
 V_J=\frac{-\log\Pr(X+J\mid Y)}{\ell_J},\qquad
 \mu_J=\mathbb E V_J,\quad \sigma_J^2=\operatorname{Var}V_J .
\]
The logarithm is of the conditional mass at the realized pair, so it is finite and bounded. Set
\[
 \mu_*=\min_J\mu_J,\qquad
 \sigma_*^2=\max_{J:\mu_J=\mu_*}\sigma_J^2,
\]
and assume \(\sigma_*^2>0\). Among submodules with mean \(\mu_*\) and variance \(\sigma_*^2\), identify \(J,K\) if \(V_J=V_K\) almost surely on the same one-site pair. Let \(\mathcal C\) contain one representative of each class, and \(r=|\mathcal C|\). The other quotients, including active quotients with smaller variance, do not enter the leading extreme tail.

**Theorem.** Suppose \(B_m\to\infty\) and \(\log B_m=o(m)\). For \(J\in\mathcal C\) put \(\psi_J(u)=\log\mathbb E e^{u V_J}\). For a real \(v\) in the window just below \(m\mu_*\), let \(\theta_J(v)>0\) be given by \(\psi'_J(-\theta_J(v))=v/m\), and write
\[
 I_J(v/m)=-\theta_J(v)\,v/m-\psi_J(-\theta_J(v)),\qquad
 T_m(v)=\sum_{J\in\mathcal C}
 \frac{e^{-m I_J(v/m)}}{\theta_J(v)\sqrt{2\pi m\psi_J''(-\theta_J(v))}}.
\]
There is a unique \(v_m\) near \(m\mu_*-\sigma_*\sqrt{2m\log B_m}\) with \(B_mT_m(v_m)=1\), in the precise sense of §3. Set \(\theta_m^*=(m\mu_*-v_m)/(m\sigma_*^2)\). If the integer output height is
\[
             n=v_m-\frac{z}{\theta_m^*}+O(1),
                         \qquad z\in\mathbb R\ \text{fixed},
\]
then
\[
         D_A\ \longrightarrow\ 1-\exp(-e^{-z})
               \quad\text{in \(L^1\) over the public matrix}.         \tag{1}
\]
The average joint distance, including the public matrix itself, and the infimum over deterministic linear maps both have the same limit.

If in addition \(\log B_m=o(m^{1/3})\), one may instead use
\[
 n=m\mu_*-\sigma_*\sqrt m\,(u_{B_m}+z/u_{B_m})+O(1),\qquad
                       B_m\Phi(-u_{B_m})=1 .
\]
The limit is then \(1-\exp(-r e^{-z})\). Without this smaller growth condition, higher cumulants of the tied quotients can matter, and the sum \(T_m\), not a multiple of a Gaussian tail, calibrates the window. These statements are for fixed \(R,M,P_{X,Y}\) and classical side information; they do not treat exponentially many blocks or varying alphabets.

## 1. A finite block bound retaining heavy mass and light collisions

First let the block law \(P_{X^m,Y^m}\) be arbitrary. A projected word \(w\in(M/J)^m\) is heavy at side word \(y\) if its conditional mass \(p_{J,y}(w)\) is at least \(q_J^{-n}\), where \(q_J=|M/J|\). Define
\[
 \begin{split}
 p&=\Pr\{\text{at least one projected input word is heavy at its side word}\},\\
 b_J&=\mathbb E_{Y^m}\left[q_J^{-n}\#\{w:p_{J,Y^m}(w)\ge q_J^{-n}\}\right],\\
 c_J&=\mathbb E_{Y^m}\left[q_J^n\sum_{w:\,p_{J,Y^m}(w)<q_J^{-n}}
                                      p_{J,Y^m}(w)^2\right],\\
 a&=1-(1-p)^B .
 \end{split}
\]
Then
\[
       D_A\ge a-B\sum_J b_J\quad\text{for every fixed \(A\)},\qquad
       \mathbb E_A|D_A-a|\le B\sum_J b_J+\sqrt{B\sum_J c_J}.            \tag{2}
\]
A positive part can be used in the first bound, and no assumption of independent projections is made.

For the lower bound, for each side word \(y\) and quotient \(J\), map its heavy projected words to \((M/J)^n\) with the same matrix acting on the quotient. Test for seeing one of these projected images in any output block, in at least one quotient. Whenever some true input block is heavy the test succeeds; independent blocks give success probability at least \(a\). The test under the benchmark has probability at most \(B\sum b_J\) because a uniform output gives a uniform quotient vector and a set of images has at most the size of its preimage list. The argument conditions on each fixed public \(A\).

For the upper bound, keep a light input (light in **all** quotients) unchanged. Independently replace the output on a heavy input by a uniform \(M^n\) vector, keeping its original side word \(y\). Denote the resulting one-block joint law by \(P'_A\); conditional on side word \(y\) it equals \((A L_y)+p_y U_{M^n}\), with \(L_y\) the unnormalized light restriction of the input and \(p_y\) the removed conditional mass. This replacement gives a coupling of the \(B\)-block laws with mismatch probability at most \(a\). It is important to retain the side word also on replacement: conditioning on being light would otherwise alter its law.

For \(v\in M^m\), the linear span \(J(v)=\sum_i Rv_i\) is the additive image of one uniform row applied to \(v\); each fiber has equal size. Thus \(\Pr_A(Av=0)=|J(v)|^{-n}\). The conditional chi-square divergence of the repaired law to the uniform vector, averaged over \(A\), is
\[
 \begin{aligned}
 \mathbb E_A\chi^2((A L_y)+p_y U_{M^n},U_{M^n})
 &=\sum_{x,x'} L_y(x)L_y(x')
      \left(\bigl(|M|/|J(x-x')|\bigr)^n-1\right)\\
 &\le \sum_{J\lneq M}q_J^n\sum_w L_{J,y}(w)^2 .
 \end{aligned}
\]
Here the divergence of a probability \(p'\) from \(u\) is \(\sum_z(p'(z)-u(z))^2/u(z)\). In expanding it the uniform replacement leaves exactly the centered light mass, so no normalization factor \(1/(1-p_y)\) is needed. In the inequality group pairs by exact \(J(x-x')\), drop \(-1\), and enlarge to pairs in a common \(J\)-quotient fiber. Every \(L_{J,y}(w)\le p_{J,y}(w)\) and it vanishes at heavy projected words. Averaging side words gives \(\mathbb E_A\chi^2(P'_A,Q)\le\sum c_J\).

For squared Hellinger distance \(h^2(P,Q)=1-\sum\sqrt{PQ}\), we have \(2h^2\le\chi^2\), \(d_{\rm TV}\le\sqrt{2h^2}\), and \(h^2\) on \(B\) independent copies is at most \(B h^2\) on one. Hence \(D_A\le a+\sqrt{B\chi^2(P'_A,Q)}\). Jensen and the pointwise lower bound prove (2). This bound compares a true product with uniform conditionally on one map, rather than substituting \(B\) independent maps.

## 2. The saddlepoint tail and the two boundary budgets

Now take the stated iid source, and let \(S_J=\sum_{i=1}^m V_{J,i}\) be normalized information for one block and one quotient. The definitions in §1 are
\[
 b_J=\mathbb E[e^{\ell_J(S_J-n)}1_{\{S_J\le n\}}],
 \qquad
 c_J=\mathbb E[e^{-\ell_J(S_J-n)}1_{\{S_J>n\}}],
 \qquad
 p=\Pr\{\min_J(S_J-n)\le0\}.                                          \tag{3}
\]
For instance, the factor \(e^{\ell_J(S_J-n)}\) cancels the conditional mass of a projected word in the heavy count. This is a raw calculation with the original conditional distribution.

We record a tail calculation valid for any bounded nonconstant real variable \(V\) with log-mgf \(\psi\). Let \(S\) be its iid sum of length \(m\), take a level \(u\) with \(u/m=\psi'(-\theta)\), \(\theta\to0^+\), \(\theta\sqrt m\to\infty\), set \(\sigma_\theta^2=\psi''(-\theta)\), and write \(I=-\theta u/m-\psi(-\theta)\). Then
\[
 \Pr(S\le u)=(1+o(1))
       \frac{e^{-m I}}{\theta\sqrt{2\pi m\sigma_\theta^2}},             \tag{4}
\]
and both weighted expectations in (3), at level \(u\) and any fixed \(\ell>0\), are \(O_\ell(e^{-mI}/\sqrt m)\). In particular, they are smaller than the tail by a factor \(O_\ell(\theta)\). There is no need to remove a window of width \(\log B\) from either side of the cutoff.

For clarity, tilt each site by \(\exp(-\theta V-\psi(-\theta))\) to give tilted mean \(u/m\). Writing \(T=(S-u)/(\sigma_\theta\sqrt m)\) in the tilted law, the original tail is \(e^{-m I}\mathbb E_\theta[e^{dT}1_{\{T\le0\}}]\) with \(d=\theta\sigma_\theta\sqrt m\). Berry–Esseen gives Kolmogorov error \(O(m^{-1/2})\) uniformly for small \(\theta\), from bounded third moments and variance bounded below. The expectation error is at most a constant times this: the function with its jump at 0 has uniformly bounded total variation. Under a standard normal the expectation is \((1+o(1))/(d\sqrt{2\pi})\) as \(d\to\infty\), by changing variable \(y=-dT\) in the integral. The relative Berry–Esseen error is \(O(\theta)\), proving (4). For the left and right weighted budgets the exponent slopes become \(\theta+\ell\) and \(\ell-\theta\), respectively, inside this tilted integral. Both are bounded below, giving a normal integral \(O(m^{-1/2})\) and the same Berry–Esseen bound. This derivation handles lattice-valued information and arbitrary real levels without a local central limit assumption.

## 3. Which projected tails count in the limit

Put \(b_m=\log B_m\), \(d_m=\sigma_*\sqrt{2mb_m}\). Consider \(n=m\mu_*-d_m(1+o(1))\), including levels chosen below. For an inactive mean \(\mu_J>\mu_*\), fixed small \(\gamma>0\) makes
\(\mathbb E e^{-\gamma(S_J-n)}\le e^{-c m}\) for all large \(m\), by the positive mean gap and mgf expansion. This upper bounds \(\Pr(S_J\le n)\) and both expectations (3) if \(\gamma<\ell_J\). With the same mean \(\mu_*\) but smaller positive variance \(\sigma_J^2<\sigma_*^2\), choose \(\gamma=(m\mu_*-n)/(m\sigma_J^2)\to0\). The same Chernoff bound is
\(\exp[-(\sigma_*^2/\sigma_J^2+o(1))b_m]\), by expanding the log-mgf to order two; the cubic term is \(o(b_m)\) because \(b_m=o(m)\). Thus these terms are \(o(B_m^{-1})\). If the variance is zero at the active mean, heaviness is impossible and \(c_J=e^{-\ell_J(m\mu_*-n)}=o(B_m^{-1})\) since \(d_m/b_m\to\infty\).

For \(J,K\in\mathcal C\) distinct, their equal variance and mean, together with \(V_J\ne V_K\) with positive probability, give correlation \(\rho<1\). The intersection of their two heavy events implies \((S_J+S_K)/2\le n\), and this sum has per-site variance \(\sigma_*^2(1+\rho)/2<\sigma_*^2\). Apply the preceding smaller-variance Chernoff bound (or zero variance case) to get \(o(B_m^{-1})\). Perfect correlations were deliberately combined: identical normalized scores give identical heavy events at every \(n\), not just asymptotically. Thus for such \(n\),
\[
                p=\sum_{J\in\mathcal C}\Pr(S_J\le n)+o(B_m^{-1}).     \tag{5}
\]
This argument uses the pair's genuine joint law, not a fictitious product of quotient distributions.

For each fixed sufficiently small \(\epsilon>0\), bracket \(v_m\) by \(m\mu_*-(1\pm\epsilon)d_m\). At the lower endpoint \(B_m T_m\to0\), and at the upper it tends to infinity: the centered log-mgf Taylor expansion gives \(mI_J(v/m)=(1\pm\epsilon)^2 b_m(1+o(1))\), and the logarithm of the prefactor is \(O(\log b_m)=o(b_m)\). Each summand in \(T_m(v)\) is strictly increasing in this window for all large \(m\). Indeed the log derivative of its exponential in \(v\) is \(\theta_J(v)\), and the log derivative of the inverse prefactor is \(O((m\theta_J(v))^{-1})+O(m^{-1})=o(\theta_J(v))\). Here \(\theta_J'(v)=-1/(m\psi_J''(-\theta_J(v)))\) and all tilted derivatives are uniformly bounded. This proves existence, uniqueness there and \(m\mu_*-v_m\sim d_m\).

Throughout a displacement of order \(1/\theta_m^*\) about \(v_m\), \(\theta_J(v)/\theta_m^*\to1\) uniformly over representatives, because \(m(\theta_m^*)^2\) is of order \(b_m\to\infty\). Thus at \(n=v_m-z/\theta_m^*+O(1)\) each summand of \(T_m(n)\) is \(e^{-z+o(1)}\) times its value at \(v_m\), by the log derivative. Integer rounding makes an \(o(1)\) difference in the log factor. Formula (4) and the definition of \(v_m\) give
\[
       B_m\sum_{J\in\mathcal C}\Pr(S_J\le n)\to e^{-z}.
\]
All weighted budgets for representatives (and other members of each identical-score class, with their own fixed \(\ell_J\)) are \(O(\theta_J(n))\) times these tails by §2. Together with the inactive and smaller-variance cases, (5) gives \(B_m p\to e^{-z}\), \(B_m\sum(b_J+c_J)\to0\). Formula (2) proves (1). The exact average joint distance is \(\mathbb E_A D_A\) since the benchmark shares the marginal of \(A\); the deterministic infimum is squeezed by the pointwise lower and that average.

In the smaller window \(b_m=o(m^{1/3})\), Taylor expansion in (4) gives the Gaussian relative tail uniformly at \(n=m\mu_*-\sigma_*\sqrt m(u_{B_m}+z/u_{B_m})+O(1)\), because the cubic-exponent error is \(O(b_m^{3/2}/\sqrt m)=o(1)\). The normal tail ratio at these levels tends to \(e^{-z}\) (or directly apply the normal form of (4)). Then each representative contributes \(e^{-z}\) after multiplying by \(B_m\), and (5) gives the stated factor \(r\).

For example, take the regular module of \(\mathbb F_2\times\mathbb F_2\) with two independent copies of the same nonuniform nondegenerate bit. The two coordinate quotients have the same normalized mean and the largest variance. The full quotient ties the mean but has half the normalized variance, so \(r=2\) with independent one-site scores. In contrast, let \(Y\) be a nondegenerate bit, with both coordinates fixed for \(Y=0\) and independent uniform bits for \(Y=1\). All three normalized scores are then the same random variable \(Y\), including for the full quotient. There is nonzero dispersion but \(r=1\). The distinction persists no matter how the common public matrix is shared.

A tied-variance example where a higher cumulant really changes the answer uses the regular module of \(\mathbb F_8\times\mathbb F_8\). Let \(Y\) give two independent support-size indices \(i_+,i_-\in\{0,1,2,3\}\), and conditional on them let the two coordinates be independent uniform on predetermined sets of sizes \(2^{i_+},2^{i_-}\) respectively. Their index laws are \( (1/4,1/4,1/4,1/4)\pm\epsilon(-1,3,-3,1)\) for \(0<\epsilon<1/12\). The normalized quotient scores are \(V_\pm=i_\pm/3\), with identical mean and variance but opposite nonzero third centered moments: the finite difference annihilates degrees 0, 1, 2, and its value on \((i/3)^3\) is \(2/9\). The full normalized quotient is the average of the two scores and has smaller variance. For a small downward displacement \(h\) in the mean, the Legendre expansion is
\[
 I_J(\mu_*-h)=h^2/(2\sigma_*^2)+\kappa_{3,J}h^3/(6\sigma_*^6)+O(h^4),
\]
obtained by inverting \(\psi'_J(-\theta)=\mu_*-h\) through second order. If \(m^{1/3}\ll\log B_m\ll m\), the two leading variance terms agree, while \(m h^3\to\infty\) at the calibrated height and \(h\to0\). Their relative prefactors tend to 1, so the negative-skew quotient takes asymptotically all of the saddlepoint sum, unlike the two-class normal window.

## Prior work and replay

- [Chung–Mitzenmacher–Vadhan, §4](https://theoryofcomputing.org/articles/v009a030/) already treats reusing a hash for block sources, including the scaling of collision-entropy sufficient and worst-case necessary bounds with the number of blocks. Reusing one seed and tensorizing a light-part guarantee are not new. The present profile fixes an iid information distribution; at the exact many-copy boundary the heavy union drives the answer while the two light boundary budgets are suppressed by the vanishing tilt. The fixed-law Gumbel cutoff, quenched in the public seed, is not a worst-case entropy statement.
- [Hayashi's information-spectrum intrinsic randomness](https://arxiv.org/abs/cs/0503089) concerns single-block second-order limits. The repository's [module information-spectrum note](module-information-spectrum.md) derives one-block multi-quotient collision/union tools and its fixed-error second-order window; the grouping step of §1 is that same finite-module identity. The new window here is the extreme iid tail needed for arbitrarily many subexponential repetitions, including its variance selection, exact tie classes, and full saddlepoint calibration. The tail evaluation uses the classical Berry–Esseen theorem after a small Cramér tilt; no novel scalar large-deviation theorem is claimed.
- The adjacent standard-library checker uses exact finite probabilities to verify shared-seed budget and compatibility identities, and numerical scalar tilts to check shoulder orders. It does not substitute for the asymptotic proof.
