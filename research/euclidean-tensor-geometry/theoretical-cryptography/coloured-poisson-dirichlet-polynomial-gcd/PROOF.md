# A coloured Poisson–Dirichlet limit for large polynomial gcds

## 1. Statement and input

Use the profinite polynomial-gcd model and the notation of the companion *Geometric prime labels in the upper tail of random polynomial gcds*. Thus \(I_i=(f_{i1},\ldots,f_{is_i})\) for primitive finite lists of integral polynomials, \(w_i\) are positive integer weights, \(G_i=\prod_p p^{e_{pi}}\), \(e_{pi}=\min_jv_p(f_{ij}(x_p))\), and \(X=\prod_iG_i^{w_i}\). The \(x_p\) are independent Haar points. Assume the weighted product ideal is proper over \(\mathbb Q\). A projective strict SNC principalization has divisor orders \(N_{ij}\), with \(a_j\) its discrepancy, \(m_j=\sum_iw_iN_{ij}>0\), and \(\nu_j=a_j+1\). Write \(\alpha=\min_j a_j/m_j\), let \(J_*\) index the rational irreducible critical divisors \(a_j=\alpha m_j\), and put \(\delta=|J_*|\).

At good \(p\), a prime has critical label \(j\) if the lifted point reduces only to the \(j\)-th divisor, with transverse order one. Its exponent in \(X\) is then \(m_j\), and in \(G_i\) it is exactly \(N_{ij}\). All other positive-exponent primes are residual, with label \(*\); this includes all such primes at the finitely many bad places. Let \(C_j\) be label counts, and \(B\) the residual prime set.

A **block** is the full local contribution \(p^{k_p}\) with \(k_p=v_p(X)>0\). Its mass is \(k_p\log p/\log X\). On the event \(X>T>1\), these masses sum to 1. List the blocks in decreasing mass and retain their labels. For definiteness use a vector in \(\mathbb R^{\delta+1}\) for each mass, supported in its label coordinate, and pad the sequence with zero vectors. Convergence of this sequence uses the \(\ell^1\) norm, summing the absolute masses across coordinates and ranks.

**Theorem.** Given \(X>T\), the decreasing block masses converge in law to \(\mathrm{PD}(0,\delta)\), with independently sampled uniform labels among the \(\delta\) critical divisors, independent of their masses. There is no residual label in the limit. The size-biased ordering has the corresponding stick-breaking limit: if \(V_1,V_2,\ldots\) are independent \(\mathrm{Beta}(1,\delta)\), then its masses are \(V_i\prod_{h<i}(1-V_h)\), with the same independent labels. Both conclusions hold jointly with, and in the limit independently from, the centered Gaussian critical-count fluctuations, the exponential overshoot \(\log(X/T)\), and the tilted local profile and its residual prime set from the companion theorem. Independence concerns the block limit versus this joint collection; the local profile and its residual prime set are not asserted independent of one another.

Writing \(D_j\) for the limiting total mass of colour \(j\), \(D\) has the \(\mathrm{Dirichlet}(1,\dots,1)\) law, with the deterministic point \(D_1=1\) when \(\delta=1\). The normalized nonzero masses within each colour have independent \(\mathrm{PD}(0,1)\) laws, independent of \(D\). In particular,
\[
 \left(\frac{\log G_i}{\log X}\right)_i
    \xrightarrow{d}
 \left(\sum_{j\in J_*}\frac{N_{ij}}{m_j}D_j\right)_i.                   \tag{1}
\]
The support of this vector is the convex hull of the columns \( (N_{ij}/m_j)_i\). Ordinary distinct-prime log masses, without the block multiplicity, have the limit obtained by dividing each critical atom of colour \(j\) by \(m_j\) and reranking. In general that is not the same Poisson–Dirichlet law. Likewise repeating each prime \(k_p\) times as separate atoms is not the block model.

The analytic input is the companion's local integrals and Selberg–Delange asymptotic. We restate the specific input and show the required uniformity under deleting varying primes below. This is a conditional probability theorem for fixed polynomials, not a statement about factorization algorithms. Its integer-box interpretation is sequential (first box size to infinity at a fixed threshold), as in the companion.

