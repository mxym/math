# Exact output-conditioned cost in Kalai's factored-integer sampling theorem

This is an audit of a published sampling theorem and of its cost on a declared probability space. The input is a **bound**, not an integer whose factors are requested. No procedure for recovering factors of a supplied integer is given.

## 1. Input, output, and the exact counting convention

[Kalai, *Generating Random Factored Numbers, Easily*, Journal of Cryptology 16 (2003), 287–289](https://doi.org/10.1007/s00145-003-0051-5), [article PDF](https://mit6875.github.io/FA23HANDOUTS/adam-kalai-generating-factored-numbers.pdf), has input $N$ and a fresh uniform output $M\in[1,N]$ together with the factors of $M$. [Bach's earlier theorem](https://doi.org/10.1137/0217012) uses the interval $(N/2,N]$ and has a different call bound. Neither theorem starts with a supplied uniform (let alone worst-case) integer to be factored. Even for exact uniform output, a fixed label $m$ has probability $1/N$ per finished sample; among $d$ independent finished samples, its chance of appearing is $1-(1-1/N)^d\le d/N$. That is a property of these samples, not a complexity lower bound for other algorithms.

We analyze the original full-list probability model, with exact primality labels and all visits before the terminal 1 included. A trial is one complete list and its acceptance decision. Kalai proves that the counts $V_j$ of visits to $j\in\{2,\ldots,N\}$ in one list are independent, with
$$
 \Pr(V_j=v)=(1-1/j)j^{-v},\quad v\ge0.
$$
In particular $\Pr(V_j\ge1)=1/j$ while $\mathbb E V_j=1/(j-1)$. Set $\mu_N=\prod_{p\le N}(1-1/p)$ over primes. Each trial succeeds with probability $\mu_N$, and the joint probability of trial success with output label $m$ is $\mu_N/N$. The accepted attempt is counted in the mean $1/\mu_N$; the mean number of failed trials is $(1-\mu_N)/\mu_N$.

In the article's call-count paragraph the probability $1/j$ counts whether a value is seen, not its repeated visits. One charge per distinct visited $j\ge2$ per trial has mean $H_N-1$ per trial; charging every visit $j\ge2$ has mean $H_{N-1}$. Counting the terminal 1 contributes one more charge per trial if chosen. These differ by bounded amounts per trial and give the same leading mean $\sim e^\gamma(\log N)^2$ for total charges, recorded also by [Brent's slides on the sampler](https://maths-people.anu.edu.au/brent/pd/multiplication-HK.pdf), “The expected running time.” They are not interchangeable at the centered fluctuation scale below.

These are call counts, not wall time. For $B=\operatorname{bitlen}(N)$, an exact primality decision at a candidate of at most $B$ bits can be charged its unconditional worst-case $\widetilde O(B^{15/2})$ cost from [AKS, Theorem 5.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p12.pdf). Thus the total expected primality bit cost is at most $\widetilde O(B^{19/2})$ in that specific exact implementation model. The other arithmetic has a polynomial expected bit bound even with full products in failed trials: if a trial has $C$ nonterminal visits, its product uses $O(B(C+1))$ bits and $C$ grade-school multiplications by $B$-bit numbers cost $O(B^2(C+1)^2)$. We have $\mathbb E C^2=O(B^2)$, so over all trials the expected product cost is $O(B^5)$. Exact uniform integer draws and the bounded rational acceptance probability use $O(B)$ expected bits and polynomial work per draw. This is an expected bound on a sampler with input bound $N$, neither a pathwise bound nor an algorithm on a specified output $m$. The results below concern deterministic charges for exact labels; replacing them by a probabilistic label test is a different output guarantee.

## 2. The exact conditional law for arbitrary deterministic charges

Fix nonnegative weights $w_j$ for $2\le j\le N$. Write $U=\sum_{j=2}^N w_j V_j$ for the cost in a single trial, $T$ for the total up to and including success, and $K$ for the number of failed trials. Set
$$
 \kappa(m)=\sum_{p\le N}w_p\,v_p(m),\qquad
 m_N=\sum_{j=2}^N\frac{w_j}{j-1},\qquad
 \bar\kappa=N^{-1}\sum_{m=1}^N\kappa(m).
$$
Here the $v_p(m)$ are mathematical labels in the finite probability law; they are not computed from an unknown input.

For $s\ge0$, let
$$
 g_j(s)=\frac{1-1/j}{1-e^{-s w_j}/j},\quad
 G(s)=\prod_{j=2}^N g_j(s),\quad
 H(s)=\prod_{\substack{2\le j\le N\\j\ \mathrm{composite}}}g_j(s),\quad
 P(s)=\frac1N\sum_{m=1}^N e^{-s\kappa(m)}.
$$
For $0\le u\le1$,
$$
 \mathbb E[e^{-s T}u^K\mid M=m]
  =\frac{\mu_N\,H(s)e^{-s\kappa(m)}}
         {1-u\big(G(s)-\mu_N H(s)P(s)\big)}.                 \tag{1}
$$
In particular, **$(T-\kappa(M),K)$ is exactly independent of $M$**, and
$$
 \mathbb E[T\mid M=m]=\frac{m_N}{\mu_N}+\kappa(m)-\bar\kappa . \tag{2}
$$
The same independence statement holds jointly for any finite family of charges that are sums over the occupancies of single states: subtract from the successful trial the corresponding deterministic prime contributions.

To prove this, the composite occupancy vector in a trial is independent of its prime vector and the acceptance decision. At success with label $m$, the prime vector is fixed, and the composite vector retains its unconditional law. The unnormalized failure transform is $G(s)-\mu_NH(s)P(s)$. Independent trials give a geometric sum, normalized by $\Pr(M=m)=1/N$, which yields (1). Equivalently, sample $K$ geometrically on the failed-trial count convention, then use $K$ iid failure costs and an independent ordinary composite cost from the final list. This is a representation of the law, not a different sampling prescription. Every trial that is attempted has the unconditional mean cost $m_N$ because earlier failures alone determine whether it is attempted. Consequently the total mean is $m_N/\mu_N$. The exact shift gives (2).

## 3. Mixed fluctuations for bit-length-type charges

Fix a real $\alpha\ge0$, set $L=\log N$ with natural logarithms, and consider $w_j=(\log j)^\alpha$. With $E$ a mean-one exponential random variable, $Z$ a standard normal independent of $E$, and $\gamma$ Euler's constant, put $A=e^\gamma E$. Then
$$
 \left(\frac K L,\frac{T-\kappa(M)-(K+1)m_N}{L^{\alpha+1}}\right)
 \ \Longrightarrow\
 \left(A,\sqrt{\frac{A}{2\alpha+1}}\,Z\right).              \tag{3}
$$
The convergence is unchanged conditional on **any** sequence of output labels $m\le N$, since the centered vector is exactly label-independent. In particular the first-order normalized total $T/L^{\alpha+2}$ tends to $A/(\alpha+1)$ uniformly over the conditioning labels. These assertions are about weighted visits, not a matching asymptotic for the runtime of a specific primality subroutine.

Here is the proof, including the failure conditioning. The unconditional single-trial mean and variance satisfy
$$
 m_N\sim\frac{L^{\alpha+1}}{\alpha+1},\qquad
 v_N=\sum_{j=2}^N w_j^2\,\frac{j}{(j-1)^2}
       \sim\frac{L^{2\alpha+1}}{2\alpha+1}.
$$
Integral comparison of $\sum(\log j)^c/j$ proves both asymptotics; the differences of the displayed denominators from $1/j$ give converging error sums. For $j\ge2$, the geometric visit count has fourth centered moment $O(1/j)$ (expand its geometric series with common tail ratio at most $1/2$). Independence therefore gives $\mathbb E[(U-m_N)^4]=O(L^{4\alpha+2})$.

The prime contribution to the unconditional mean is $O(L^\alpha\log\log N)$, by $\sum_{p\le N}1/p=O(\log\log N)$, itself a consequence of the Mertens product formula. Under uniform $M$, $\mathbb E\Omega(M)=O(\log\log N)$ and $\mathbb E\Omega(M)^2=O((\log\log N)^2)$, where $\Omega=\sum_p v_p$. Indeed, $\Pr(p^a\mid M)\le p^{-a}$; for two different primes use the bound $(p^a q^b)^{-1}$, and for the same prime the sum is at most $\sum_{k\ge1}(2k-1)p^{-k}=O(1/p)$. Hence $\bar\kappa=O(L^\alpha\log\log N)$ and $\mathbb E\kappa^2=O(L^{2\alpha}(\log\log N)^2)$.

Let $F$ denote the cost conditioned on failure, with mean $m_f$, and let $C_*$ be the unconditioned composite part. The success cost has law $C_*+\kappa(M)$, with independent terms. It follows that
$$
 m_f-m_N=O(\mu_N L^\alpha\log\log N),\qquad
 \operatorname{Var}(F)\sim v_N,\qquad
 \mathbb E[(F-m_f)^4]=O(L^{4\alpha+2}).
$$
For the variance, the contribution subtracted from $\mathbb E[(U-m_N)^2]$ is $\mu_N$ times the corresponding success moment, which is $O(L^{2\alpha+1}+L^{2\alpha}(\log\log N)^2)$ before multiplication by $\mu_N$. The shift from $m_N$ to $m_f$ is lower order. The fourth-moment bound follows by conditioning the unconditional bound on an event of probability $1-\mu_N$ and shifting the center.

The final composite cost minus its mean is negligible after division by $L^{\alpha+1}$. Its mean differs from $m_N$ by $O(L^\alpha\log\log N)$. Also $K=O_{\Pr}(L)$ and $\mu_N L\to e^{-\gamma}$, so centering the failure costs at $m_N$ instead of $m_f$ changes the normalized sum by $o_{\Pr}(1)$. Taylor expansion at any fixed real $\theta$ shows
$$
 \mathbb E e^{i\theta(F-m_f)/L^{\alpha+1}}
   =1-\frac{\theta^2}{2(2\alpha+1)L}+o(L^{-1});
$$
the third absolute moment divided by $L^{3\alpha+3}$ is $O(L^{-3/2})$ by the fourth-moment bound. Summing the characteristic functions over the independent geometric $K$ gives the joint limit transform
$$
 \frac{1}{1+e^\gamma\big(\theta^2/[2(2\alpha+1)]-iz\big)}
$$
at $(z,\theta)$. This is the law in (3). Finally $\sup_{m\le N}|\kappa(m)|=O(L^{\alpha+1})$, which proves the uniform first-order claim.

For $\alpha=0$ the subtraction of $\kappa(M)=\Omega(M)$ in (3) matters to conditional second-order limits. At $m=1$ it is zero; at $m=2^{\lfloor\log_2 N\rfloor}$ it contributes a shift tending to $1/\log 2$ after scaling by $L$. By contrast for a uniform output it is $o_{\Pr}(L)$. Thus deleting this recentering gives the same limit under random output but not uniformly over output labels.

## 4. A cost-convention discrepancy at the same fluctuation scale

For unweighted charges let $D$ be total repeated visits within trials, counting only visits after the first to the same value in that trial. This is the difference between the two call-count conventions in §1, not a claim about an implementation. Then
$$
 \frac{D-(\Omega(M)-\omega(M))}{L}-\frac K L\ \longrightarrow\ 0
       \quad\text{in probability, uniformly conditional on }M=m . \tag{4}
$$
Here $\omega$ counts distinct primes. In one unconditioned trial, each repetition count $(V_j-1)_+$ has first moment $1/[j(j-1)]$ and second moment $O(j^{-2})$. Thus the total repetition mean is $1-1/N$ and its variance is bounded. The success-conditioned total consists of a composite part of bounded second moment and the deterministic mark $\Omega(M)-\omega(M)$; its mean averaged over uniform $M$ is bounded because $\sum_p\sum_{a\ge2}p^{-a}<\infty$. Consequently each failure trial has repetition mean $1+o(1)$ and bounded variance. Conditional on $K$, the centered sum of the failed-trial repetitions has variance $O(K)$; divided by $L$ it vanishes in probability. The successful composite repetitions are also negligible at scale $L$, independently of the accepted label. This proves (4). In particular an $O(1)$ difference in the charge convention per trial can survive a second-order normalization over $\Theta(L)$ trials.

## 5. Checks and scope

Fixed finite occupancy fixtures used exact rationals. Direct enumeration of 21,325 bounded-cost list terminations at declared bounds $2,\ldots,8$ and three integer weight functions agreed with the geometric-product single-trial law, 105 marked success rows, 420 marked rows through three preceding failures, and 105 conditional mean formulas. The termination enumeration compares only coefficients through cost 9; coefficients below this bound are exact because every nonterminal visit in the fixtures has positive cost. The limit proofs do not rely on those checks.

This note does not optimize the sampler, address early truncation or cross-trial caching, promise exact output under false primality labels, or give a workflow for any integer chosen as a target.
