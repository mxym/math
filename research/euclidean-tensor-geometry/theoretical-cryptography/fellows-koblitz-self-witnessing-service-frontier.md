# Fellows–Koblitz self-witnessing and exact bounds for abstract service ledgers

This note separates a theorem about a **conditional** worst-case complexity claim for complete prime factorization from an exact mathematical statement about scheduling opaque unit-service streams. It contains no integer-factorization workflow and makes no claim about a faster verifier or solver for any particular integer instance.

## 1. What the source says

Fellows and Koblitz, [*Self-Witnessing Polynomial-Time Complexity and Prime Factorization* (1992), journal version](https://doi.org/10.1007/BF00141967), with the [authors' uploaded conference text](https://www.researchgate.net/publication/221580703_Self-Witnessing_Polynomial-Time_Complexity_and_Prime_Factorization), define $P$-time self-witnessing in §1. Theorem 1 of the conference text concerns **complete prime factorization on arbitrary individual positive integer inputs**, not just discovering a proper divisor on a composite promise. The implication has the form
$$
\big[\exists B,\ \exists\text{ polynomial }p:\ 
B\text{ correctly solves each input in at most }p(\text{input length})\big]
\ \Longrightarrow\
\big[\text{the specified }A\text{ solves each input within some polynomial}\big].
$$
The same $B$ and the same polynomial appear before the quantifier over inputs. The conclusion need not identify a numerical polynomial bound for $A$. It does not assert the premise or worst-case polynomial time for $A$ unconditionally. A different algorithm for each individual integer, and no uniform running-time/description constraint on that selection, would give a vacuous premise by hardcoding the answer.

The pre-AKS proof validates a complete transcript using the auxiliary $p-1$ decompositions specified in Lemma 1 and Theorem 1. The supplement here does not use that certificate-construction lemma. After [Agrawal–Kayal–Saxena](https://annals.math.princeton.edu/2004/160-2/p12), the sorted factorization relation itself has an unconditional classical polynomial-time check: test each offered base for primality and the exact product for equality with the input. A length cap and an exponent-weight cap can reject malformed encodings before creating excessively large temporary integers. The availability of that check alone still does not imply an efficient producer of any valid output.

The statement near the end of source Theorem 1's proof about a roughly quadratic overhead refers to the triangular enumeration of **simulated steps**. If one fixed candidate machine has index $j$ and takes $s$ local steps, its simulated part finishes by the corresponding stage $O(j+s)$; the triangular schedule has $O((j+s)^2)$ simulation slots by then. This is not by itself a sharp quadratic **bit-time** bound. The interpreter must store and update configurations, and complete transcript checks must be charged. For the qualitative polynomial consequence a polynomial overhead suffices: only polynomially many finite configurations and purported transcripts are seen by that stage, their lengths are polynomially bounded on a finite-alphabet machine, and the check is sound and polynomial on that domain. The simulation-slot observation does not apply verbatim where checking is an uncharged oracle or where an arbitrary candidate can monopolize an uninterruptible check of hidden cost.

## 2. An exact abstract model

Use slots $1,2,\ldots$, with at most one unit of service assigned in any slot. Streams have indices $i$, from a finite or countably infinite set; $T_i(k)$ is the slot of their $k$-th service quantum, or $+\infty$. Each quantum can be read as one step of a fixed already-defined local context, including any local validation work. All work is interruptible between quanta. An independent convention for whether an actual bit machine can maintain these contexts is outside this model.

If there is a mark in only stream $i$ at its $k$-th local step, let all other observable feedback before a mark agree with a common no-mark trace. No counterfactual mark locations are given to the scheduler. Coupling the random coins with that no-mark trace shows that the arrival time in this one-mark case is exactly $T_i(k)$ evaluated on the no-mark trace. Thus the model includes adaptive scheduling decisions but does not let the scheduler inspect unexecuted states or skip directly to a mark. The no-mark trace is just a coupling device, not an input required to have a solution.

### Expected-time frontier

Fix $a_i>0$. There exists a randomized allocation for which $\limsup_{k\to\infty}\mathbb E T_i(k)/k\le a_i$ for every $i$ if and only if
$$
\sum_i \frac1{a_i}\le 1.
\tag{1}
$$
When (1) holds a deterministic allocation already gives $T_i(k)\le\lfloor a_i k\rfloor$ **for every** $i,k$.

For sufficiency, assign the $k$-th quantum of stream $i$ the nominal deadline $\lfloor a_i k\rfloor$ and order the quanta by these deadlines. Each stream's order is respected since $a_i\ge1$. The number of quanta due by integer slot $t$ is $\sum_i(\lceil(t+1)/a_i\rceil-1)$. Only finitely many summands are nonzero even for countably many streams. Each nonzero term is strictly less than $(t+1)/a_i$, so the sum is an integer at most $t$, proving the deadline guarantee. This is an allocation existence proof. It does not promise a cheap implementation for arbitrary noncomputable rates.

For necessity, fix a finite set $I$ of streams. Almost surely every $T_i(k)$ with $i\in I$ is finite for all sufficiently large $k$, by the assumed finite expectations, and then also for earlier $k$. The $|I|K$ slots $\{T_i(k):i\in I,1\le k\le K\}$ are all different. Thus their harmonic sum is at most $H_{|I|K}$, the sum of reciprocals of the first $|I|K$ positive integers. Taking expectations and applying Jensen to $1/t$ yields
$$
\sum_{i\in I}\sum_{k=1}^K\frac1{\mathbb E T_i(k)}\le H_{|I|K}.
$$
For every $\epsilon>0$, the left side is at least $\sum_{i\in I}(a_i+\epsilon)^{-1}\log K-O_{I,\epsilon}(1)$. Divide by $\log K$, take $K\to\infty$, then $\epsilon\downarrow0$ and exhaust the index set. No independence of the scheduler's successive choices is assumed. In particular, expectation guarantees alone already impose the full utilization bound (1); a one-time application of Markov's inequality followed by capacity counting would not establish this sharp bound.

### Pointwise quantile frontier

Let $q_i\in[0,1]$ and consider the bounds below, where each $b_i$ is fixed and finite
$$
\liminf_{k\to\infty}\Pr\!\left[T_i(k)\le\lfloor a_i k+b_i\rfloor\right]\ge q_i.
\tag{2}
$$
For a finite index set, the exact feasible $q$-vectors form the convex hull of the incidence vectors of subsets $S$ satisfying $\sum_{i\in S}1/a_i\le1$. Necessity holds for any fixed finite allowances $b_i$; sufficiency attains (2) with $b_i=0$ and for every $k$. For a countable index set the equivalent condition is that $q_i$ are the inclusion probabilities of a random subset almost surely satisfying the same weight constraint. No almost-sure service requirement for streams omitted from a sampled subset is asserted by this quantile-only theorem.

For necessity in the finite case, examine a common large integer time $t$ and use $k_i(t)=\lfloor(t-b_i)/a_i\rfloor$. On the success event in (2) at this index, the corresponding $k_i(t)$ quanta already occupy slots at most $t$. Thus the simultaneously successful subset $S_t$ satisfies $\sum_{i\in S_t}k_i(t)\le t$ on every run. For a fixed finite universe there are finitely many subsets, and every subset of weight strictly larger than one has $\sum_{i\in S}k_i(t)>t$ for all sufficiently large $t$. The laws of $S_t$ consequently have a subsequential limit on feasible subsets, with inclusion probabilities at least $q_i$. Independent thinning, if necessary, makes the inclusion probabilities exactly $q_i$ while preserving subset feasibility. For countably many indices, apply this argument to each finite prefix, extend each resulting law by zeros, and take a weak subsequential limit on the countable product of binary indicator spaces. Each finite restriction on weight still holds almost surely, and their countable intersection is the asserted infinite weight constraint.

For sufficiency, on each selected subset use the deterministic deadline allocation above, ignoring unselected streams if desired. In particular all pointwise marginal quantile promises can be represented by one random feasible subset, even if the original allocation rotated successes across different streams and horizons. The weaker inequality $\sum_i q_i/a_i\le1$ is not enough. For three streams with $a_i=3/2$, each feasible subset contains at most one stream; hence $\sum_i q_i\le1$, whereas $q_i=1/2$ meets the weaker inequality.

### Why interruption and a charged verifier are real assumptions

As a distinct two-stream toy model, suppose each stream presents one opaque tagged datum after one local step. Its validity and required checking cost are concealed until an **atomic** noninterruptible validation finishes; a success must be validated. The two possible worlds assign one datum a valid one-step check and the other an invalid $H$-step check, with their roles reversed. Prior to the first validation all observed data are identical. For at least one world the probability of starting the costly invalid check first is at least $1/2$. The expected time to a valid result in that world is at least $H/2$, though the successful stream alone takes two slots. Thus no finite uniform expected competitive factor follows for this different atomic-interface model. This is not a lower bound for explicitly specified polynomial-time bit verifiers, which are interruptible at bit-machine steps.

## 3. Prior art boundary and exact finite checks

[Levin's 1973 paper](https://www.mathnet.ru/eng/ppi914), Theorem 2, is the original universal sequential search precursor cited by Fellows–Koblitz. Its comparison of a fixed universal computation against other computations is not a statement that the existence premise above has been proved. The deterministic deadline argument is closely related to classical utilization and proportional-sharing arguments: see [Liu–Layland 1973, §7](https://www.cs.ru.nl/~hooman/DES/liu-layland.pdf), in the model with periodic release times, and [Waldspurger–Weihl 1995](https://www.read.seas.harvard.edu/~kohler/class/aosref/waldspurger95stride.pdf). The additional claims proved here are the necessity of the full bound for **mean completion times** and the exact feasible-subset convex hull for **pointwise marginal success probabilities** in the stated opaque stream model. They are not a new universal-search bit algorithm or an arithmetic lower bound.

The local exact checks used only abstract slots and rational deadlines: 14,623 deadline-capacity counts, 8,232 synchronized subset tests, and 19,683 finite reciprocal-slot inequalities, plus the three-stream quantile fixture. No arithmetic factorization was executed.