## 2. Tail estimates with finitely many moving factors removed

For good \(p\), write \(B_{j,p}\) for the dimension-normalized count of points on the single open divisor stratum; it includes the factor \(1-p^{-1}\) from the transverse order. From the local mass formula,
\[
 q_{p,j}:=\Pr(\text{label }j)= B_{j,p}p^{-\nu_j},\qquad
 B_{j,p}=n_j(p)+O(p^{-1/2}),                                      \tag{2}
\]
where \(n_j(p)\) counts degree-one primes over \(p\) in the constant field of the critical divisor. In particular \(q_{p,j}p^{\alpha m_j}=B_{j,p}/p\). These are original Haar probabilities, before conditioning or tilting.

Recall the analytic structure of the companion. With marks \(u=(u_j)_j\) near 1 on the critical labels, put \(M_p(s,u)=\mathbb E[p^{s k_p}u_{\ell(p)}]\), using weight 1 at unlabelled and residual primes. For \(\Re s\le\alpha+\epsilon\), good-prime local factors satisfy \(M_p(s,u)=1+O(p^{-7/8})\), uniformly in imaginary part and bounded marks; its first terms have degrees \(\nu_j-m_js\), and all residual terms after tilting are \(O(p^{-1-\eta})\) for some \(\eta>0\). The Dirichlet transform of the full weighted probability is \(\zeta(z)^\beta G(z,u)\) with \(z=\alpha+1-s\), \(\beta=\sum_j u_j\), and \(G(1,u)=A(u)\). The analytic \(G\) is bounded by \(O((1+|\Im z|)^{1/2})\) in a fixed zero-free logarithmic region, and a nonnegative larger-real-mark sequence gives a coefficientwise admissible majorant. The tail constant is \(A(u)/(\alpha\Gamma(\beta))\), with relative \(O(1/\log T)\) at \(u\) near 1. This includes an absolute-error version allowing a fixed finite set \(P\) of local coordinates with bounded multiplier \(g(x_P)\): its coefficient becomes \(A_g(u)\), and \(A_g(\mathbf1)/A(\mathbf1)=\mathbb E_{\rm tilt}g\). The unmarked constant \(A(\mathbf1)\) is positive.

Let \(F\) be a set of at most \(k\) sufficiently large good primes, for fixed \(k\), disjoint from \(P\). Remove their random factors and also their prime marks; call the resulting variables \(X^{(F)},C^{(F)}\). The tail including \(g\) is uniformly
\[
 \mathbb E[g\,u^{C^{(F)}};X^{(F)}>U]
 = U^{-\alpha}(\log U)^{\beta-1}
       \frac{A_g(u)}{\alpha\,\Gamma(\beta)}
       \prod_{p\in F}M_p(\alpha,u)^{-1}
     + O\bigl(U^{-\alpha}(\log U)^{\Re\beta-2}\bigr).                \tag{3}
\]
To verify this uniformity, each deleted \(M_p(s,u)\) is bounded away from zero on the strip of use, uniformly for large good \(p\), and each inverse is \(1+O(p^{-7/8})\). Multiplying \(G_g(z,u)\) by at most \(k\) such inverses preserves a common domain and growth bound. For the Dirichlet coefficients of the reduced model at \(n\) coprime to all \(p\in F\), the original positive-mark coefficient is the reduced positive-mark coefficient times \(\prod_{p\in F}\Pr(k_p=0)\), by independence and unique factorization; outside that support the reduced coefficient vanishes. Since \(\Pr(k_p=0)=1-O(p^{-2})\), one uniform positive constant times the original admissible majorant suffices for all deletions. Apply the same general-sequence Selberg–Delange theorem and partial summation to obtain (3), with no assumptions about the individual deleted primes beyond the common cutoff. If a finite observable is inserted, use its bound and absolute-error asymptotic, not division by its possibly zero value. In particular (3) applies when \(F\) grows in location but not in cardinality.

