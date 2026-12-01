# Exact edge limits and sharp lower envelopes for consecutive-divisor gaps

Author-checked research note, 1 December 2026.

**Abstract.** Vose and Tenenbaum proved the boundedness asked for in Erdős Problem 1099. Here we extract the asymptotic constants and an endpoint limit from Tenenbaum's stronger central-divisor estimate. In particular, the two limit inferiors in Erdős's 1981 paper are \(2\zeta(\alpha)\) for \(\alpha>1\) and \(2\gamma-1\) for its logarithmically subtracted ratio sum. Both are attained as ordinary limits along the factorials and least common multiples. More generally, we give an exact lower envelope for arbitrary prime-by-prime exponent caps, and a weighted total-variation limit along the corresponding capped least common multiples, uniform in the caps. The principal analytic input is Tenenbaum's, with a stronger factorial-only rate available from Berend–Harmse and Hughes; the new deduction uses two overlapping translates of primorial divisors and partition refinement.

## 1. Statement

For positive \(n\), write its divisors as \(1=d_1<\cdots<d_{\tau(n)}=n\), and set \(u_i=d_{i+1}/d_i-1\). For \(\alpha>1\), put
\[
\nu_{n,\alpha}=\sum_{i<\tau(n)}u_i^\alpha\delta_{u_i},\qquad
h_\alpha(n)=\nu_{n,\alpha}((0,\infty)).
\]
Here \(\delta_u\) is unit mass at \(u\). For any fixed pattern \(\mathbf a=(a_p)_p\), where each \(a_p\in\{1,2,\ldots,\infty\}\), let
\[
\mathcal D_{\mathbf a}=\{m\ge1:v_p(m)\le a_p\ \text{for every prime }p\},\qquad
C_{\mathbf a}(x)=\prod_{p\le x} p^{\min(a_p,\lfloor\log x/\log p\rfloor)}.
\]
Use the convention \(\min(\infty,e)=e\). Order \(\mathcal D_{\mathbf a}\) as \(1=s_1<s_2<\cdots\), put \(w_j=s_{j+1}/s_j-1\), and define \(\nu_{\mathbf a,\alpha}=\sum_{j\ge1}w_j^\alpha\delta_{w_j}\).

**Theorem.** For every \(\alpha>1\) and every fixed \(1<b<3/2\), all the measures \(\nu_{\mathbf a,\alpha}\) are finite, and for sufficiently large \(x\)
\[
\big\|\nu_{C_{\mathbf a}(x),\alpha}-2\nu_{\mathbf a,\alpha}\big\|_{\rm TV}
 \ll_{\alpha,b}\exp[-c_{\alpha,b}(\log\log x)^b],\qquad c_{\alpha,b}>0. \tag{1}
\]
The threshold and constants are independent of \(\mathbf a\). Total variation denotes the mass of the absolute signed measure, with no factor of one half. For integer \(x=k\), the same result holds for \(k!\) with \(\mathbf a\equiv\infty\). In that factorial case the upper bound can be strengthened to \(O_{\alpha,c}(\exp[-c(\log\log k)^2])\) for every fixed \(0<c<(\alpha-1)/(2\log 2)\).

Let \(f:[0,\infty)\to[0,\infty)\) satisfy \(f(t)=O(t^\alpha)\) as \(t\downarrow0\) for some \(\alpha>1\) and be bounded on compact subsets of \((0,\infty)\). If \(g(t)=f(e^t-1)\) is superadditive on \([0,\infty)\), then
\[
\liminf_{\substack{n\to\infty\\n\in\mathcal D_{\mathbf a}}}\ \sum_i f(u_i)
       =2\sum_{j=1}^{\infty}f(w_j). \tag{2}
\]
If \(g\) is strictly superadditive for two positive arguments, any sequence attaining this liminf in the sense of convergence must eventually contain every fixed \(m\in\mathcal D_{\mathbf a}\) as a divisor.

In the unrestricted case \(s_j=j\). Taking \(f(t)=t^\alpha\) and \(f(t)=t-\log(1+t)\) respectively yields
\[
\liminf_{n\to\infty}h_\alpha(n)=2\zeta(\alpha)
\quad(\alpha>1),\qquad
\liminf_{n\to\infty}\left(\sum_{i<\tau(n)}\frac{d_{i+1}}{d_i}
                         -\tau(n)-\log n\right)=2\gamma-1. \tag{3}
\]
Both are ordinary limits along \(k!\) and \(\operatorname{lcm}(1,\ldots,k)\). For squarefree \(n\), (2) instead uses the consecutive positive squarefree integers, and the primorials attain the exact constrained liminf. More generally, \(a_p=e\) gives the corresponding conclusion for \((e+1)\)-free integers.

