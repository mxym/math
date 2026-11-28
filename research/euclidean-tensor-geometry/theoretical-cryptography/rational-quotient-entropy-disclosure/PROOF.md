# Bit-efficient rational channels for many quotient-entropy caps

The companion exact theorem concerns pointwise posterior Shannon-entropy caps on a finite lattice of deterministic labels. Exact optimizing channels need not have rational coordinates. Here a guarded mass-transfer construction gives pointwise **exact feasibility**, with additive error only in the information cost. Its rational computation takes time polynomial in the requested number of precision bits, not in the reciprocal of the error.

## 1. Model and theorem

The input is a finite nonempty alphabet \(S\), a finite explicitly listed lattice \(\mathcal L\) with least element \(0\), label tables \(\pi_V\) on \(S\), and a rational nonnegative rank function \(r\). We assume label \(0\) distinguishes all letters, \(\pi_W\) is a function of \(\pi_V\) whenever \(V\le W\), and the joint label \((\pi_V,\pi_W)\) is equivalent to \(\pi_{V\land W}\). The rank is submodular, strictly increasing on strict comparable pairs, and \(r(0)=0\). The partial order or lattice operation tables can be supplied explicitly, since the missing ones can be filled in polynomial time by finite comparisons. These structural assumptions can themselves be checked in polynomial time with explicit tables. The input also gives a rational source law \(p\), a list of rational nonnegative levels \(\lambda_1>\ldots>\lambda_k\), and a precision parameter \(b\ge1\) with \(\epsilon=2^{-b}\). All logarithms are natural.

For a probability law \(q\), let
\[
a_{t,V}(q)=H((\pi_V)_*q)+t\,r(V),\qquad
F_t(q)=\min_{V\in\mathcal L}a_{t,V}(q),\qquad
\Phi_t(q)=H(q)-F_t(q).
\]
The value \(\Phi_t(p)\) is the exact unrestricted minimum information required to meet all the level-\(t\) caps, by the companion theorem. For the lower bound, it already follows from
\[
 I(X;B)\ge I(X;B\mid \pi_V X)
 =H(X\mid\pi_V X)-H(X\mid B,\pi_V X).
\]

**Theorem.** At each stage the algorithm takes the current rational posterior and outputs a rational list of at most \(|S|\) positive-weight next posteriors, forming a mixture with that current posterior as exact mean. Starting at \(p\), the resulting finite successive channel has transcript \(B_j\) through stage \(j\) and satisfies, for each reached posterior \(q\) there and every lattice index \(V\),
\[
 H_q(X\mid\pi_V X)\le \lambda_j r(V).
\]
For every \(j\),
\[
 \Phi_{\lambda_j}(p)\le I(X;B_j)\le \Phi_{\lambda_j}(p)+\epsilon .
\]
The time for one stage on any reachable path, all encountered bit lengths, and the time to follow any whole path are bounded by a polynomial in the full listed input bit length and \(b\). The list for one stage and conditional channel probabilities from that stage are explicit rationals. For many stages this is a succinct adaptive description; it does not require enumerating the potentially exponential full transcript tree. For a single stage the whole channel is explicit. If desired, drawing a child at any local stage conditionally on a letter of positive posterior probability takes expected polynomial time using fair bits.

The algorithm needs no exact comparisons of entropies or evaluation of transcendental expressions to infinite precision. Its rational thresholds and endpoints have bounded bit lengths. The exact feasibility assertion does not mean that the information cost, a real number, is evaluated exactly.

## 2. Guarding the entropy faces

If the lattice is just the bottom, use the trivial channel, at every level. If a level is zero, it is last and is handled by the top-label coupling in Section 4. It imposes no anchor conditions at earlier stages. In the rest of the proof, use the \(m\) positive levels and \(L=|\mathcal L|\ge2\); if \(m=0\), there is nothing further to do. Let \(r_{\min}\) be the least positive rank and \(r_{\max}\) the largest rank. Let \(\kappa>0\) be the least rank difference on strict comparable pairs. Choose rationals
\[
s=\min\!\left\{\tfrac12,\frac{\epsilon}{8(1+\lambda_1 r_{\max})}\right\},
\qquad t_j=(1-s)\lambda_j.
\]
If \(m\ge2\), set \(\Delta=\min_{j<m}(t_j-t_{j+1})\); later comparisons involving \(\Delta\) can be omitted if \(m=1\). Choose a positive dyadic \(\delta\) no greater than any of
\[
 \frac1{64},\quad \frac{\epsilon}{128(L+1)},\quad
 \frac{s\lambda_m r_{\min}}{32(L+1)},\quad \frac{\kappa\Delta}{64}
\]
where the last term is omitted for one level. One can choose it within a factor two of the least bound. These quantities are rational, so the number of precision bits \(\log_2(1/\delta)\) is polynomially bounded. Put \(\eta=\delta/8\).