## 3. The interior factorial measures

Let \(L_T=\log T\), \(\lambda_T=\log\log T\), \(S_T=\log X/L_T\), and
\[
 Z_T=((C_j-\lambda_T)/\sqrt{\lambda_T})_j .
\]
For \(k\) fixed consider the open simplex
\[
 \Delta_k^\circ=\{\mathbf t:t_i>0,\ S_k:=t_1+\cdots+t_k<1\}.
\]
If prime \(p_i\) has critical label \(j_i\), its block has \(T\)-normalized mass \(t_i=m_{j_i}\log p_i/L_T\). Fix a label tuple \(\mathbf j\), a continuous function \(f\) compactly supported in \(\Delta_k^\circ\), a finite local multiplier \(g(x_P)\) with \(|g|\le1\), a Gaussian test vector \(\xi\in\mathbb R^\delta\), and \(y\ge0\). We claim
\[
 \begin{split}
 &\mathbb E\left[
 g\,e^{i\langle\xi,Z_T\rangle}\,1_{\{\log(X/T)>y\}}
 \sum_{\substack{p_1,\ldots,p_k\ \mathrm{distinct}\\ \ell(p_i)=j_i}}
          f(t_1,\ldots,t_k)\ \middle|\ X>T\right]\\
 &\qquad\longrightarrow
  \mathbb E_{\rm tilt}g\, e^{-\|\xi\|^2/2}e^{-\alpha y}
          \int_{\Delta_k^\circ} f(\mathbf t)(1-S_k)^{\delta-1}
                        \prod_{i=1}^k\frac{dt_i}{t_i}.              \tag{4}
 \end{split}
\]
The support of \(f\) bounds each \(t_i\) away from zero and \(S_k\) away from 1. Therefore all \(p_i\) in the sum grow at least as \(T^{c}\) for a fixed \(c>0\); they are good and disjoint from \(P\) for large \(T\). Given their labels, removal of \(F=\{p_1,\ldots,p_k\}\) leaves an independent model and the correct remaining threshold is
\[
 U=Te^y\prod_i p_i^{-m_{j_i}}
        =e^yT^{1-S_k},
\]
which tends to infinity uniformly in these tuples. Put \(u_j=e^{i\xi_j/\sqrt{\lambda_T}}\). The corresponding summand on the left of (4), before multiplying by \(f\), is precisely
\[
 \frac{e^{-i\sqrt{\lambda_T}\sum_j\xi_j}
             \prod_i(q_{p_i,j_i}u_{j_i})}
             {\Pr(X>T)}
       \mathbb E[g\,u^{C^{(F)}};X^{(F)}>U].
\]
Apply (3). The tilt of (2) gives \(\prod_i B_{j_i,p_i}/p_i\). The deleted inverses and inserted \(u_{j_i}\)'s tend uniformly to 1. We have
\[
 \frac{(\log U)^{\beta-1}}{(\log T)^{\delta-1}}
    =(\log T)^{\beta-\delta}(1-S_k+y/L_T)^{\beta-1}.
\]
The centered first factor tends to \(e^{-\|\xi\|^2/2}\); the second tends uniformly to \((1-S_k)^{\delta-1}\). The remaining factor from the threshold ratio is \(e^{-\alpha y}\), and \(A_g(u)\Gamma(\delta)/(A(\mathbf1)\Gamma(\beta))\to\mathbb E_{\rm tilt}g\). The normalized \(O\)-term of (3) is \(O(1/\log T)\) times a bounded quantity and \(\prod_i B_{j_i,p_i}/p_i\): here \((\log T)^{\Re\beta-\delta}\) is bounded and \(1-S_k\) is bounded away from zero. These estimates also apply when \(A_g(\mathbf1)=0\).