## 2. The precise input from Tenenbaum

Write \(p_j\) for the \(j\)-th prime and \(P_j=\prod_{i\le j}p_i\). For either of the nested sequences \(V_j=P_j\) or \(V_j=j!\), Tenenbaum gives, for \(1<b<3/2\) and all sufficiently large \(j\),
\[
\sqrt{V_{j-1}}<z\le\sqrt{V_j}
   \ \Longrightarrow\ 
   (z,(1+\varepsilon_j)z]\text{ contains a divisor of }V_j,\qquad
   \varepsilon_j=\exp[-(\log j)^b]. \tag{4}
\]
This is the admissibility statement associated with (5) on p. 4 of the 1987 paper, obtained from Théorème 3 for the primorials (p. 6; use the 2000 corrected proof), and from the additional small-prime factor splitting on pp. 6–7 for factorials. We also use its Théorème 1, \(h_\beta(V_j)\ll_\beta1\) for every \(\beta>1\). Neither assertion is new here.

We derive a uniform mesh estimate that will be useful below. For every large \(T\), every \(k\), and every consecutive divisor pair \(d<e\) of \(V_k\) with \(T\le d<e\le V_k/T\), one has
\[
e/d-1\le \Delta_b(T):=\exp[-c_b(\log\log T)^b]. \tag{5}
\]
Indeed, replace \((d,e)\) by its reflected consecutive pair \((V_k/e,V_k/d)\) if needed so its lower endpoint lies at or below \(\sqrt{V_k}\). That lower endpoint, say \(d'\), still satisfies \(d'\ge T\). Use the least \(j\) with \(d'\le\sqrt{V_j}\); the lower inequality in (4) is then strict. The divisor in (4) also divides \(V_k\), so its successor ratio in \(V_k\) is no larger. Finally \(\log V_j\ll j^2\) (use Bertrand's postulate for primorials), while \(\sqrt{V_j}\ge T\). Therefore \(\log j\ge \tfrac12\log\log T-O(1)\) and (5) follows. The requirement that both endpoints be in the middle matters: no bound of this sort is asserted for a pair approaching \(V_k\) itself.

## 3. The two-translate transfer

Fix \(x\) and write \(P=\prod_{p\le x}p\), \(T=\max\{p:p\le x\}\), \(C=C_{\mathbf a}(x)\) and \(B=C/P\). The caps are at least one, so \(B\) is an integer and every divisor of either the form \(d\) or the form \(Bd\), for \(d\mid P\), is a divisor of \(C\). This inclusion needs no coprimality assumption. Set \(L=\log P\), \(D=\log B\), and \(U=\log T\). Uniformly in the caps, \(D=o(L)\) and \(U=o(L)\): \(L\sim x\) from the prime number theorem, and all extra exponents come from primes \(p\le\sqrt x\), so
\[
0\le D\le \sum_{p\le\sqrt x}\log x\le \sqrt x\,\log x.
\]
Consequently \(D+2U<L\) for all sufficiently large \(x\). In logarithmic coordinates the two blocks of points cover intervals \([0,L]\) and \([D,D+L]\), with a genuine overlap, including after truncating \(U\) from each end.

Two elementary properties of that overlap are used:
1. **Energy.** If \(F(s)=(e^s-1)^\beta\) for \(\beta>1\), then \(F(0)=0\), \(F\) is nonnegative and convex, hence superadditive. The sum of \(F\) over final gaps of the full divisor set of \(C\) is at most the sum over the gaps of the two copies separately. Indeed every final gap lies in some copy interval (their endpoints are full divisor points). Its assigned copy has no point in its open interior. Group the assigned gaps by the original copy gap containing them. They have disjoint interiors, so the sum of their \(F\)-costs is at most the original gap cost, by superadditivity and monotonicity. Thus \(h_\beta(C)\le2h_\beta(P)\ll_\beta1\), uniformly in the caps.
2. **Middle gaps.** The truncated intervals \([U,L-U]\) and \([D+U,D+L-U]\) cover \([U,D+L-U]\) and overlap since \(D+2U<L\). Their endpoints are logs of full divisors because \(T\mid P\). Assign each final gap lying in the covered middle to a truncated copy containing it. The parent copy gap containing it lies in that copy's middle, because its endpoints \(U,L-U\), or their translates, are copy points. Bound (5) then gives \(e/d-1\le\Delta_b(T)\) for every full middle gap.

