# First acceptance depends on the candidate-order law

A scope audit of [Damgård–Landrock–Pomerance (1993)](https://doi.org/10.1090/S0025-5718-1993-1189518-9), [§4, equation (4.1)](https://crypto.cs.mcgill.ca/~crepeau/PDF/ASPUBLISHED/NUMBER%20THEORY/DLP93.pdf), and a finite probability result. Everything established below beyond the source uses arbitrary, synthetic labels. It does not search for primes or witnesses, give a factoring algorithm, or assess any implementation or real input.

The source's error probability is that the **first accepted candidate** is composite. This is not the probability that a fixed composite passes its test. The source assumes both fresh independent uniformly distributed candidate proposals and independent tests used to decide acceptance. Its conditional probability formula is exact under those hypotheses. [Brandt–Damgård](https://link.springer.com/chapter/10.1007/3-540-48071-4_26) is a separate analysis of actual incremental search with a finite cutoff and other variants. The circular model below is only an abstract comparison. It does not assert an error in either original paper, or transfer its bounds to any actual arithmetic ordering.

## 1. Three different experiments on the same labels

There are $P\ge1$ good labels, always accepted, and $C\ge0$ bad labels, with acceptance probabilities $a_1,\ldots,a_C$. Write $N=P+C$ and $\mu=\sum_i a_i$. In every experiment stop at the first accepted label and count $T$, the number of tests up to and including it. Cost here means only this count, not bit operations or the cost of sampling the proposal order. Let $R$ denote the probability that the returned label is bad.

* **Independent uniform proposals, with replacement and fresh trials.** Each step independently has probabilities $P/N$ of a good acceptance and $\mu/N$ of a bad one. The geometric sum gives $R_{\mathrm{iid}}=\mu/(P+\mu)$ and $\mathbb E T_{\mathrm{iid}}=N/(P+\mu)$. The error formula is the abstract version of the equality in DLP's (4.1).
* **Uniform random permutation.** Preassign each bad label an independent Bernoulli acceptance mark of parameter $a_i$, independently of the permutation. With $S$ the number of marked bad labels, the relative order within the $P+S$ accepted labels is uniform. The accepted positions are a uniform subset of size $P+S$, and its smallest member has mean $(N+1)/(P+S+1)$ (for example by averaging the $P+S+1$ exchangeable spacings). Thus
$
R_{\mathrm{perm}}=\mathbb E\frac{S}{P+S},
\qquad
\mathbb E T_{\mathrm{perm}}=\mathbb E\frac{N+1}{P+S+1}.
$
The exact probability gap is
$
R_{\mathrm{iid}}-R_{\mathrm{perm}}
=\frac{P}{(P+\mu)^2}
  \mathbb E\frac{(S-\mu)^2}{P+S}\ \ge0.
\tag{1}
$
This follows by an exact expansion of $s/(P+s)$ about $s=\mu$. It remains valid for dependent marks independent of the permutation, provided their count still has mean $\mu$. The stopping-time comparison below uses the independence of marks. In that case the tail $\Pr(T_{\mathrm{perm}}>t)$ is the $t$th elementary symmetric mean of the $N$ rejection probabilities (including $P$ zeros). It is at most $(1-(P+\mu)/N)^t$, the iid tail. Indeed, averaging a pair of numbers at fixed sum increases the symmetric polynomial because the coefficient of their product is nonnegative. Repeatedly averaging a largest and a smallest entry converges to the constant vector. This proves the bound for $0\le t\le N$; after $N$ the permutation tail is zero.
* **Fixed circular order, uniform starting label.** The trial marks are independent, and a good label is reached without revisiting any label. List the $P$ gaps of bad labels immediately preceding the successive good labels, allowing empty gaps. For a gap with ordered probabilities $\boldsymbol a=(a_1,\ldots,a_g)$, put
$
F(\boldsymbol a)=\sum_{j=1}^{g}\left(1-\prod_{k=j}^{g}(1-a_k)\right).
\tag{2}
$
Then $N R_{\mathrm{cyc}}$ is the sum of $F$ over the gaps. For a start in a gap at $j$, an erroneous return occurs exactly if at least one trial from $j$ to the end of the gap succeeds. Similarly, $N(\mathbb E T_{\mathrm{cyc}}-1)$ is the sum, over gaps, of $\sum_{1\le j\le k\le g}\prod_{l=j}^{k}(1-a_l)$. This time uses rejection only up to each prefix end, not rejection of the entire suffix.

## 2. Sharp cyclic bounds from aggregate information alone

Assume $0<q<1$, $0\le a_i\le q$, and $0\le\mu\le Cq$. Put $c=1-q$, and define for $s=kq+r$, $k\ge0$ integral and $0\le r<q$,
$
G_q(s)=\sum_{d=0}^{k}\big[1-(1-r)c^d\big],
\qquad H_q(k)=\sum_{d=1}^{k}(1-c^d).
$
Across all cyclic placements and all bad probabilities with the stated cap and sum, the **attained minimum and maximum** are
$
R_{\min}=\frac{P G_q(\mu/P)}{N},
\qquad
R_{\max}=\frac{(C-K)\big[1-(1-r)c^K\big]+H_q(K)}{N},
\quad \mu=Kq+r,\ 0\le r<q.
\tag{3}
$
The extrema concern probability configurations under these aggregate constraints, not reordering some separately prescribed multiset of arbitrary probabilities. In the special case $\mu=Cq$, the multiset is forced and the formulas give the extrema for that one multiset.

**Upper bound.** Concatenating two gaps does not decrease the total of (2): contributions from the second gap are unchanged and every suffix of the first is extended, so can only increase its chance of containing a success. Hence an extremal arrangement can place all bad labels in one gap. Swapping a pair of adjacent probabilities that are in decreasing order increases (2): the only changed suffix begins at the later position. Thus we may sort in nondecreasing order. Transfer mass from the first positive entry $\alpha$ to the last unsaturated entry $\beta$ when the former precedes the latter, until one entry reaches 0 or $q$. For $\alpha\le\beta$, such a transfer decreases the product $(1-\alpha)(1-\beta)$ and decreases $1-\beta$ itself. Every suffix is either unchanged or has lower rejection probability, and the order remains nondecreasing. This finishes with $K$ entries $q$ at the right end and at most one partial entry immediately before them. Substitution into (2) gives $R_{\max}$.

**Lower bound within a gap.** Suppose $i$ is the first unsaturated position, with probability $\alpha<q$, and $j>i$ has probability $\beta>0$. Transfer $0<d\le\min(q-\alpha,\beta)$ from $j$ to $i$. The change in (2) is
$
A[d(\alpha-\beta)+d^2]-Bd .
$
Here $A=W\sum_{l=0}^{i-1}c^l\le W/q$, where $W$ is the product of rejection probabilities after $i$ except at $j$. Also $B\ge W$, because the sum of affected suffixes starting at $i+1,\ldots,j$ includes the one starting at $i+1$ (with the factor at $j$ removed). Since $\alpha-\beta+d\le q$, the change is nonpositive. This reaches a vector packed at the left end, for which (2) equals $G_q(s)$, where $s$ is the gap's total probability.

**Lower bound across gaps.** The function $G_q(s)$ is continuous and piecewise linear, with slope $\sum_{d=0}^{k}c^d$ on $[kq,(k+1)q]$, hence convex. Jensen's inequality for the $P$ gap totals gives the lower bound. To attain it within the $C$ available positions, take $k=\lfloor\mu/(Pq)\rfloor$ saturated entries at the front of each gap. Distribute the remaining mass by putting at most one additional entry in each gap, filling it to $q$ except for at most one partial entry. This takes at most $\lceil\mu/q\rceil\le C$ positions, and all gap totals lie on a common linear piece of $G_q$. Add zero entries at the ends to fill any unused positions. Thus the convexity bound and the within-gap bound are both attained.

## 3. Exact failure of transfer even with matching probability multisets

Fix $\lambda>0$, let $P=C=m\to\infty$, and give every bad label probability $q=\lambda/m$. The two following fixed orders have identical one-label acceptance data, and every initial proposal is uniform on the $2m$ labels.

* Alternating bad and good labels gives $R_{\mathrm{cyc}}=\lambda/(2m)$ and $\mathbb E T_{\mathrm{cyc}}=1+(1-q)/2$.
* Placing all bad labels in one gap gives
$
R_{\mathrm{cyc}}\longrightarrow \frac12\left(1-\frac{1-e^{-\lambda}}{\lambda}\right)>0,
\qquad
\frac{\mathbb E T_{\mathrm{cyc}}}{m}\longrightarrow
\frac{\lambda-1+e^{-\lambda}}{2\lambda^2}>0.
$
These are the Riemann sums for $\tfrac12\int_0^1(1-e^{-\lambda t})\,dt$ and $\tfrac12\int_0^1(1-t)e^{-\lambda t}\,dt$, respectively.

In contrast, for independent proposals the error is $\lambda/(m+\lambda)$ and the mean test count is $2m/(m+\lambda)$; the uniform permutation errors and mean counts are no larger. Thus neither the first-proposal marginal nor the complete probability multiset alone justifies inserting an order-dependent experiment into an iid first-acceptance estimate. The example uses no actual integer or primality data.

Exact synthetic checks covered 228,191 cyclic configurations in 512 fixed-total slices; 516 accepted-subset/permutation identities and 1,242 cyclic accepted-subset checks independently recomputed the return and test-count laws. For example with $P=2,C=7,q=1/2,\mu=7/4$, the extrema in (3) are $17/72$ and $23/36$.
