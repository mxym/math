# A moment audit of the November 26 multilevel-descent cost interface

This note audits only the cost composition in [*Provable Integer Factorization via Multilevel Descent*, November 26, 2026](https://crypto.sjtu.edu.cn/factoring.pdf), Theorem 6.1, Lemma 7.1 and Appendix F. It treats the paper's arithmetic and success-probability statements as **premises**, not as independently verified results. In particular, it neither certifies the preprint as a whole nor supplies a factorization workflow.

## 1. What the stated theorems claim

Set $\Lambda(N)=(\log N)^{1/3}(\log\log N)^{2/3}$ for large $N$, with natural logarithms. Theorems 1.1–1.2 claim a fixed classical randomized program on general binary integers, returning the complete prime factorization with multiplicities and terminating correctly on every tape. At each fixed $N$ the expectation is over the tape; the costs of all auxiliary integer factorizations are included. The stated leading constants in the upper bound $\exp((C+o(1))\Lambda(N))$ are $C=10^{13}$ unconditionally and $C=2.97$ under the stated Dirichlet GRH. These are expected bit costs, not deterministic bit-polynomial costs, measured implementation timings, or bounds holding on every tape at the same scale. There is no promise that $N$ is drawn from a distribution or has two prime factors. Unlike an exact-square-congruence output, the claimed output specifies the entire prime factorization.

The unconditional branch's cost closure in §6 is an ordinary induction on smaller integers, not a unit-cost factorization oracle. The induction needs the *sizes* and *number* of the auxiliary inputs, their conditional tape law, and the conditional probability of a successful iteration. Having an unconditional average success probability over separately randomized inputs would not meet this premise. Lemma 7.1 composes two fixed verified programs at the bit-step level on separate work tapes, not arbitrary unit-cost arithmetic black boxes.

There is a local counting mismatch in the inspected §F.6 (printed p. 99). The sentence before (F.7) gives **each** of at most $Q_X$ calls a cap of $64Q_X^2\mathcal P$, then charges that same expression for **all** calls. A sum of the literal caps gives $64Q_X^3\mathcal P$; the per-call conditional Markov bound with that cap is still sufficient for the paper's union bound. Taking the larger charge without changing any cap adds no new leading exponent to the coarse bound $a_0$ used in (F.10). Namely Appendix F bounds $\log Q_X/\Lambda$ by $f+2/3+o(1)$ and $\log \mathcal P/\Lambda$ by $80/3+o(1)$, so the cubic charge has coefficient at most $3f+86/3<1\,030\,992\,164\,870=a_0$. Here $f=25\,769\,803\,796$ is the ledger constant in §F.7. Thus the literal cap discrepancy changes (F.9)'s displayed cost ledger, but does not by itself prevent the §6 induction from closing. The version inspected also has $10^{1/3}$ in §8 (printed p. 23), in contrast with $10^{13}$ in the abstract, Theorem 1.1 and §6. The latter is the constant used here. Neither bookkeeping observation addresses the arithmetic premises.

## 2. A stronger probability conclusion of exactly that abstract ledger

We formalize the part of the ledger used here. Consider a size-indexed random cost $T(n)$ with the following properties, as in the stated §6 and §F.8–F.9 interface for the unconditional branch.

* The outer computation has at most $O(\log n)$ events; each is begun at an index at most $n$. An event may have a sequence of iterations, at most $O(\sqrt m)$ on every tape at its index $m$. Include all non-iteration work at an event in a polynomial in $\log m$.
* The cost of a single iteration at index $m$ is bounded pathwise by direct cost $O(f_0(m))$ plus a constant times the sum of its actual auxiliary costs. For the two types, there are at most $O(f_i(m))$ calls on every path at arguments at most $b_i(m)<m$, $i=1,2$. Before starting each call, its argument and use of the slot are determined by the past; conditionally, its cost law is that of a full computation at that argument. Unused possible slots cost zero.
* At sufficiently large unresolved $m$, conditional on the past before any new iteration, the probability of completion of the event is at least $p>0$ fixed. Each fixed small input has finite worst-tape cost. The cutoffs in these assumptions do not depend on a moment order. A bypass that completes the event by preprocessing need not satisfy a stochastic condition.
* Write $\phi$ for the nondecreasing scale of §6, with $\phi(n)\sim\Lambda(n)$, and put $f_i(n)\le\exp((a_i+o(1))\phi(n))$, uniformly as $n\to\infty$. The call size bounds satisfy $b_i(n)=O(n^{\beta_i})$, with $\beta_1=1/2,\ \beta_2=10^{-6}$. All stated caps include verification and restoration charged to that event or call. The outer count treats each genuine product split as a branching and charges a perfect-power reduction by expanding its multiplicity if necessary; this can only increase the charge.

These are computational-model assumptions about **cost**, not instructions for obtaining any output. In the preprint the conditional success premise is supplied by the separately asserted arithmetic interface (Proposition A.1 and Lemma F.1); here it is not inferred from the cost assumptions. In particular, a deterministic scale rejection followed by an unaccelerated path at arbitrarily large unresolved inputs could not be ignored.

Fix the existing ledger constant $C=10^{13}$, so that
$$
       \max\{a_0,a_1+\beta_1^{1/3}C,a_2+\beta_2^{1/3}C\}<C .
\tag{1}
$$
Then, conditional on this interface, for every real $q\ge1$ there is a uniform prefactor $A(q)$ with
$$
 \|T(n)\|_q\le A(q)e^{C\phi(n)},\qquad
 \log A(q)=O\!\left(
          1+\frac{(\log(q+2))^3}{(1+\log\log(q+2))^2}
           \right).
\tag{2}
$$
There is no need for independence among an iteration's cost, its success, and the choice of its reached children. Consequently for every fixed $\epsilon>0$ there exists $c_\epsilon>0$ such that, uniformly in $n$ sufficiently large, the fixed-input exceptional tape probability above $\exp((C+\epsilon)\Lambda(n))$ is at most
$$
 \exp\!\left\{-\frac{\epsilon}{4}\Lambda(n)
       \exp\!\left[c_\epsilon\Lambda(n)^{1/3}
                         (\log\Lambda(n))^{2/3}\right]\right\}.
\tag{3}
$$
At fixed $q$, (2) in particular bounds the $q$-th root of the $q$-th moment at the same leading scale as the claimed first moment. Neither (2) nor (3) implies the same bound on every tape.

**Proof of the all-tape base bound.** First show that the stated finite backup implies $W(n)=\sup_{\rm tapes}T(n)\le A_s n^s$ for each fixed $s>1$. Suppose the bound is known at all strictly smaller arguments. At an event at $m\le n$, charge all $O(\sqrt m)$ iterations and use that each $f_i(m)=m^{o(1)}$. On a large event the charge is at most
$$
 A_s\,m^{\max(1/2,\ 1/2+\beta_1s,\ 1/2+\beta_2s)+o(1)}.
$$
The exponent is strictly less than $s$. For small events choose $A_s$ to cover their finite costs. Summing over $O(\log n)$ events absorbs that logarithmic factor into the strict power gap. More explicitly, choose a fixed margin $\delta_s>0$ smaller than half the gap, then bound each event by $A_s m^{s-\delta_s}$ after absorbing constants and choosing a sufficiently large fixed base threshold. This closes strong induction at $n$. In particular $W(n)\le A_2 n^2$; this weaker choice is enough below. This is a statement about the declared ledger, not a worst-time lower bound.

**Proof of the moment closure.** Fix $q\ge1$ before a strong induction on $n$, and apply its same $A(q)$ bound at all strictly smaller arguments. At a single iteration, the conditional $L^q$ triangle inequality and the slot premises bound its conditional $L^q$ cost by
$$
                 O(A(q))\left(f_0(m)+
                        \sum_{i=1}^2 f_i(m)e^{C\phi(b_i(m))}\right).
\tag{4}
$$
The bound on a slot follows by conditioning on the sigma-field just before the call begins, with zero cost if it is not used, and then using the tower property. This avoids regarding the selected argument as independently sampled. Since $\phi(b_i(m))/\phi(m)\le\beta_i^{1/3}+o(1)$, (1) gives a fixed margin: choose $\eta>0$ with $C-3\eta>0$ so the right side of (4) is at most $A(q)e^{(C-4\eta)\phi(m)}$ above a fixed size. Constants in this cutoff do not depend on $q$.

Let $R_j$ indicate that the $j$-th iteration is reached at this event, and let $D_j$ be its cost or zero if not reached. Conditional on the past before the event, $\Pr(R_j=1)\le(1-p)^{j-1}$. As $R_j$ is known before the iteration's own cost, the $L^q$ bound on $D_j$ is the iteration bound times $(1-p)^{(j-1)/q}$. Sum these norms, not conditional costs on the success event. Their geometric multiplier is
$$
          \frac1{1-(1-p)^{1/q}}\le\frac qp ,
\tag{5}
$$
by concavity of $x^{1/q}$ at $1$. This also works at $p=1$; only the initial iteration occurs. The independence needed is the call-law premise, not independence of $D_j$ and the event's completion time.

Take a $q$-dependent base threshold $n_0(q)$ large enough that the cost of the $q/p$ multiplier can be absorbed by $e^{\eta\phi(m)}$ for $m\ge n_0(q)$. Such thresholds can be chosen with
$$
     \log n_0(q)=O\!\left(
          1+\frac{(\log(q+2))^3}{(1+\log\log(q+2))^2}
                    \right):
$$
this follows by substituting $x=\log n_0$ into $x^{1/3}(\log x)^{2/3}\asymp\log(q+2)$ and choosing a sufficiently large multiplicative constant in $x$. Use $A(q)\ge A_2 n_0(q)^2$ to cover the full and local cost at every small input, and $A(q)\ge1$. This gives the claimed bound on $\log A(q)$. The uniform conditional local cost norm at a reached event is now at most $A(q)e^{(C-3\eta)\phi(m)}$, allowing a fixed preprocessing term by taking a slightly smaller $\eta$ at the outset. Below the base threshold this bound follows just from $A(q)$. Sum the conditional local norms over the $O(\log n)$ reached positions, using monotonicity in $m\le n$ and charging zero after termination. The resulting logarithmic factor fits in the remaining exponent margin, proving (2) by induction. This handles the adaptively reached outer nodes without counting an auxiliary subtree more than once.

Finally for fixed $\epsilon>0$, choose
$$
 q=\left\lfloor\exp\bigl(c\Lambda^{1/3}(\log\Lambda)^{2/3}\bigr)\right\rfloor
$$
with a sufficiently small $c=c(\epsilon)>0$. Then (2) implies $\log A(q)\le\epsilon\Lambda/4$ for sufficiently large $n$: indeed the displayed growth bound for $\log A(q)$ is $O(c^3\Lambda)$ for fixed $c$. Also $C\phi(n)\le C\Lambda(n)+\epsilon\Lambda(n)/4$ eventually. Markov on $T^q$ gives exponent at most $-q\epsilon\Lambda/2$; decreasing $c$ in the final expression absorbs the floor and proves (3). If the fixed verified composition of Lemma 7.1 has its stated pointwise bound by a constant times $T$ plus a polynomial in $\log n$, the tail conclusion at the same unconditional leading constant $C$ passes to that composition, by budgeting a fixed fraction of $\epsilon$ for the overhead. No corresponding assertion at the conditional constant $2.97$ is made here. None of the arguments alters that program.

## 3. Verification and limits

The rational exponent comparisons in §1 and 120 moment checks on fixed finite retry laws (where success and low cost are perfectly correlated within each attempt) were checked with exact arithmetic. This uses synthetic cost variables, not integer factorization tests or data. The tail derivation is a consequence of the stated worst-path caps, strictly smaller input scales and conditional success law, not of an expectation bound alone. It does not validate the relation-count estimates, square certificates, nontrivial-output probability or the global correctness of the November 26 preprint. No proof of the paper's arithmetic interface, executable, choice of parameters for particular inputs, or performance prediction is offered here.