Both partition arguments are valid when \(B=1\), with coinciding blocks. They give bounded \(\beta\)-energy and a vanishing middle mesh without any new central-divisor estimate for the capped integers themselves.

## 4. The edge spectrum and the error

Fix \(1<\beta<\alpha\). For \(C\), (5) and the energy bound in §3 show that the total \(\alpha\)-mass of the gaps with both endpoints in \([T,C/T]\) is at most
\[
\Delta_b(T)^{\alpha-\beta} h_\beta(C)\ll_\beta\Delta_b(T)^{\alpha-\beta}. \tag{6}
\]
In fact the same bound, uniformly in \(C=C_{\mathbf a}(x)\), applies with any large prime cutoff \(T_0\le T\) in place of \(T\): use the same two blocks with \(\log T_0\), and apply (5) at \(T_0\). For factorials we instead take the cutoff \(T=k\) (a divisor of \(k!\)), using (5) and Tenenbaum's uniform energy bound directly; no two-block argument is needed.

The divisors of \(C\) not exceeding \(T\) are exactly the members of \(\mathcal D_{\mathbf a}\) not exceeding \(T\). This follows because \(T\le x\), and every prime power in any such member is itself at most \(x\). Moreover \(T\) is a divisor and \(T^2<C\) for large \(x\). Thus the left edge consists of exactly those consecutive pairs of the infinite sequence with upper endpoint at most \(T\). The right edge is its reflection, preserving the ratio. All other gaps are in the middle in (6).

For completeness, fix a large prime \(T_0\) and any finite list of consecutive pairs from the infinite sequence with lower endpoint at least \(T_0\). As \(x\to\infty\) the pairs appear unchanged as divisor pairs of \(C_{\mathbf a}(x)\), and their upper endpoints lie below \(C/T_0\); they are then in the middle at \(T_0\). Applied to \(\beta\)-mass in the form \(h_\beta(C)\ll_\beta 1\), this proves finiteness, and applied to (6) at \(T_0\) it bounds the \(\alpha\)-mass of the infinite spectrum tail by \(O_\beta(\Delta_b(T_0)^{\alpha-\beta})\). Bounds are uniform in the caps. The same argument treats the factorial target with an arbitrary fixed integer cutoff \(T_0\), which divides sufficiently large \(k!\). For unrestricted caps the tail could also be bounded directly by the convergent power sum.

Subtracting the measures cancels the two edge copies exactly; the remaining absolute mass is at most the finite middle mass plus twice the infinite tail mass. This proves (1), since \(T\gg x\) by Bertrand's postulate (or the prime number theorem). It also proves convergence of all the sums in (2) along the capped sequence: all ratios there and in the limiting spectrum lie in a fixed compact interval, by their uniform \(\beta\)-energy bounds. On that interval, \(f(u)/u^\alpha\) is bounded. Continuity is not required for this total-variation transfer.

**Stronger factorial-only error.** Berend–Harmse's Theorem 2 and Hughes's Corollary 3 give \(\log(e/d)\le 3\eta_j\) when \(d<e\) are consecutive divisors of \(k!\), \(j\le k\), and \(\sqrt{(j-1)!}\le\sqrt{de}\le\sqrt{j!}\), with
\[
\log(1/\eta_j)=\left(\frac{1}{2\log 2}+o(1)\right)(\log j)^2
\]
(as in display (1) of Hughes). For a middle gap, reflect it if its geometric midpoint exceeds \(\sqrt{k!}\). The resulting midpoint is at least the cutoff \(k\) and at most \(\sqrt{k!}\). The chosen \(j\) then satisfies \(j\log j\ge2\log k\), hence \(\log j\ge\log\log k-O(\log\log\log k)\), uniformly for the middle gaps. This gives their ratio-excess upper bound \(\exp[-(1/(2\log 2)-o(1))(\log\log k)^2]\). In (6) use this mesh with any fixed \(1<\beta<\alpha\); the infinite edge tail is directly \(O_\alpha(k^{1-\alpha})\). Choosing \(\beta\) sufficiently close to 1 proves the stronger factorial error. No analogous rate for the capped least common multiples is claimed.

## 5. Sharpness and a missing-divisor penalty