By the number-field prime-ideal Mertens theorem,
\[
 \sum_{T^{a/m_j}<p\le T^{b/m_j}}\frac{B_{j,p}}p
           \longrightarrow \log(b/a)\quad(0<a<b<\infty).        \tag{5}
\]
Indeed the theorem first sums \(1/N\mathfrak p\) over all prime ideals; those of residue degree at least two contribute \(O(\sum_{p\ge T^{a/(m_j[K_j:\mathbb Q])}}p^{-2})=o(1)\), and the point-count error in (2) has summable tail. The differences of the \(\log\log\) main terms give (5), including cancellation of \(m_j\). Product measures on compact intervals now converge weakly to the products of \(dt_i/t_i\). Removing the coincidences \(p_i=p_h\) costs \(o(1)\), since the other one-dimensional sums are bounded and one factor on each coincidence is \(O(T^{-c})\); this holds also when the two prime ranges are different. The summed uniform error above tends to zero by the same bounded sums. Equation (4) follows.

## 4. From the interior formula to a mass partition

Given the local sample, pick blocks one at a time with probabilities proportional to their remaining masses, without replacement, adding only independent auxiliary randomness. Pad with zeros upon exhaustion. At \(T\)-normalization, the conditional probability that the first \(k\) blocks are a specified tuple of different sampled primes is
\[
 \prod_{i=1}^{k}\frac{t_i}{S_T-S_{i-1}},\qquad S_0=0.
\]
This selection may use residual blocks, but we first test only sequences with specified critical labels. On compact subsets of \(\Delta_k^\circ\), replacing \(S_T\) in the denominators by 1 changes the kernel by \(O(S_T-1)\) with uniform constant: \(S_T\ge1\) and all denominators stay bounded away from zero. The number of tuples in the compact support is \(O(S_T^k)\), since each mass is bounded below there. The scalar tail from the companion gives
\[
  \Pr(S_T>s\mid X>T)\ll T^{-\alpha(s-1)}s^{\delta-1}\qquad(s\ge1)
\]
with a common constant for large \(T\). Hence \(S_T\to1\) and \(\mathbb E[S_T^k(S_T-1)\mid X>T]\to0\), by integration against this bound. Thus (4), with the selection kernel at 1, gives the limiting joint density for any **particular** critical label sequence:
\[
                 \frac{(1-S_k)^{\delta-1}}{\prod_{i=1}^k(1-S_{i-1})}
                      \,dt_1\cdots dt_k
                   \quad\text{on }\Delta_k^\circ,                \tag{6}
\]
times \(\mathbb E_{\rm tilt}g\,e^{-\|\xi\|^2/2}e^{-\alpha y}\) for the auxiliary tests. There is no use of (3) at the boundary \(S_k=1\).

Make the triangular change \(v_i=t_i/(1-S_{i-1})\) to \((0,1)^k\). Its inverse has Jacobian \(\prod_i(1-S_{i-1})\), and \(1-S_k=\prod_i(1-v_i)\). Thus (6) has total mass \(\delta^{-k}\), with density \(\delta^{-k}\prod_i \delta(1-v_i)^{\delta-1}\) in the new coordinates. Summing over all critical label tuples gives mass 1. Consequently the compact interior tests capture the entire limiting probability: for a compact set with limiting total mass \(1-\varepsilon\), its complement has \(\limsup\) mass at most \(\varepsilon\) after continuous inside approximation. This excludes all boundary deficiencies, exhaustion and residual labels in the first \(k\) picks. It also upgrades bounded auxiliary tests by the same truncation. Changing from \(t_i\) to their actual normalization \(t_i/S_T\) changes fixed coordinates by \(o(1)\) in probability. We have proved the independent stick and colour description and its joint convergence for each finite \(k\).

