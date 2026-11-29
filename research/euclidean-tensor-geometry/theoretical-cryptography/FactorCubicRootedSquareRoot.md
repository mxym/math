# A square-root damping region for the cubic fault-mask estimator

This note strengthens the **deterministic** region of [the cubic fault-mask simulation route](FactorCubicFaultMasks.md); it uses the same explicit circuit inputs and exact quadratic-Gauss Walsh coefficients \(a_d\). It is a companion to that result, not a resolution of general P versus BQP.

Let \(J\) be the rooted support graph in §3 of that note. Nonzero Fourier masks have connected support with the root, and Parseval gives \(\sum_d a_d^2\le1\). Denote by \(D\) the maximum degree, or the maximum degree on the root component. For \(D\ge3\) put
\[
     \rho_D=\frac{(D-2)^{D-2}}{(D-1)^{D-1}}.
\]

**Improved deterministic bound.** If \(\eta^2\le \rho_D\), even with \(D\) varying over the inputs, there is a pointwise deterministic polynomial-time estimator at any fixed additive precision. With \(D\) fixed and any fixed strict margin \(\eta^2\le(1-\gamma)\rho_D\), it is polynomial also in inverse additive precision. If \(D\le2\) it is exact in polynomial time for every rational noise bias. Thus the sufficient bias radius is of order \(D^{-1/2}\), not just \(D^{-1}\), and includes the critical point of this majorant.

## 1. The cover and its coefficient bound

For a graph with maximum degree \(D\), root its tree of nonbacktracking walks at the empty walk. Every connected vertex set containing the root has a rooted spanning tree on its vertices; select one by a fixed deterministic rule. Walks along that spanning tree lift it to a downward-closed subtree of the cover. This map is injective on original vertex sets because projecting the lifted vertices back into the graph recovers the original set. The cover has at most \(D\) child positions at the root and \(D-1\) elsewhere.

Write \(m=D-1\). The generating function for nonempty rooted branch subtrees with \(m\) child positions is \(U=x(1+U)^m\), with zero constant term. The series for sets counted by the number of **additional** vertices beyond the initial root is \((1+U)^{m+1}\). Its \(k\)th coefficient for \(k\ge1\) is, by formal Lagrange inversion,
\[
           t_k=\frac{m+1}{k}{m(k+1)\choose k-1}.
\]
These are upper bounds on connected sets, whether the original graph is a tree or cyclic. At \(x=\rho_D\) the least nonnegative solution is \(U=1/(m-1)\): \(u/(1+u)^m\) reaches its maximum there, and iteration from zero converges to that solution. In particular \(\sum_{k\ge0}t_k\rho_D^k=(m/(m-1))^{m+1}\le8\). To see the last inequality uniformly, the logarithm of \((1-1/m)^{m+1}\) increases on \(m\ge2\) by the derivative bound \(\log(1-1/m)\ge-1/(m-1)\).

For a quantitative tail at the critical point, put \(p=1/m\) and take \(Y\sim\mathrm{Bin}(m(k+1),p)\). Direct substitution gives
\[
  t_k\rho_D^k=\frac{(m+1)p(1-p)^{-m-1}}{k}\Pr(Y=k-1).
\]
The variance \(v=(k+1)(1-p)\) is at least \((k+1)/2\). Fourier inversion of the binomial characteristic function gives
\[
 \Pr(Y=j)\le\frac1{2\pi}\int_{-\pi}^{\pi}
          \exp[-2v\sin^2(t/2)]\,dt
       \le \frac{\sqrt\pi}{2\sqrt{2v}}\le\frac1{\sqrt{k+1}},
\]
using \(\sin(|t|/2)\ge |t|/\pi\). Thus \(t_k\rho_D^k\le 12k^{-3/2}\) uniformly in \(D\ge3\). No asymptotic constant depending on \(D\) is required at the boundary.

## 2. Error estimate and uniform complexity

