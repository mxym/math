# Pathwise Poisson approximation for the upward von Mangoldt chain

Alexeev, Barreto, Li, Lichtman, Price, Shah, Tang and Tao introduced the upward von Mangoldt divisibility chain in [Primitive sets and von Mangoldt chains, Example 2.11 and §9](https://arxiv.org/html/2605.00301v1). They use it to prove the limsup chain-growth statement of Erdős–Sárközy–Szemerédi #1217. Their §10.2 describes a coupled family of zeta-distributed random integers. Here we use that family to obtain a whole-path approximation for the counting function of the upward chain. We also distinguish two different deterministic substrates for its lower growth: finite deleted doubly harmonic mass suffices, but natural density one does not.

For \(n>1\) put
$$
\nu(n)=\log n\int_1^\infty\frac{n^{-s}}{\zeta(s)}\,ds,
\qquad \nu(1)=1.
$$
Let \(1=N_0<N_1<\cdots\) be the upward chain whose nonzero transitions have the form
$$
P(n,nq)=\frac{\nu(nq)}{\nu(n)}\,\frac{\Lambda(q)}{\log(nq)}
\qquad(q\ge 2).
$$
The weights are invariant for the downward chain, so these probabilities sum to one (also proved by the clock representation below). Write
$$
C(x)=\#\{j\ge1:N_j\le x\},\qquad u=\log\log x,
$$
omitting the starting point \(1\).

**Theorem.** There exists a coupling with a single rate-one Poisson process \(\Pi\) such that, almost surely, for all sufficiently large real \(x\),
$$
C(x)=\Pi(u)+O(\log u).                                         \tag{1}
$$
Consequently \(C(x)/u\to1\) almost surely, \((C(x)-u)/\sqrt u\) converges in distribution to \(\mathcal N(0,1)\), and
$$
\limsup_{x\to\infty}\frac{C(x)-u}{\sqrt{2u\log\log u}}=1,\qquad
\liminf_{x\to\infty}\frac{C(x)-u}{\sqrt{2u\log\log u}}=-1
\quad\text{almost surely}.                                    \tag{2}
$$
The error in (1) is a pathwise counting error, not equality in law of the counts. No approximation of individual deterministic primes or of the Poisson process at the original integer scale is involved.

## 1. From the zeta clocks to the precise path

Use the clocks from [Alexeev et al., §10.2](https://arxiv.org/html/2605.00301v1#S10.SS2): \(E_{p,k}\) are independent exponential variables of rate \(\log p\), indexed by primes \(p\) and \(k\ge1\). At \(s>1\) let \(e_{p,s}\) be the length of the leading run of clocks at least \(s\), and \(Z_s=\prod_p p^{e_{p,s}}\). The independent geometric exponents give
$$
\mathbb P(Z_s=n)=\frac{n^{-s}}{\zeta(s)}.
$$
For every fixed \(s_0>1\), only finitely many active primes occur for \(s\ge s_0\), almost surely, because \(\sum_p p^{-s_0}<\infty\). All these prime exponents are finite. There are almost surely no ties between any two clocks. Thus \(Z_s\) is piecewise constant with finitely many jumps on \([s_0,\infty)\), and eventually equals \(1\) as \(s\to\infty\). As \(s\downarrow1\) it tends to infinity almost surely: the independent first clocks exceed \(1\) with probabilities \(1/p\), whose sum diverges.

In the increasing-\(s\) direction, the clock path is the continuous-time downward chain. Start at any deterministic \(s_0>1\). Given \(e_{p,s_0}=k\), the first \(k\) clocks for that prime have survived, while clock \(k+1\) has failed. The first \(k\) remaining lifetimes are independent exponentials of rate \(\log p\), also independent across primes. At their next failure, the surviving clocks which still affect the state retain the same independence and rates by exponential memorylessness; the others can never affect the state again while \(s\) increases. Therefore at \(n\) the total exit rate is \(\sum_p v_p(n)\log p=\log n\), and there is one active clock of rate \(\log p\) whose failure divides by \(p^a\), for each \(1\le a\le v_p(n)\). The jump probabilities are
$$
P_\downarrow(n,n/q)=\Lambda(q)/\log n,\qquad q\mid n,\quad q>1.
$$
These assertions concern the path at jumps; one may use the right-continuous version when increasing \(s\).

For \(n>1\) the probability of visiting \(n\) is \(\nu(n)\): after first visiting \(n\) the mean holding time is \(1/\log n\), and the expected occupation time is \(\int_1^\infty \mathbb P(Z_s=n)\,ds\). Formally, establish the equality of occupation time and hitting probability divided by \(\log n\) on \([s_0,\infty)\) by the Markov property and the exponential holding time, then take \(s_0\downarrow1\) by monotone convergence. A strictly decreasing path visits \(n\) on at most one time interval.

Read the visited states backwards, starting at \(1\). For a proposed finite prefix \(1=n_0,\ldots,n_k\) of that reversed state sequence, the probability equals
$$
\nu(n_k)\prod_{i=1}^{k}P_\downarrow(n_i,n_{i-1}).
$$
Indeed the event is exactly a visit to \(n_k\) followed, in increasing \(s\), by the specified downward suffix all the way to \(1\). Formally this suffix formula again holds first on the event of a visit in \([s_0,\infty)\). Substituting the prescribed \(P\) telescopes the same expression to \(\prod_{i=1}^kP(n_{i-1},n_i)\). Since a.s. the reversed sequence is infinite, this identifies its law with the stated upward chain, not merely its individual-state hitting probabilities.

## 2. Poisson times on the full clock path

Set \(s(t)=1+e^{-t}\) for \(t\in\mathbb R\) and let \(J(t)\) count all nontrivial states visited by the time the increasing-\(t\) path reaches \(Z_{s(t)}\). This path starts at \(1\) for sufficiently negative \(t\). Each prime produces at most one first arrival, from its clock \(E_{p,1}>1\), with probability \(q_p=1/p\). The arrivals are independent across primes. Extra jumps of a prime after its appearance are bounded in number, even over the whole path, by the total number of exponent copies of order \(k\ge2\) that are ever active. The expected total of these copies is
$$
\sum_p\sum_{k\ge2}\mathbb P(E_{p,1}>1,\ldots,E_{p,k}>1)
  =\sum_p\sum_{k\ge2}p^{-k}<\infty.
$$
In particular the difference between \(J(t)\) and the first-arrival counting process is bounded simultaneously over all \(t\), by a finite random variable. This accounts for prime powers even when one jump covers multiple exponent copies.

Here is a pathwise version of the rare-event coupling, in the spirit of the classical [Le Cam Poisson-binomial approximation](https://doi.org/10.2140/PJM.1960.10.1181). For each prime independently, couple a Bernoulli count of mean \(q_p\) with an independent-across-primes Poisson count of mean \(q_p\). Given agreement at one, take an identical arrival mark for the two counts; every Poisson mark has the conditional law of the first-arrival time given \(E_{p,1}>1\) and is independent of its Poisson count. For concreteness, when the Poisson count is positive let the Bernoulli count be one and give it the first **labelled** mark, not the earliest mark. When the Poisson count is zero, set the Bernoulli count to one with conditional probability \((q_p-1+e^{-q_p})/e^{-q_p}\), using a fresh mark in that case. Then add the inactive first-clock realization conditional on \(E_{p,1}\le1\) when the Bernoulli count is zero, and sample the higher clocks independently. This realizes the original joint law of the clock family. A discrepancy for prime \(p\) requires a Poisson count at least two or a Bernoulli mark added when its Poisson count is zero. The sum of these probabilities is \(O(\sum_p q_p^2)<\infty\), so only finitely many primes disagree anywhere on the time line, almost surely.

The superposed Poisson marks form a Poisson point process with cumulative intensity
$$
\mu(t)=\sum_p p^{-1-e^{-t}},
$$
because the cumulative probability of one actual first mark by \(t\) is \(p^{-s(t)}\). The sum converges for each finite \(t\), and \(\mu\) is continuous and strictly increasing, going from zero to infinity. The Euler product and the pole of \(\zeta\) give
$$
\mu(t)
=\log\zeta(1+e^{-t})-\sum_p\sum_{k\ge2}\frac{p^{-k(1+e^{-t})}}k
=t+O(1)\qquad(t\to\infty).
$$
The double series is bounded absolutely by its value at \(s=1\). Countable superposition and the deterministic time change therefore give a single rate-one Poisson process \(\Pi\), on the coupled space, such that
$$
\sup_{t\in\mathbb R}|J(t)-\Pi(\mu(t))|<\infty\quad\text{almost surely}.  \tag{3}
$$
The supremum bound follows by adding the finitely many extra prime-power jumps and the finitely many discrepant marks (including all marks of a discrepant prime if necessary).

## 3. Replacing the clock time by the size threshold

Write \(G(t)=\log\log Z_{s(t)}\), with value \(-\infty\) when the state is \(1\). It is nondecreasing. For integers \(j\ge2\) the zeta distribution, the simple pole at one, and Markov's inequality give
$$
\mathbb P\big(G(j)>j+3\log j\big)
 \le \frac{-\zeta'(1+e^{-j})/\zeta(1+e^{-j})}{e^j j^3}
 \ll j^{-3}.
$$
For the lower tail, use \(\sum_{n\le y} n^{-s}\le1+\log y\) when \(s>1\), to get
$$
\mathbb P\big(G(j)<j-3\log j\big)
 \le \frac{1+e^j j^{-3}}{\zeta(1+e^{-j})}\ll j^{-3}+e^{-j}.
$$
By Borel–Cantelli and monotonicity between consecutive integers,
$$
G(t)=t+O(\log t)
$$
for all sufficiently large real \(t\), with an absolute coefficient in the bound and a random starting point. Choose a sufficiently large absolute \(M\). For large \(u=\log\log x\), the states at \(t_-=u-M\log u\) and \(t_+=u+M\log u\) lie strictly below and above \(x\), respectively. Their jump counts bracket \(C(x)\). By (3) and \(\mu(t)=t+O(1)\), this brackets \(C(x)\) between \(\Pi(u-B\log u)\) and \(\Pi(u+B\log u)\), up to a bounded random additive error for an absolute \(B\).

Almost surely, these Poisson increments are \(O(\log u)\) simultaneously for all large real \(u\). Indeed for a fixed integer \(j=\lfloor u\rfloor\), all those windows lie inside an interval of length \(O(\log j)\) with deterministic endpoints depending on \(j\). If \(X\) is its Poisson count and \(\lambda\le c_0\log j\) its mean, then \(\mathbb P(X>c_1\log j)\le\exp((e-1)\lambda-c_1\log j)\), summable for a large enough \(c_1\). Borel–Cantelli now proves (1). The law of large numbers and the central limit theorem for \(\Pi(u)\) transfer immediately. The [Hartman–Wintner law of the iterated logarithm](https://doi.org/10.2307/2371287) applied to the independent unit-time increments centered by one gives (2) at integer \(u\); interpolation by monotonicity and the same increment bound extends it to real \(u\). In particular the \(O(\log u)\) error is smaller than both fluctuation scales.

## 4. Two distinct lower-growth statements for prescribed sets

If \(A\subset\mathbb N\) satisfies
$$
\sum_{n\ge2,\ n\notin A}\frac1{n\log n}<\infty,
$$
then almost surely only finitely many chain states lie outside \(A\). Indeed \(\nu(n)\ll1/(n\log n)\): use \(\zeta(1+h)\gg 1/h\) for \(0<h\le1\) in the defining integral and bound \(1/\zeta\le1\) for \(h\ge1\). Thus the expected number of deleted states visited is finite. There is consequently an infinite chain in \(A\) with \(\#\{j:N_j\le x\}\sim\log\log x\), and the coupled random tail in \(A\) inherits (1) and (2). This conclusion uses a finite mass of deleted points, not just density one.

Conversely, for **any prescribed positive function** \(g(x)\to\infty\), there is a set \(A\) of natural density one such that every strictly increasing infinite divisibility chain \(D\subset A\) satisfies
$$
\liminf_{x\to\infty}\frac{\#(D\cap[1,x])}{g(x)}=0.               \tag{4}
$$
Take integer endpoints \(X_1\ge4\) and successively \(X_d>2X_{d-1}\) for \(d\ge2\), large enough that \(g(X_d)\ge d(1+\log_2 X_{d-1})\). Delete exactly the multiples of \(d\) in the block \((X_{d-1},X_d]\). For any \(M\), the blocks with \(d<M\) delete at most \(X_{M-1}\) points. The remaining blocks up to \(x\) delete at most \(x/M+O(\log x)\), by counting multiples in each truncated block and noting that there are \(O(\log x)\) blocks. This proves natural density one on letting \(M\to\infty\). For each \(d\ge2\) occurring in the chain, we have \(d\le X_{d-1}\), and every chain term following \(d\) is divisible by \(d\). The block for \(d\) therefore has no chain point. So the chain count at \(X_d\) is at most \(1+\log_2 X_{d-1}\), using that a strict divisibility chain grows by at least a factor of two per step. Along the infinitely many such \(d\) this proves (4). In particular \(g(x)=\log\log x\) gives a density-one obstruction to replacing the limsup in #1217 by a positive liminf. The original limsup theorem remains valid.

## Context and verification

The original [1966 paper of Erdős, Sárközy and Szemerédi](https://www.renyi.hu/~p_erdos/1966-09.pdf) and [Alexeev et al., Theorem 1.6, §9 and Remark 9.1](https://arxiv.org/html/2605.00301v1#S9) concern chain existence with limsup growth, including the difference between single-scale and infinite-chain statements. Alexeev et al. already supply the clock family, hitting weights, and upward transition law used here. Their Remark 8.1 involves a one-scale Poisson variable for small prime factors in a different estimate. [Tao's earlier zeta-distribution discussion](https://terrytao.wordpress.com/2013/09/21/the-poisson-dirichlet-process-and-large-prime-factors-of-a-random-number/) treats one-scale prime-factor point-process limits. The result here is a coupling across all size thresholds of the *count of visited chain states*, with an almost-sure error term; it is not a new formulation or proof claim for the existing limsup theorem. This note is a written research proof without external refereeing or formalization.
