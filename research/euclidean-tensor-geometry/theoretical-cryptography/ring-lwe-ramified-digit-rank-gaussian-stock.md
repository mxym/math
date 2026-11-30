# All-width Gaussian stock controlled by ramified digit ranks

The full Gaussian mass on a given ramified cyclotomic ideal includes a sum over its residue fibers. Factoring the mass inside one fixed fiber does not by itself compute that sum. We give a positive calculation whose exponential parameter is a **local rank or corank at each radix digit**, rather than the total rank, index, or numerical inverse width. It also gives fresh samples. The inputs are an explicitly specified ideal and a prescribed center and metric, not noisy observations.

## 1. Statement

Let \(p\) be an odd prime, \(h\ge1\), \(m=p^{h-1}\), \(n=(p-1)m\), \(R=\mathbb Z[\zeta_{p^h}]\), and \(\mathfrak p=(1-\zeta_{p^h})R\). Specify a depth \(0\le k<n\) and write
\[
          k=jm+r,\quad 0\le j\le p-2,\quad
          0\le r<m .
\]
Let \(d_1,\ldots,d_{h-1}\) be the length-\((h-1)\) base-\(p\) expansion of \(r\), most significant first, allowing leading zeros. Define
\[
 \kappa(k)=\max\left(\min(j,p-1-j),\
                       \max_i\min(d_i+1,p-d_i-1)\right),          \tag{1}
\]
with the inner maximum zero when there are no lower digits. The same statements apply to \(a\mathfrak p^k\) for any **given** positive rational scale \(a\), including other depths reduced by \(\mathfrak p^n=pR\). If an integer power of \(p\) is represented via such a scale, its ordinary rational bit length is counted.

In the canonical Euclidean metric (both conjugate copies), consider a lattice Gaussian on this ideal with a **given** rational-coordinate center and any positive rational squared width. At accuracy \(2^{-P}\), it admits deterministic approximation of its log normalizer with that absolute error, and a classical sampler with TV error at most \(2^{-P}\), both in bit time
\[
                       p^{\kappa(k)}\operatorname{poly}(n,P,b).
                                                               \tag{2}
\]
Here \(b\) includes the binary input length for center, squared widths, and scale; no lower bound on the widths or upper bound on their ratios is required. The same bound permits independent diagonal positive precisions in each redundant \(p\)-slot trace block defined below. This latter statement is not a claim about arbitrary unequal canonical **place** widths.

For example \(j\in\{1,p-2\}\) and every lower digit in \(\{0,1,p-2,p-1\}\) give \(\kappa\le2\), allowing \(p\) to grow even when both the index in \(R\) and the number of residues modulo \(pR\) grow without bound. For instance, for \(p\ge5\) and \(j=1\) the allowed depths have index at least \(p^m\) and at least \(p^{(p-3)m}\) residues modulo \(pR\). All depths are included for fixed \(p\); uniformly the exponent in (2) is at most \((p-1)/2\). The theorem does not give a polynomial bound independent of \(\kappa\) for middle digits at growing \(p\).

## 2. An exact-sum Gaussian with additional modular constraints

Here is the computational part. Give \(u\ge1\), a prime \(p\), integer \(T\), rational coordinate centers \(c_i\), positive rational variances in width-square units \(s_i^2\), and known congruences \(M x=b_0\bmod p\). Consider the positive unnormalized measure
\[
 \sum_{\substack{x\in\mathbb Z^u,\ \mathbf1^{\mathsf T}x=T\\
                           Mx=b_0\bmod p}}
            \exp\!\left(-\pi\sum_i (x_i-c_i)^2/s_i^2\right).     \tag{3}
\]
Let \(e=\operatorname{rank}_{\mathbb F_p}\binom{\mathbf1^{\mathsf T}}{M}-1\). Empty fibers are detected exactly by the finite affine equations including the sum modulo \(p\); any feasible residue vector lifts to the exact sum by adjusting one coordinate by a multiple of \(p\). For nonempty fibers, both the deterministic log computation and the sampler at \(P\) bits take time
\[
                 p^{\min(e,u-1-e)}\operatorname{poly}(u,p,P,b).
                                                               \tag{4}
\]
There is no width-dependent enumeration. For \(u=1\), simply check the unique \(x=T\).

