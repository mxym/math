# Stability of nonzero levels near \(1/e\) for completely additive functions

The sharp supremum \(1/e\) is classical. This note gives a short proof and a quantitative characterization of near extremizers.

## Statement

Let \(f:\mathbb N\to\mathbb R\) satisfy \(f(ab)=f(a)+f(b)\) for every \(a,b\), and fix a level \(c\ne0\). Let \(\rho_f(c)\) denote the natural density of \(\{n:f(n)=c\}\). Define
\[
 s=\sum_{p:f(p)=c}\frac1p,\qquad
 R=\sum_{p:f(p)\notin\{0,c\}}\frac1p+\sum_{p:f(p)=c}\frac1{p^2}.
\]
With absolute constants, uniformly in each fixed \(f,c\),
\[
 \frac1e-\rho_f(c)\asymp\min\{1,\ (s-1)^2+R\}.
 \tag{1}
\]
If one of the indicated reciprocal sums diverges, the expression in braces is taken to give 1. In particular, a sequence of fixed function-level pairs \((f_j,c_j)\) approaches the supremum in its natural densities if and only if \(s_j\to1\) and \(R_j\to0\), where each natural density is taken first for the fixed pair. For each fixed \(f\), even the largest nonzero atom has limiting density strictly less than \(1/e\).

## Prime model and the classical diffuse case

If \(\sum_{p:f(p)\ne0}p^{-1}=\infty\), the arithmetic concentration function has maximal atom \(o(X)\) on \([1,X]\), by P. Erdős, *On the distribution function of additive functions*, Theorem IV. An exact level is contained in every fixed interval of arbitrarily small width, so the conclusion of that theorem applies uniformly to all exact levels. Thus \(\rho_f(c)=0\), in accord with (1).

Otherwise the law of \(f(n)\) for uniform \(n\le X\) tends in total variation to \(\sum_p f(p)V_p\), where \(V_p\) are independent with \(\Pr(V_p=k)=(1-1/p)p^{-k}\) for \(k\ge0\). To see this without any moment bound on the sizes \(f(p)\), for finitely many primes first truncate their valuations at a fixed finite level, count by CRT, and then remove the valuation cutoffs since \(\Pr(p^k\mid n)\le p^{-k}\). Adding the other active primes changes either variable with probability at most \(\sum_{p>P:f(p)\ne0}1/p\), uniformly in \(X\) and also in the product model by the union bound. This tends to zero. Total variation convergence preserves each level mass and the supremum of nonzero masses.

For each prime the geometric law is exactly a sum \(\sum_{k\ge1}kN_{p,k}\), with independent Poisson \(N_{p,k}\) of means \(p^{-k}/k\), since its generating function equals
\[
 \exp\!\left(\sum_{k\ge1} \frac{p^{-k}}{k}(z^k-1)\right)=\frac{1-1/p}{1-z/p}.
\]
Over all active primes the total rate is finite, as \(-\log(1-1/p)\le2/p\). Thus the limiting real variable has the compound Poisson law with jump intensities \(\Lambda=\sum_{p:f(p)\ne0}\sum_{k\ge1}(p^{-k}/k)\delta_{k f(p)}\). In particular its positive part of the jump process \(U\) and the magnitude \(V\) of its negative part are independent compound Poisson sums of strictly positive jumps, and the law is that of \(U-V\). All distributions in use have countable support. Reflect \(f,c\) together if necessary to assume \(c>0\).

## Universal nonzero atom and stability in the Poisson model

For a positive-jump compound Poisson sum with rate \(\lambda\), let \(J_1,J_2,\ldots\) be successive independent jumps. Along each jump sequence, the partial sums are strictly increasing, so for any fixed \(x>0\) they equal \(x\) at most once. The maximum over rates of the \(k\)-th Poisson probability (\(k\ge1\)) is \(e^{-k}k^k/k!\), at rate \(k\). These maxima strictly decrease with \(k\), because the ratio from \(k\) to \(k+1\) is \(e^{-1}(1+1/k)^k<1\). Thus the absolute bound for \(k\ge2\) is \(b=2e^{-2}\), whereas that for \(k=1\) is \(m=e^{-1}\).

Writing \(q=\lambda e^{-\lambda}\), the disjointness of the sample path events gives precisely
\[
 \Pr(U=x)\le q\Pr(J_1=x)+b(1-\Pr(J_1=x))\qquad(x>0)
 \tag{2}
\]
when \(U\) has positive rate \(\lambda\). This follows by isolating the \(k=1\) term and making the sum of probabilities over all \(k\ge2\) at most \(1-\Pr(J_1=x)\), not by comparing each term independently then summing infinitely without control. If \(\lambda=0\), the nonzero-atom upper bound is trivial. In particular every nonzero atom of either positive jump sum has mass at most \(m\). Conditioning on independent \(V\) then gives this bound for \(\Pr(U-V=c)\) at any \(c>0\); the conditional target \(c+V\) is always strictly positive. By reflection this also bounds negative target atoms.