Use one fixed deterministic routine to approximate each \(a_{t_j,V}(q)\) with absolute error at most \(\eta\). Its result depends only on the exact projected law at \(\pi_V\) and the rational number \(t_jr(V)\), not on other coordinates of \(q\) or a redundant representation of its projected law. This is achieved using reduced rationals. For example to evaluate \(\log x\) for a positive rational \(x\), scale by an integral power of 2 to \(y\in[1,2)\) and use
\[
 \log y=2\sum_{h\ge0}\frac{1}{2h+1}
                    \left(\frac{y-1}{y+1}\right)^{2h+1}.
\]
The analogous series gives \(\log2\), with ratio bounded by \(1/9\) in both cases. The exponent of 2 used in scaling is bounded by the input bit lengths. This gives a rational enclosure of the needed accuracy with polynomially many bit operations. Omit zero masses, whose entropy contribution is zero.

Write \(\widetilde a_{j,V}(q)\) for these approximations. Set the rational anchor \(c_j=\min_V\widetilde a_{j,V}(p)-\eta\). Then
\[
 F_{t_j}(p)-2\eta\le c_j\le F_{t_j}(p).
\]
At stage \(j\) we work on the intersection
\[
  a_{t_i,V}(q)\ge c_i\qquad(j\le i\le m,\ V\in\mathcal L). \tag{1}
\]
The original \(p\) satisfies it. At later stages the constraints for earlier levels are dropped, and those for the current and remaining levels carry over. We do not compute a fixed minimizing label of \(p\), and do not require a strong oracle for the boundary of (1).

At a current rational \(q\) satisfying (1), call \((i,V)\) a guard if \(\widetilde a_{i,V}(q)\le c_i+4\delta\). Each guard is within \(4\delta+\eta\) of being a minimizer at its level, since \(\min_V a_{t_i,V}(q)\ge c_i\). At the current level \(j\) also choose an index \(W\) minimizing \(\widetilde a_{j,V}(q)\), breaking ties by the input order. Its actual minimizer gap is at most \(2\eta\). Form the meet \(M\) of \(W\) and all the guards at level \(j\). The auxiliary \(W\) is used for this step even if there are no guards at level \(j\).