First prove the \(p^e\) alternative. Keep \(e\) independent congruences in addition to the sum. Complete the square by replacing \(c_i\) with \(c_i'=c_i+s_i^2(T-\sum_j c_j)/(\sum_j s_j^2)\), and keep the common Gaussian multiplier. Subtract the integer floors of the new centers and update the congruences. In the new variables the exact sum is an integer \(\tau\in[0,u-1]\), and the centers \(\theta_i\in[0,1)\) satisfy \(\sum\theta_i=\tau\).

An absolute coordinate tail must be bounded relative to the possibly extremely small **conditioned** mass. For a slice \(x_i=D\ge8up\), there exists \(j\ne i\) with \(x_j\le-D/(2u)\). Choose the first such \(j\) and transfer \(v=p\lfloor D/(4up)\rfloor\) from \(i\) to \(j\). Then \(D/(8u)\le v\le D/(4u)\). Both the exact sum and every congruence stay fixed; the \(j\)-cost cannot increase since both its positions are nonpositive. The decrease in the \(i\)-cost, without the factor \(\pi\), is at least \(D^2/(8u s_i^2)\). For \(x_i=-D\) there is \(x_j\ge D/u\); transfer in the opposite direction, retaining both \(j\)-positions at least \(1\), with the same decrease. For fixed sign, slice, and choice of \(j\) each transfer is injective. Normalizing by the entire mass of the fiber gives
\[
         \Pr(x_i=\pm D)\le u\,e^{-\pi D^2/(8u s_i^2)} .
                                                               \tag{5}
\]
It is essential here that the transfer is a multiple of \(p\). Applying an unconstrained-coordinate tail estimate before the congruence filter need not give relative accuracy.

Let \(H\) be the requested internal precision plus \(O(\log(u+p+2))\) guard bits, with constant chosen below. Use the wide set \(J=\{i:s_i^2\ge p^2 H\}\). Truncate only the other coordinates to \(|x_i|\le32upH\). Inequality (5), splitting the exponent in half and bounding the remaining scalar Gaussian sum by its integral plus one, bounds the lost conditional mass by
\[
  2u^2(1+4p\sqrt{uH})\,e^{-64\pi u H}.
\]
In particular this is smaller than \(2^{-P}\) with guard bits, uniformly even if some widths outside \(J\) are exponentially small. A positive dynamic program on the narrow coordinates records their running **integer sum** and their \(e\)-coordinate modular syndrome. Its integer range is polynomial in \(u,p,H\). It stores unnormalized weights; it need not store a direct tiny probability of the overall event.

For a terminal narrow sum and syndrome, let \(S\) and \(b_1\) be the required wide sum and syndrome. Solve the linear system
\[
            \mathbf1^{\mathsf T}v=S\bmod p,\qquad M_J v=b_1
\]
over \(\mathbb F_p\). If feasible, it describes \(C_J=p^{|J|-\operatorname{rank}(\mathbf1,M_J)}\) residue classes. Each class gives a translate of \(pA_{|J|-1}\) in the affine hyperplane of exact sum \(S\); choose any integer lift with that sum. Put \(W_J=\sum_{i\in J}s_i^2\). The mass of **each** such class is, with relative error \(O(u e^{-\pi H/2})\), the common positive quantity
\[
 \frac{\prod_{i\in J}s_i}{p^{|J|-1}\sqrt{W_J}}\,
 \exp\!\left[-\pi (S-\sum_{i\in J}\theta_i)^2/W_J\right].
                                                               \tag{6}
\]
For \(|J|=1\) the formula is exact; for \(|J|=0\) use exactly the remaining sum/syndrome indicator.

For completeness, the shifted hyperplane Gaussian is obtained by a further weighted completion of the square. In the standardized metric (coordinates divided by \(s_i\)), the basis \(p(e_i-e_{\mathrm{last}})\) has lengths at most \(\sqrt{2/H}\), so all its Gram–Schmidt lengths in that metric do too. In backward lattice sampling the normalizer of each conditional scalar law is, by scalar Poisson summation, its width times \(1+O(e^{-\pi H/2})\), uniformly over the conditional center, including very large centers. Thus the coset partition function is the reciprocal standardized covolume times that product error; the backward law is also within the same order of TV from its normalized target. The standardized covolume is \(p^{|J|-1}\sqrt{W_J}/\prod s_i\). For example compute the Gram determinant of the displayed basis using a diagonal matrix plus its rank-one contribution from the last coordinate. This proves (6) with no joint assumption that different wide residues are exactly equiweighted.

Multiply (6) by \(C_J\) and attach it to each feasible dynamic-program state. Relative errors are uniform and positive, so they remain relative errors of the sum, not a loss multiplied by the reciprocal total mass. To sample, choose a terminal narrow state proportionally to these masses, backtrack its narrow coefficient values, choose a **uniform** affine wide residue vector via a basis of the corresponding finite solution space, then draw in that prescribed coset by backward scalar Gaussians. The two uses of (6), marginal weighting and the nearly uniform choice of residue, and the backward variation bound add \(O(u e^{-\pi H/2})\) up to an absolute constant. Together with (5) they prove the desired accuracy with extra guard bits. The sampling is conditional only on the **given** known fiber in (3).

The other complexity bound in (4) enumerates the \(p^{u-1-e}\) residue vectors consistent with all equations including the sum modulo \(p\). For each, select an exact-sum lift \(x^0\), write \(x=x^0+pz\), and apply the just-proven calculation with only the equation \(\sum z_i=0\) and rescaled widths and centers. A positive sum and conditional choice over these cosets give the other alternative.

All evaluations are in log units or with a known common exponent removed. Log-sum-exp is 1-Lipschitz in the maximum perturbation of its finite log weights, with exact empty terms removed. Thus recursive positive sums preserve relative accuracy up to the additive number of layers and per-term factors. Actual exponents may have exponential numerical magnitudes from tiny input variances, but only polynomial binary length. Approximate \(\pi\), logs and exponentials with enough absolute bit guards for these exponents, and exponentiate only bounded differences or clip a sufficiently negative tail. Conditional backward scalars in (6) have large standardized widths. Truncation to a known radius \(O((H+1)\text{width})\) and uniform integral proposals in that interval give inverse-polynomial acceptance with endpoints of polynomial bit length. Capped rejection, finite dyadic coins and guard precision give arbitrarily small TV error at polynomial cost. Rational Gram–Schmidt and completion-of-square centers have polynomial bit sizes by determinant bounds; sampled integer words likewise after truncation. Categorical draws from large positive tables can be implemented by approximate scaled weights with extra precision logarithmic in the table size; this does not add another exponential factor to (4). These facts also cover the simpler case of one prescribed scalar residue or deterministic zero error in an empty state.

## 3. The whole ideal and why digit costs take a maximum

Write each cyclotomic coefficient as a sum over \(\zeta^{a+\ell m}\), \(0\le a<m,\ 0\le\ell<p\), modulo adding a common integer to all \(p\) slots with fixed \(a\). This quotient describes the full integer ring: in each block the root relation \(\sum_{\ell}\zeta^{\ell m}=0\) allows the final slot to be set to zero and leaves the ordinary monomial basis. The Ramanujan sum
\[
   \operatorname{Tr}(\zeta^t)=pm\,\mathbf1_{pm\mid t}-m\,\mathbf1_{m\mid t}
\]
makes the \(m\) blocks orthogonal. Each has canonical norm squared \(pm\,\|\Pi_p x\|^2\), where \(\Pi_p\) subtracts the mean on \(p\) slots. Given canonical spherical squared width \(s^2\), take all the local \(s_i^2=s^2/(pm)\). For arbitrary diagonal trace-block precisions, apply the same log and sampling calculation for an explicitly supplied center in the centered slot space.

Modulo \(pR\) the ring is \(\mathbb F_p[U]/U^n\) with \(U=X-1\), and the ideal of depth \(k\) is the preimage of \((U^k)\). Here \(\mathfrak p^n=pR\), since \((1-\zeta)^n\) generates the totally ramified rational prime, and \(k<n\). Define
\[
 M_i(x)=\sum_{\ell=0}^{p-1}\binom{\ell}{i}x_\ell\bmod p .
\]
For \(i\le p-2\) this is independent of the common-integer ambiguity, since \(\sum_\ell\binom{\ell}{i}=\binom{p}{i+1}\equiv0\). In the quotient \(X^m=1+U^m\), so expanding gives
\[
 \sum_{a,\ell}x_{a,\ell}X^{a+\ell m}
          =\sum_{i=0}^{p-2}U^{im}
                \sum_{a=0}^{m-1}M_i(x_a)(1+U)^a\pmod{U^n}.
                                                               \tag{7}
\]
The polynomials in the last sum have degree \(<m\); this gives disjoint monomial degree ranges. Require \(M_i(x_a)=0\) for all \(i<j\) and all \(a\); then the length-\(m\) residue word \(M_j(x_a)\) must have order at least \(r\) at \(X=1\).

Prepare one positive table per block for \(M_j(x_a)=c\), retaining the previous zero conditions. To avoid counting multiple representatives, use the unique lift with integer total in \([0,p-1]\). If \(j=0\), that total must be the representative of \(c\); there are no other modular conditions. Move the block center by \(c/p\) in each slot to account for \(\Pi_p\) on this lift. If \(j\ge1\), the total is zero, and there are exactly \(j\) independent modular conditions beyond that sum, since the \(\binom{\ell}{i}\) rows are unit triangular on the first \(j+1\) columns. In (4) this gives rank/corank cost \(p^{\min(j,p-1-j)}\). The extra factor of \(p\) for the number of target values is polynomial. At output convert each selected representative to usual integer-ring coordinates by subtracting its last coefficient from every coefficient in that block.

To impose a depth on the remaining length-\(m\) residue polynomial, take the highest digit \(d\) of the remaining order and group its positions \(i,i+L/p,\ldots,i+(p-1)L/p\) at length \(L\). The same identity \(X^{L/p}=1+(X-1)^{L/p}\) gives new moments \(M_l\) in each group, now for \(0\le l<p\). Earlier moments \(l<d\) must be zero in each group; keep a table for \(M_d=c\), weighted by the product of the children's tables. A finite running-syndrome program requires \(p^{d+1}\) states; alternatively enumerate the affine solution space \(p^{p-d-1}\) for each prescribed \(c\). No Fourier cancellation is needed in either direction. Use the cheaper method. Recurse at length \(L/p\) on the tables just produced. At the final single coefficient sum over all \(c\), since the desired order is **at least** the given depth. To sample, descend the tree, assigning each prescribed moment a conditional child tuple from the same mass tables and drawing from its known leaf fiber. In the low-rank branch that tuple is generated by DP backtracking, not by enumerating the potentially enormous solution space.

Groups at each level are disjoint and shrink by a factor \(p\). Their computed messages are composed by positive addition and multiplication, not by multiplying their state-space sizes. The total work is thus bounded by their largest individual exponent in (1) times a polynomial in explicit dimension and precision. Finite leaf log errors and conditional draw errors accumulate at most polynomially many times; request \(P+O(\log(n+2))\) extra bits at the leaves and enough extra bits for individual categorical tables. This proves (2). No independence of the actual residue word across the coupled tree is claimed. The proof also accepts a specified rational translate of the ideal by moving the known center.

## 4. Exact scope in the Ring-LWE reduction

At a supplied spherical baseline \(s_0\ge\eta_\epsilon(I)\), \(0<\epsilon\le1/8\), a standard positive continuous-perturbation correction gives fresh stock at each supplied wider shape \(S\succeq s_0^2 I_n\) on a lattice \(I\) as in (2). Draw \(V\) centered Gaussian of covariance \((S-s_0^2 I_n)/(2\pi)\); conditionally draw a spherical lattice point at center \(c+V\) and width \(s_0\). Accept with probability \(Z(c+V)/Z(0)\), using the evaluated spherical normalizers. By Poisson summation this ratio is at most one and at least \((1-\epsilon)/(1+\epsilon)\) for every tilt. It cancels the proposal's conditional normalizer, and ordinary continuous convolution gives exactly the target shape. The correction is not needed in the primary spherical theorem, which works below smoothing too.

At finite precision use fresh independent standard normals to guarded dyadic precision, truncate their extreme tails, and convert archimedean coordinates to trace-block coordinates by the given cyclotomic embeddings. The roots, inverse rational coordinate metric and square roots of the declared variances use polynomial guard bits when numerical magnitudes have binary bounds. Small variance increments can be treated with the bound \(|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}\) on nonnegative reals. For the tilted spherical mass, the shift identity
\[
 \mathbb E\exp(2\pi\langle X-c,u\rangle/s_0^2)
     = e^{\pi\|u\|^2/s_0^2}\,Z(c+u)/Z(c)
\]
bounds the first absolute norm moment by \(O(s_0\sqrt n)\), uniformly in \(c\), using the same Poisson comparison. Hence the derivative in the center of log mass and the \(\ell^1\) derivative of normalized masses are \(O(\sqrt n/s_0)\). Polynomial extra guard bits control the rational approximation to the tilt in both the acceptance and the output. Capped rejection has constant ideal acceptance. Joint finite-stock TV is controlled by a union bound on fresh draws, assigning \(P+O(\log(\#\text{draws}+1))\) bits per draw.

[Peikert–Regev–Stephens-Davidowitz, Def. 6.4 and Lem. 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) supply widths at the spherical baseline and at known single-place widenings; their assumed radius \(\sqrt2 q\eta(I)\) exceeds the stated baseline with the same smoothing precision. Thus on this identified ideal family one can supply that classical stock at their radius without a preexisting ideal Gaussian sampler. We do not lower the reduction radius, supply arbitrary ideals, handle narrow arbitrary ellipses below that baseline, remove the decision oracle, or replace Lemma 6.7's quantum step. The inputs do not contain an unknown center or a label to learn.

**Prior scope.** [Castagnoli–Massey–Schoeller–von Seemann, §II](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf) give the Hasse check equations; the repository's [repeated-root compression](repeated-root-forward-compression.md) and [digit minima](ramified-ideal-weighted-digit-minima.md) already use related radix recursions in positive finite and min-plus models. [Espitau–Wallet–Yu](https://eprint.iacr.org/2023/1654) give the root-lattice charts and smoothing-based sampler framework. [Liu–Liang–Ding](https://opencryptology.org/2026/2028) leave the outer coset sum in their more general fixed-coset dimension reduction. The [prime-power full mass note](ring-lwe-prime-power-full-gaussian-mass.md) already treats the all-width root and dual root blocks without extra modular equations, including the corresponding integer ring and codifferent. The [tower-invariant ideal sampler](ring-lwe-tower-invariant-gaussian.md) already supplies the whole positive digit recursion and shifted sampling at fixed prime/base degree; it allows a broader family of ideals there. The increment is the explicit **growing-prime** rank/corank parameter, including the extra moment constraints in the base Gaussian blocks without imposing smoothness or enumerating all their residue vectors. The Gaussian-mixture correction itself is not new.

The companion small synthetic checker compares positive digit sums with enumerated residue words, checks the moment ranks, and validates the constrained tail transfers and broad coset normalizers. It is not a production sampler.