For the full sequence, both the normalized prelimit vectors and the limit have total \(\ell^1\) mass 1. The limit has no loss: the expected remaining mass after \(k\) picks is \((\delta/(\delta+1))^k\). The prelimit remainder has the same limiting expectation for every fixed \(k\) by the finite-dimensional convergence and boundedness. Approximation by finite prefixes then yields \(\ell^1\) convergence in law; for example test bounded Lipschitz functions and bound the expectation of the tail norm. Sorting by total mass with retained colours is continuous in this metric at sequences with no positive ties: finitely many largest atoms can be locked by their positive distinct gaps, and the remaining norm is small. The limiting finite stick coordinates have continuous joint densities, hence positive ties do not occur almost surely. This gives the announced ranked law. The convergence is joint with Gaussian and overshoot by (4) and bounded-tail approximation, and with the full profinite profile by its compact product topology and the determining finite cylinders. For the residual set itself, truncate at fixed primes and then use the companion's vanishing conditional probability of any missing residual prime. These give the stated independence because the limiting tests in (4) factor against every finite prefix and cylinder, with the joint finite cylinder and residual event represented by a single local multiplier.

## 5. Component proportions and why block sizes matter

For convenience the law in (6) may be represented by a Poisson point process with per-colour intensity \(e^{-x}\,dx/x\) on \((0,\infty)\). Here is a verification. The sum of points in each colour has Laplace transform \((1+s)^{-1}\) by the Poisson exponential formula and \(\int_0^\infty(e^{-sx}-1)e^{-x}dx/x=-\log(1+s)\). The sums are independent; their total is gamma with shape \(\delta\) and rate 1. To identify normalized points, the Poisson factorial formula for \(k\) specified picks of absolute masses \(x_i\) and fixed colours leaves an independent remaining mass \(r\) with that gamma density. Weight the ordered selection by \(\prod_i x_i/(r+\sum_{h=i}^k x_h)\). With \(s=r+\sum_i x_i,\ t_i=x_i/s\) the Jacobian is \(s^k\), and the product density becomes
\[
     \frac{s^{\delta-1}e^{-s}}{\Gamma(\delta)}\,ds
        \frac{(1-S_k)^{\delta-1}}{\prod_i(1-S_{i-1})}\,d\mathbf t .
\]
This is (6), independent of the total. Applying the same argument to each independent colour process with shape 1 proves that its internal normalized masses have independent \(\mathrm{PD}(0,1)\) laws independent of all colour totals. Dividing the independent exponential totals by their sum gives the \(\mathrm{Dirichlet}(1,\dots,1)\) proportions.

From the \(\ell^1\) convergence, the residual total mass tends to zero in probability. In the original observations, \(e_{pi}\le k_p/w_i\) at any residual prime; at a critical label \(j\) it is exactly \(N_{ij}\). Summing proves (1), and the statement about support follows because the Dirichlet law has full support on its simplex and the map is linear. To pass to raw distinct-prime masses, first scale each colour coordinate by \(1/m_j\); the choice of bounded factor on the vanishing residual component does not matter. Rerank these positive magnitudes. Ties have probability zero after scaling because the finite-dimensional unscaled masses have densities and the finitely many factors are fixed. Alternatively for unlabelled ranked masses, rearrangement is continuous in \(\ell^1\) regardless of ties.

For a simple case in which the distinction is essential, let \(A,B\) be gcds of three and four disjoint coordinates, with weights 2 and 3, respectively, so \(X=A^2B^3\). The two blow-ups give \(a_j=m_j=2,3\), \(\alpha=1,\delta=2\). The limit of \((\log A/\log X,\log B/\log X)\) is \((D/2,(1-D)/3)\) for a uniform \(D\in[0,1]\). The sum of the raw distinct-prime log masses tends to the uniform distribution on \([1/3,1/2]\), not to 1. If one instead lists primes with multiplicities, the two largest entries are equal with probability tending to 1: the largest critical prime occurs at least twice, and with probability tending to 1 no residual prime is larger, by the vanishing residual mass and the positive limiting largest critical raw mass. That repeated-prime ranking cannot have the block limit, whose positive atoms have no ties.

Here \(X\) takes its values among powerful integers: the transformed weights \(b_n=n^{\alpha+1}\Pr(X=n)\) vanish at \(p\) for every prime, while at \(p^2,p^3\) their factors relative to the constant at 1 are \(p,p^2\). This is precisely the sort of model in which a hypothesis controlled only by the transformed prime weights at \(p\) would miss the macroscopic blocks.