Two properties give quantitative control. First, for each \(t\ge0\), \(V\mapsto a_{t,V}(q)\) is submodular: the meet is the pair of labels, and the join is a common deterministic function, so
\(H(\pi_V X)+H(\pi_W X)\ge H(\pi_{V\land W}X)+H(\pi_{V\lor W}X)\).
Adding the submodular rank preserves the sign. If \(a_*=\min_V a_{t,V}(q)\), then the gap of a meet is no more than the sum of its constituents' gaps, by iterating submodularity and lower bounding each join by \(a_*\). Hence at level \(j\)
\[
                        a_{t_j,M}(q)-F_{t_j}(q)
                          \le (L+1)(4\delta+\eta).                    \tag{2}
\]
Second, for \(a<b\) the crossed inequality is
\[
 a_{a,V}(q)+a_{b,W}(q)\ \ge\
 a_{a,V\lor W}(q)+a_{b,V\land W}(q)
            +(b-a)\bigl(r(W)-r(V\land W)\bigr).                        \tag{3}
\]
It follows from submodularity at \(a\) and the two \(b-a\) corrections. If a current-level near minimizer \(W'\) (a guard or the auxiliary) were not contained in a guard \(V\) of any later, lower level, (3) would force their two minimizer gaps to sum to at least \(\kappa\Delta\). Their actual sum is at most \(2(4\delta+\eta)<\kappa\Delta\). In particular \(M\le V\) for every guard of a lower level. Guards at the current level contain \(M\) by its definition.

If no two distinct positive-probability letters share the label \(\pi_M\), then \(H(q)=H((\pi_M)_*q)\). Since \(t_j r(M)\ge0\), (2) gives
\[
              0\le\Phi_{t_j}(q)\le (L+1)(4\delta+\eta)
                          <s\lambda_m r_{\min}.                     \tag{4}
\]
Mark \(q\) as finished for the current stage. In particular, this rule also finishes a deterministic posterior. Otherwise we can move mass in either direction between two such positive letters. Doing so keeps the exact projected marginal of every guard, across **all** remaining levels. Its routine value \(\widetilde a\) is unchanged, so the guard stays a guard. This is why (3) must order all sufficiently near minimizers, not only one selected minimizer at each level.

## 3. A bounded-precision split makes discrete progress

Let \(u,v\) be the chosen two letters. On either side from \(q\), a mass transfer \(z\ge0\) is made by increasing one mass by \(z\) and decreasing the other by \(z\); the maximum allowed \(z=z_{\max}>0\) makes one atom zero. On this segment all guards are unchanged. Test prospective points for the other pairs \((i,V)\) in (1) using
\[
                        \widetilde a_{i,V}\ \ge\ c_i+2\delta .       \tag{5}
\]
An accepted point satisfies (1), as \(2\delta>\eta\); the initial point passes every such test. If the full move \(z_{\max}\) passes, use it. Otherwise use bisection from the passing zero endpoint to the failing maximal endpoint, maintaining a passing lower endpoint and a failing upper endpoint. No monotonicity of the rounded test (5) is assumed.

Stop when the interval length is at most a fixed dyadic \(h\le(\delta/4)^2\), chosen within a factor two, and take the lower endpoint. On every quotient, changing \(z\) by \(d\) changes at most two projected masses by \(d\), or changes none. For \(x,y\in[0,1]\) one has
\[
        |(-x\log x)-(-y\log y)|\le2\sqrt{|x-y|}.
\]
Indeed, integrating \(|1+\log t|\le1-\log t\) on an interval of length \(d\) gives at most \(d(2-\log d)\le2\sqrt d\). Thus between the two final endpoints the change in every \(a_{t_i,V}\) is at most \(4\sqrt h\le\delta\). A failing non-guard at the upper endpoint has actual value below \(c_i+2\delta+\eta\); at the passing lower endpoint its approximated value is below \(c_i+3\delta+2\eta<c_i+4\delta\). It is therefore a **new guard**. The lower endpoint is strictly positive as a distance from the original point: were it zero, the same estimate would say that a previously non-guard was a guard at the original point, a contradiction. This also deals with arbitrarily small initial positive masses. At genuine segment endpoints that pass (5), the support decreases instead.

Do this in both directions. The resulting two rational probabilities \(q_-,q_+\) lie in (1), and \(q\) is their convex combination, with positive rational weights proportional to the opposite endpoint distances. Each child preserves all prior guards, never reintroduces a zero atom, and either adds a guard or loses an atom. Consequently any sequence of splits at one stage ends after at most \(|S|+(m-j+1)L\) split steps along a branch. The bisection uses \(O(1+\log(1/\delta))\) midpoint halvings in each direction. Bounds on rounding or continuation do not rely on a global gap between the actual entropy values and the thresholds.

## 4. Avoiding the full splitting tree

Starting from one current posterior \(q_0\), maintain a positive-weight list of at most \(|S|\) posteriors with mean \(q_0\). In one round split every unfinished entry once by Section 3 and keep the finished entries. The temporary list has at most \(2|S|\) entries, all in (1). Reduce the list to at most \(|S|\) by **deleting**, never modifying, some entries using rational affine dependence. Explicitly, for \(q_1,\ldots,q_N\) with \(N>|S|\), find a nonzero rational linear dependence \(\sum_\ell d_\ell q_\ell=0\); summing all letter coordinates gives \(\sum_\ell d_\ell=0\). Scale to integer coefficients, taking both signs, and replace weights \(\omega_\ell\) by \(\omega_\ell-\xi d_\ell\) for \(\xi=\min_{d_\ell>0}\omega_\ell/d_\ell\). This keeps the mean and leaves all weights nonnegative, removing at least one positive-weight entry. Repeat as needed. Every surviving unfinished entry has taken a split in each round for which an unfinished ancestor was retained; finished entries never become unfinished. Thus the bound on depth gives the same polynomial bound on the number of rounds despite not following all branches.

For clarity, common denominators and intermediate values have polynomial bit lengths. For a split from a posterior with a common denominator \(D\), the maximal transfer is a coordinate of that posterior, and the bisection endpoints therefore have denominator dividing \(D\,2^J\) for \(J=O(1+\log(1/\delta))\). Adding the transfer to a coordinate does not enlarge that bound. Along any path the denominator grows by at most \(J\) bits per split; taking multiple stages adds only \(m\) times the polynomial depth bound. The two split weights are ratios of these rational transfer lengths. In the dependence step, fraction-free rational linear algebra gives integer dependence coordinates of polynomial bit length (for example, clear denominators in a matrix of at most \(|S|\) by \(2|S|\) explicit rational entries and use appropriate maximal minors). If a common weight denominator was \(D'\) just before deleting an entry with minimizing index \(\ell\), the new common denominator may be taken as \(D'|d_\ell|\). At splitting one may multiply by the product of the \(O(|S|)\) split-weight denominators of that round. The total number and bit lengths of such factors are polynomial, and all nonnegative weights are at most one. Thus pruning does not create an uncontrolled sequence of denominators. These arguments bound the cost of approximating entropies as well, since all positive masses passed to that routine have polynomial bit lengths.

The finished list gives a conditional channel from \(q_0\): use probability \(\omega_\ell q_\ell(x)/q_0(x)\) at a reachable letter \(x\). These explicitly rational probabilities sum to one, and the resulting posterior is \(q_\ell\). Apply the construction stage by stage with the same original anchors \(c_i\). At a leaf of stage \(j\), (4) gives \(H_q(X\mid\pi_V X)\le t_j r(V)+s\lambda_m r_{\min}\le\lambda_j r(V)\) for \(V\ne0\); for \(V=0\) conditional entropy is exactly zero. Feasibility is exact, not up to a numerical estimate. Condition (1) for the bottom at that stage gives \(H(q)\ge c_j\), so
\[
 I(X;B_j)\le H(p)-c_j\le \Phi_{t_j}(p)+2\eta
                     \le \Phi_{\lambda_j}(p)+s\lambda_j r_{\max}+2\eta
                     \le \Phi_{\lambda_j}(p)+\epsilon .
\]
The penultimate inequality uses the finite minimum defining \(F\), whose Lipschitz constant in the parameter is at most \(r_{\max}\). At a zero level the least possible posterior entropy is not in general zero: the top label \(\pi_{\top}\) need not be constant. Every split above transfers mass within a label \(\pi_M\) whose index \(M\le\top\) lies at or below the top, so it preserves the top marginal of its parent. Pruning deletes rather than modifies posteriors. Thus at every reached posterior the distribution of the top label remains its original marginal under \(p\). At the zero level, for each positive-mass top class \(C\), partition the interval \([0,1]\) into rational subintervals of lengths \(q(x\mid C)\), one for each currently positive letter in \(C\). Gather all the breakpoints for all classes. Each interval between consecutive gathered breakpoints selects one letter in each positive-mass class. Take as its posterior the distribution assigning mass \(q(C)\) to that letter, and as its weight the length of the interval. The chosen letters realize the original within-class probabilities on averaging; hence the mean is exactly \(q\). The number of positive-length intervals is at most \(1+\sum_C(\#\{x\in C:q(x)>0\}-1)\le |S|\), and all computations are rational in polynomial time. Every quotient label determines the top class, so with one supported letter in each class, all residual entropies are zero. Each generated posterior has entropy exactly \(H((\pi_{\top})_*p)=F_0(p)\), proving the exact zero-level cost. Sampling from one finite rational conditional list can be done by drawing a uniform integer below a common denominator via rejection from fair bits, with fewer than two trials on average; this does not replace any deterministic subroutine of the construction.

## 5. Exact rational optimality can be impossible

For a finite probability vector with rational entries, there is an integer \(D>0\) such that \(\exp(DH)\) is a positive rational: take a common denominator of its probabilities and exponentiate the entropy sum. The same assertion applies to a conditional entropy of a rational joint law, by writing it as the difference of two such entropies and taking a common multiple. The Lindemann theorem implies that if such an entropy is nonzero, it cannot be algebraic, since the exponential of a nonzero algebraic number is transcendental.

It follows that if the source and caps are rational and a maximizing index \(V\) in the unrestricted value \(\Phi_\lambda(p)\) has a strictly positive rational cap \(\lambda r(V)\), then no finite rational channel can attain the unrestricted optimum even under the averaged cap version. Indeed equality in the lower bound for that index forces \(H(X\mid B,\pi_V X)=\lambda r(V)\), a positive rational number, while the joint law for a rational channel from rational \(p\) is rational. For rational input in this model, this is a complete obstruction: at a positive level with \(\Phi_\lambda(p)>0\), any maximizing index differs from the bottom and has a positive rational cap, so exact rational attainment is impossible. When \(\Phi_\lambda(p)=0\), the constant channel already meets the capacities, and the top-class coupling attains the exact optimum rationally at level zero. For an example take the fair binary source, the lattice with just its distinguishing and constant labels, constant-label rank one, and any rational \(0<\lambda<\log2\). The constant label is the unique active index and the exact information optimum is \(\log2-\lambda\). The approximate construction is not an attempt to represent an absent rational exact optimizer.

## 6. Scope

The structure here is the conjunction of two properties: submodularity makes the meet of many near minimizers retain a low deficit, and strict rank ordering protects nearby active constraints at every later level. Endpoint bisection adds a discrete guard instead of needing exact entropy equality, and affine-dependence pruning keeps the computation polynomial without losing the guarded points' histories. This concerns explicit finite label tables and a finite prescribed sequence of rational levels. It does not give a polynomial bound in a compressed encoding of an exponentially large lattice, an exact irrational output, a polynomial explicit transcript tree for unrestricted stage count, a prescribed physical observation architecture, or a recovery or security statement about any system.
