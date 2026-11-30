# A normalized Gaussian sign equals directed network unreliability

For a unit triangular pivot pencil with one independent fair public bit per directed edge, a physical four-Hadamard return amplitude is exactly a **classical nonreachability probability**. This gives two-way polynomial-time reductions between additive evaluation of these normalized quantum amplitudes and additive evaluation of two-terminal reliability on directed acyclic graphs. The equivalence concerns the final scalar sign average, not approximation of every conditional sign. It yields a deterministic additive FPTAS in the bounded-path-length case despite exact \(\#P\)-hardness already in the two-hidden-layer case. No general deterministic reliability or \(P=BQP\) result follows.

## 1. From physical signed paths to fair-site reliability

Let \(G=(V,E)\) be a directed acyclic graph with distinct source \(s\) and target \(t\). Drop vertices irrelevant to all \(s\)-to-\(t\) paths, and order the remainder topologically with \(s\) first and \(t\) last. A missing path gives the immediate amplitude-one case. For independently uniform public edge bits \(z_e\), put
\[
             A(z)=I+\sum_{e=(u,v)\in E}z_e\,e_v e_u^\mathsf T .
\]
As in the [rank-two-update physical return](FactorLocalUpdateGaussObstruction.md), controlled CNOTs implement \(A\) on the data by descending target order, and implement \(A^\mathsf T\) by ascending target order. Sources of each addition have not yet changed. This gives explicit uniform Clifford+CCZ gates. Use four Hadamard layers on \(n=|V|\) data wires, with these matrices between the two relevant middle layers, and use linear signs for \(a=e_s,\ b=e_t\) on the respective paths. Prepare and return all the edge controls uniformly without middle Hadamards on them. After combining the outer internal paths, the genuine signed amplitude is
\[
    2^n \mathbb E_{z,u,y}(-1)^{\,u^\mathsf T A(z)y+e_s\cdot u+e_t\cdot y}.
 \tag{1}
\]
Thus it is not an assumed normalization or a postselection. The matrix is unit triangular for every \(z\), so averaging \(u\) gives a unique solution to \(A(z)y=e_s\) and pays exactly \(2^{-n}\). The physical sign is \((-1)^{y_t}\). The original data polar is everywhere nonsingular and each edge bit gives one rank-two polar update.

The distribution of **all** solution bits \(y_v\), under uniform independent \(z_e\), equals the following stochastic process on the DAG. Start \(Y_s=1\). Visit other vertices in topological order:
\[
       Y_v=c_v\,1_{\{\exists\,u\to v:\ Y_u=1\}},
\]
where the \(c_v\)'s are independent fair site bits. Indeed, conditional on earlier solution bits, the new parity \(y_v=\bigoplus_{u\to v} z_{uv} y_u\) is zero if no predecessor is active; otherwise at least one independent fair incoming edge bit makes it fair. The incoming edge words for different targets are disjoint, so the two transition laws, including their full joint distribution, agree. In particular, let \(R_{\rm site}\) be the probability that \(s\) reaches \(t\) when internal vertices are independently open with probability \(1/2\) and the endpoints are forced open. The fair coin at \(t\) gives
\[
       \Pr(y_t=1)=\tfrac12 R_{\rm site},\qquad
       A_{\rm physical}=\mathbb E(-1)^{y_t}=1-R_{\rm site}.
 \tag{2}
\]
This is a signed calculation after all scale is paid; no enumeration of signs of individual flags is necessary to use a reliability algorithm.

There is also an exact extension of the joint law to independent \(z_e\sim\mathrm{Bernoulli}(p_e)\) with \(0\le p_e\le1/2\). Conditional on the active predecessor set, the new parity is one with probability \(\frac12(1-\prod_{e\,\mathrm{active}}(1-2p_e))\). This is the probability of a fair open site times the existence of an open incoming active edge if each edge has independent availability \(2p_e\). The conclusion can fail with shared edge bits, because the new parity bits then need not be conditionally fair. The main physical reduction uses independent fair controls only.

## 2. Conversely, arbitrary dyadic edge reliabilities reduce to the fair-site circuit

Take a DAG with independent edge-open probabilities given as dyadics. Drop probability-zero edges. Collapse the transitions that can traverse probability-one edges: two uncertain edges can be consecutive in a route if the head of the first reaches the tail of the second by a path of deterministic arcs, and include the analogous source and terminal transitions. This reachability closure is polynomial-time and preserves acyclicity and the uncertain-edge reliability event. If all-deterministic reachability already holds, that case is immediate.

Each uncertain edge of probability \(p\in(0,1)\) can be represented by a local DAG gadget with designated sets of entries and exits and independently fair internal sites, whose viable-entry-to-exit event has probability exactly \(p\). For a single fair site its entry and exit are itself, with probability \(1/2\). Series composition connects every exit of the first gadget to every entry of the second, multiplying probabilities; parallel composition is disjoint union with combined port sets, computing the union probability. Recurse in the binary digits of \(p\):
\[
 p=\tfrac12(2p)\ \ (p<1/2),
 \qquad
 p=\tfrac12+\tfrac12(2p-1)\ \ (p\ge1/2).
\]
Use a fair site in series or parallel respectively, and the empty-failure gadget at probability zero. There are at most as many sites as the written dyadic precision. Connect the exit ports to all permitted next entry ports, and to the endpoints according to the closure above. A global route exists exactly when some path of the original uncertain edges has a viable route through each of their disjoint gadgets. No unintended inter-gadget entry or exit is allowed. All gates, edges and control labels needed for (1) remain polynomial in the written dyadic input.

If probabilities are general rationals, round each to a dyadic with enough bits that the sum of their errors is at most a requested tolerance. Coupling each edge with the same uniform random number in the two models proves that the difference in reliability is at most that sum. Therefore arbitrary rational DAG reliability and the scalar amplitude (1) are polynomial-time equivalent for additive approximation, using exact identity (2) in one direction. All amplitudes are nonnegative; an additive probability approximation to \(|A_{\rm physical}|^2\) with error \(\epsilon^2\) can equally be turned into an amplitude estimate with error \(\epsilon\) by clipping and square root. For context, the [2024 DAG reliability scheme](https://arxiv.org/abs/2310.00938) is randomized and relative for reachability. Subtracting its output from one gives additive accuracy for (1), not relative accuracy for an exponentially small nonreachability, and not a deterministic algorithm.

## 3. Exact hardness and a deterministic bounded-connector approximation

For a bipartite graph \(H\) with sides \(L,R\), take a DAG \(s\to L\to R\to t\), with middle arcs given by \(H\) and all the endpoint arcs. Then \(s\) reaches \(t\) exactly when a middle edge has both endpoints open. Hence its nonreachability, and thus the amplitude in (1), is
\[
           \frac{\#\{\text{independent vertex sets of }H\}}{2^{|L|+|R|}} .
\]
Exact evaluation is therefore \(\#P\)-hard even for these normalized physical paths, by [Provan–Ball's bipartite vertex-cover counting theorem](https://epubs.siam.org/doi/abs/10.1137/0212053). Because the amplitude is a known nonnegative dyadic, exact outcome probabilities would also recover it by exact square root. This exact hardness does not imply hardness of constant-precision decision.

In contrast, consider a fair-site DAG in which every relevant path has at most \(h\) internal vertices, for a fixed \(h\). Each route is a conjunction of at most \(h\) independent site bits, and we need the probability that no conjunction holds. The following residual-term recursion is deterministic and controls **additive** error.

* If a term is already empty, return zero; if no terms remain, return one.
* Greedily find terms with disjoint still-unassigned variables. Each occurs with probability at least \(2^{-h'}\) at a node with residual width \(h'\). If sufficiently many, \(r=\lceil \log(1/\epsilon)/[-\log(1-2^{-h'})]\rceil\), independent terms are found, return zero. The true complement is at most \((1-2^{-h'})^r\le\epsilon\).
* Otherwise the union of a maximal disjoint list hits every surviving term and has size at most \(h'r\). Enumerate its assignments; discard terms set to false and remove its true literals. Every surviving term's width drops by at least one. Recurse and average by the exact assignment probabilities.

A fixed error bound \(\epsilon\) suffices at every recursive child, since their local weights sum to one. Over all levels the branching size is at most \((1/\epsilon)^{O(h2^h)}\). For fixed \(h\) the path supports can be listed polynomially, or generated when needed by bounded-length DAG reachability with the relevant unassigned vertices removed. The rational weight calculations have polynomial bit length. This gives a deterministic additive FPTAS for that physical subclass without a fixed-degree sign assumption on individual flag words.

A checkable extension allows long routes if their total open-path first moment is small. In topological order count the number \(N_j\) of \(s\)-to-\(t\) routes with \(j\) internal sites by a dynamic program indexed by length. The effect of ignoring all routes with \(j>h\) on either reliability or nonreachability is at most
\(\sum_{j>h} N_j2^{-j}\)
by a union bound on open routes, regardless of overlaps. If that independently computed tail is at most \(\epsilon\), approximate the truncated graph by the same recursion, spending a separate \(\epsilon\) (or split the desired budget). This does not assume that arbitrary DAGs have a useful short-route cutoff.

## Replay and boundaries

Run `python3 verify_factor_gauss_dag_reliability.py` normally. It verifies 81 complete joint-distribution laws including biased edges, exact conditional Gaussian signs, 45 dyadic source-to-site graph encodings, and 96 deterministic path-cutoff checks against exact enumeration, including a bipartite independent-set case. The reduction is for fixed triangular source-to-target readouts with independent edge controls. In particular neither the site reachability identity nor the additive approximation follows for arbitrary coupled sign patterns, shared controls, general Gaussian families, or standard unrestricted BQP.