Enumerate rooted connected sets up to \(K\), compute their single dyadic contributions exactly, and sum them with their \(\eta^{|d|}\) weights. The omitted absolute error, by Cauchy–Schwarz and Parseval, is at most
\[
      \left(\sum_{k>K} t_k\eta^{2k}\right)^{1/2}.
\]
At \(\eta^2\le\rho_D\) this is at most \(5K^{-1/4}\), by the uniform coefficient bound and the integral test. Choose \(K=\lceil(5/\varepsilon)^4\rceil\), or cap at the total number of mask variables. This is a constant for fixed \(\varepsilon\), so even enumerating all subsets of size at most \(K\) is polynomial with exponent independent of \(D\). Under strict fixed slack the squared error is at most \(8(1-\gamma)^{K+1}\), and \(K=O(\log(1/\varepsilon))\) suffices. When \(D\) is fixed, use the bounded-degree rooted enumeration from the previous note, giving a polynomial in inverse accuracy. These are different precision regimes; there is no claim of inverse-precision polynomial at the exact universal-cover boundary.

When \(D\le2\) the root component is a path or cycle (including a singleton). Every connected subset with root is either a segment along the two directions from the root, or the whole cycle; there are \(O(h^2+1)\). There are no omitted Fourier terms. Exact arithmetic uses dyadic Gauss coefficients and rational powers of the supplied biases, with polynomial bit length for these polynomially many terms.

### Optional heterogeneous certificate

Allow individual site biases \(\eta_i\) instead, so mask weights are \(\prod_{i\in d}\eta_i\); the coefficient calculation and support proof are unchanged. Set \(w_i=\eta_i^2\), omitting zero-weight mask vertices after constructing \(J\). If desired, also omit any mask variable known not to affect the readout at any other mask assignment, since all coefficients using that bit are then exactly zero. Take a supplied rational \(s>1\) and nonnegative rational messages \(b_{u v}\) on oriented graph edges satisfying, for each non-root vertex \(v\),
\[
 b_{u v}\ \ge\ s w_v\prod_{z\in N(v)\setminus\{u,\mathrm{root}\}}(1+b_{v z}).
\]
Here we delete every lifted noninitial visit to the root, because selected spanning trees never revisit their root. Induction on lift depth bounds the inflated connected-weight sum by \(C_0=\prod_{v\in N(\mathrm{root})}(1+b_{\mathrm{root},v})\). The omitted squared error is at most \(C_0 s^{-(K+1)}\). All message inequalities are checked by rational arithmetic. In particular fixed \(s>1\), fixed \(C_0\) give the same fixed-accuracy polynomial-time conclusion without a maximum degree condition. These are sufficient certificates, not necessary ones and not asserted to exist on the universal compilations.

## What still prevents a general simulation

For the particular product-resource compiler in the first note, a final three-to-one distillation gate uses its two unique retired Hadamard outcomes \(u,v\) and the kept basis label, which is the parity of every original leaf preparation bit in that subtree. The phase polynomial therefore contains \(x_i u v\) for **every** leaf \(x_i\) of that resource. The two outcomes are retired immediately after this sole shared phase, so these terms are not canceled by later gates. The square graph consequently contains a clique of size \(M\) among those \(M\) leaf variables. This remains true when the irrelevant fault coordinates of the retired Hadamards are dropped from \(J\). For a maximum degree restricted to the root component, the same conclusion applies to any preparation connected to the readout, e.g. the resource of a terminal logical Hadamard on the measured wire: that readout label itself contains the full retained parity.

There is also a quantitative cost in the actual majority compiler. For \(M\) independent biased signs, compare the product distributions with biases \(+\eta\) and \(-\eta\). The odd majority-based purification rule distinguishes these two with the same error \(\delta\) on each. Their Bhattacharyya coefficient is \((1-\eta^2)^{M/2}\). By Cauchy–Schwarz, the total variation is at most \(\sqrt{1-(1-\eta^2)^M}\); hence the equal-prior error is at least \((1-\eta^2)^M/4\). In particular, for \(0<\eta\le1/2\),
\[
                  M\eta^2\ge \frac34\log\!\frac1{4\delta}
\]
when the right side is positive. Therefore simply diluting \(\eta\) while independently purifying each resource to inverse-polynomial error cannot force this expanded graph into the improved uniform-degree certificate. This is a diagnostic for that direct compiler, not a lower bound on every noisily encoded quantum algorithm or every classical estimator. A different compilation or a summation that treats the large symmetric blocks jointly is still needed for the direct P=BQP route.

The tree enumeration is ordinary Lagrange inversion, and the pointwise error improvement is its use in the weighted squared support bound. The [exact finite replay](verify_factor_cubic_rooted_square_root.py) checks the rooted tree coefficients, critical-mass inequalities, finite connected sets and nonuniform messages, and the majority likelihood inequality; the asymptotic claims are proved above.