Now let \(\Delta=m-\Pr(U-V=c)\) and assume \(\Delta\) is a sufficiently small absolute constant; the converse bound below does not have this assumption. Take \(\lambda=\lambda_+\) in (2) and write \(\lambda_-\) for the rate of \(V\). Since \(q\le m\), \(b<m\), and \(\Pr(U-V=c)>b\), one has \(q\ge m-\Delta\) and \(q>b\). Uniqueness and nondegenerate curvature of the maximum of \(\lambda e^{-\lambda}\) at 1 gives \(|\lambda_+-1|=O(\sqrt\Delta)\). Averaging (2) over \(V\) and allowing \(q\le m\) shows that
\[
 \Pr(J_1-V=c)\ge1-\varepsilon,\qquad \varepsilon=\Delta/(m-b).
\]
Here \(J_1\) is independent of \(V\). Choose a point \(v_0\) in the countable support of \(V\) where \(\Pr(J_1=c+v_0)\) is maximal (a positive supremum for atoms is attained), which is at least \(1-\varepsilon\). All other atoms of \(J_1\) have total mass at most \(\varepsilon\). Hence
\[
 1-\varepsilon\le\Pr(J_1-V=c)\le \Pr(V=v_0)+\varepsilon(1-\Pr(V=v_0)).
\]
Therefore \(\Pr(V=v_0)\ge1-\varepsilon/(1-\varepsilon)\). For sufficiently small \(\Delta\) this exceeds \(m\), so \(v_0=0\) by the nonzero-atom upper bound for \(V\). Strict positivity of jumps then gives \(\Pr(V=0)=e^{-\lambda_-}\), hence \(\lambda_-=O(\Delta)\). Also \(J_1\) assigns mass \(1-O(\Delta)\) to \(c\): the total positive rate not at \(c\) is \(O(\Delta)\). This separates a shifted large target jump from genuine concentration at the target.

## Translating the rates and the reverse inequality

For a prime with \(f(p)>0\) but \(f(p)\ne c\), the \(k=1\) mark contributes \(1/p\) to the positive rate not at \(c\). For a prime with \(f(p)=c\), its \(k=2\) mark contributes \(1/(2p^2)\) to that same rate. If \(f(p)<0\), it contributes at least \(1/p\) to the negative rate. Counting only these marks already proves \(R=O(\Delta)\). Other positive marks at \(c\), e.g. when \(f(p)=c/k\) for some \(k\ge2\), do not undermine the necessary bound: that prime also has its first mark of weight \(c/k\ne c\), which is charged. Finally \(0\le\lambda_+-s\le2R\), bounding all higher \(k\) on \(f(p)=c\) by \(2/p^2\) and the total rate on other positive primes by \(2/p\). Thus \((s-1)^2+R=O(\Delta)\) for all sufficiently small \(\Delta\).

In reverse, let the selected marks be exactly \(k=1\) at primes with \(f(p)=c\). Their rate is \(s\), and the total rate \(r_{\rm rest}\) of every other mark is at most \(2R\) by the same geometric bound. Exactly one selected mark and no other marks gives \(U-V=c\), so \(\rho_f(c)\ge s e^{-s-r_{\rm rest}}\). Therefore
\[
 m-\rho_f(c)\le (m-se^{-s})+se^{-s}(1-e^{-r_{\rm rest}})
 \ll(s-1)^2+R.
\]
The rate error is bounded by \(r_{\rm rest}\) and \(m-se^{-s}\ll(s-1)^2\) by Taylor near 1 and boundedness away from it. To finish (1), if \(\Delta\) is larger than the fixed cutoff the lower bound by a multiple of \(\min(1,(s-1)^2+R)\) is automatic; if \((s-1)^2+R\ge1\) the upper bound is likewise automatic. A fixed sparse function cannot attain \(m\) at nonzero \(c\): equality would force \(s=1,R=0\), but \(s=1\) requires at least one prime with weight \(c\), adding a positive \(p^{-2}\) to \(R\). If the supremum of its nonzero masses is positive it is attained, since a probability distribution has only finitely many atoms above any positive threshold. Combined with the TV convergence, this gives the strict fixed-function bound on the limiting maximum.

## Prior work, scope, and simple counterexamples to wrong extensions

- [Erdős–Ruzsa–Sárközy, *On the number of solutions of \(f(n)=a\) for additive functions*, Acta Arith. 24 (1973), 1–9](https://doi.org/10.4064/aa-24-1-1-9), Theorems 2–4 and the sentence after Theorem 4. They prove existence of the limiting maximum, give primorial-type examples approaching \(1/e\), and explicitly assert their always-\(\le1/e\) result, omitting the proof. We credit that result; the quantified two-sided deficit is the extra assertion here. For the divergent reciprocal case see [P. Erdős, *On the distribution function of additive functions*, Ann. of Math. 47 (1946), Theorem IV](https://www.renyi.hu/~p_erdos/1946-06.pdf), also cited in the 1973 proof.
- This is a statement about fixed functions, not uniform counting while \(f\) varies with \(X\): take \(f_X(p)=1\) for \(\sqrt X<p\le X\) and \(0\) elsewhere. For \(n\le X\) there can be at most one such prime, counted once. By Mertens and the prime count error the fraction with \(f_X(n)=1\) tends to \(\log2>1/e\), while the natural density for each fixed \(f_X\) has the stated bound.
- The condition \(c\ne0\) is essential (the zero function saturates the zero-level density at 1). Complete additivity is also essential: \(f(n)=1_{\{2\mid n\}}\) is additive on coprime products and its level 1 has density \(1/2\). This is not a result about distinct-factor equal-product sets in Erdős #786; the representation by a completely additive level would require repetitions allowed. No claim on their extremal density.

For a finite cross-check only, thirty signed finite-prime models and nonzero levels were counted by exact rational convolution with a geometric tail bound. Those checks are not used in the proof.