Fix \(R\in\mathcal D_{\mathbf a}\) and \(n\in\mathcal D_{\mathbf a}\) with \(n>R^2\). Refine the divisor partition of \([0,\log n]\) by inserting logs of **every** \(s_j\le R\) and reflected points \(\log(n/s_j)\), whether or not these numbers are divisors. The refined low edge is exactly the log-list of these \(s_j\): no other divisor of \(n\) can lie there because the exponent caps hold. The reflected edge has the same gaps. Superadditivity shows the refined total cost is no greater than the initial total; all middle costs are nonnegative. Hence
\[
\sum_i f(u_i)\ \ge\ 2\sum_{s_{j+1}\le R} f(w_j).
\]
Letting \(R\to\infty\) proves the lower bound in (2); the upper bound follows by taking \(C_{\mathbf a}(x)\), which tends to infinity and stays within the caps.

For \(m>1\) in \(\mathcal D_{\mathbf a}\), write \(m^-<m<m^+\) for its two neighbors. If \(m\nmid n\), the same refinement can omit \(m\) and \(n/m\), which were absent already. With \(R\ge m^+\), this adds twice the positive cost
\[
g(\log (m^+/m^-))-g(\log(m/m^-))-g(\log(m^+/m))
\]
under strict superadditivity. Holding \(m\) fixed and letting \(R\to\infty\) proves the stated necessity for an optimizing sequence. The local divisibility condition by itself is not sufficient: one can multiply each \(\operatorname{lcm}(1,\ldots,k)\) by a prime larger than its square and create an enormous middle gap.

For (3), \(g(t)=(e^t-1)^\alpha\) or \(g(t)=e^t-1-t\) is strictly convex with \(g(0)=0\), hence strictly superadditive for positive increments. In the second case
\[
\sum_{j=1}^{J} f(1/j)=H_J-\log(J+1)\longrightarrow\gamma.
\]
Also \(\sum_i\log(1+u_i)=\log n\) and there are \(\tau(n)-1\), not \(\tau(n)\), gaps. These two facts give the subtraction constant \(-1\) in (3).

## 6. Checks, scope, and references

As finite checks only, enumerate \(7\le x\le31\) and every cap profile on \(p\le x\) truncated at \(\max\{e:p^e\le x\}\). Keep the 267 profiles satisfying \(BT^2<P\). Divisor lists from products of prime powers and the initial allowed integers from direct tests of the caps agreed; 4,723 low-edge pairs matched their reflected ratios by exact reduced fractions. Exact cross multiplication checked 482,911 middle gaps against the maximum middle gap of the corresponding primorial. The \(\beta=2\) total-cost inequality was also checked numerically for those 267 profiles. These calculations are not premises of the asymptotic argument.

The lower-envelope conclusions concern fixed cap profiles admitting all primes at exponent one, not arbitrary exclusions of primes. The convergence estimate concerns the displayed sequences; it is not a claim about generic integers, and the rate is not asserted optimal.

- P. Erdős, [*Some problems and results on additive and multiplicative number theory*](https://www.renyi.hu/~p_erdos/1981-33.pdf), in *Analytic Number Theory* (Philadelphia, 1980), 171–182, 1981, p. 171, (1.1)–(1.2). The problem is catalogued as [Erdős 1099](https://www.erdosproblems.com/1099).
- M. D. Vose, [*Integers with consecutive divisors in small ratio*](https://doi.org/10.1016/0022-314X(84)90107-0), *J. Number Theory* 19 (1984), 233–238. Vose proved boundedness along an infinite sequence; the boundedness statement has a [formal proof record](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1099.lean).
- G. Tenenbaum, [*Sur un problème extrémal en arithmétique*](https://doi.org/10.5802/aif.1083), *Ann. Inst. Fourier* 37 (1987), no. 2, 1–18, and its 2000 corrigendum, available together in the [author's copy](https://tenenb.perso.math.cnrs.fr/PPP/pb-extr.pdf). Théorème 1 contains the three classical boundedness results; (5), Théorème 3 and the factorial argument supply the mesh used here. The endpoint constants, lower envelopes and weighted convergence above are deductions from that stronger published input.
- D. Berend and J. E. Harmse, [*Gaps between consecutive divisors of factorials*](https://doi.org/10.5802/aif.1348), *Ann. Inst. Fourier* 43 (1993), 569–583, Theorem 2; and S. D. Hughes, [*Sums of distinct divisors of factorials*](https://arxiv.org/html/2609.10902v1), 2026, Theorem 2, display (1) and Corollary 3. These give the stronger factorial middle-mesh input, not the endpoint spectrum or optimization.
