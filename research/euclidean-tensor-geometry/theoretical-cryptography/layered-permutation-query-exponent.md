# Layered permutation queries: the exponent for a fixed round budget

**Scope.** A classical distributional query-complexity theorem for independent abstract permutations. It concerns the exact final labels, not a physical timing assumption, implementation, verification protocol, or concrete delay function. No conclusion is given for quantum queries or repeated use of a single permutation.

## 1. Model and theorem

Independently sample \(T\) uniform permutations \(\pi_1,\ldots,\pi_T\) of \([N]\), viewed as edges between successive layers \(0,1,\ldots,T\). An algorithm knows \(s\) distinct starting labels in layer zero and has \(d<T\) query rounds. Within a round all addresses are selected before any answers; across rounds arbitrary classical adaptivity is allowed. The total number of queries is at most \(Q\) on every execution. Each layer has forward point queries, and a specified subset of the layers also has inverse point queries. The required output is the ordered tuple of all \(s\) exact labels in layer \(T\). For the main theorem there is no oracle-dependent initial advice.

Define a deterministic interval-cover number \(k\) from the allowed query directions. Mark the first \(d\) edges, which are reachable from layer zero. For every \(i=1,\ldots,T\) consider the interval \(I_i\) of edges reachable in \(d\) directed steps from vertex \(i\) of the **layer index path**: it extends right by up to \(d\) edges, and left by up to \(d\) consecutive inverse-enabled edges (stopping at the first layer without inverse access). Take \(k\) to be the least number of these intervals whose union with the marked prefix covers the entire path. This is an ordinary interval covering, independent of any oracle outputs. In the two uniform access cases,
\[
k_{\to}=\left\lceil T/d\right\rceil-1,\qquad
k_{\leftrightarrow}=\left\lceil(T-d)/(2d)\right\rceil.
\tag{1}
\]

**Theorem.** Put \(W_h=N-Q-h+1\) and assume \(W_s>0\). The probability of obtaining all outputs correctly is at most
\[
\sum_{h=0}^s W_s^{-(s-h)}
 \min\!\left\{1,\binom{s}{h}\binom Q{hk}
              (h/W_h)^{hk}\right\}
\ \le\
 \left[W_s^{-1}+\left(\frac{eQ}{kW_s}\right)^k\right]^s .
\tag{2}
\]
The term in braces for \(h=0\) is one. The binomial coefficient is zero if its lower index exceeds \(Q\). The parameter \(e\) in the last bracket is the base of natural logarithms.

For a matching-order statement, fix \(T,d,s\), and the inverse access pattern. As \(N\to\infty\), in the range \(Q\le N/2\) and \(Q\) at least a sufficiently large constant depending on these fixed integers, optimal success probability is
\[
\Theta_{T,d,s}\left(\left[N^{-1}+(Q/N)^k\right]^s\right).
\tag{3}
\]
Thus the number of rounds short of \(T\) is not itself the success exponent: it is the cover number of the intervals reachable from a lucky address. Allowing both directions changes that number as in (1).

## 2. Exact conditional laws

It is useful to distinguish what the algorithm observes from what we mark in the proof. Fix any randomized algorithm's private tape, so its queries are deterministic functions of its actual past answers.

**Ordinary transcripts.** Conditional on an ordinary transcript, the remaining permutations are independent and each is uniform subject to its recorded partial bijection. This holds also for inverse queries, which record exactly one input-output pair. Given a partial bijection on \(q_j\) pairs in layer \(j\), its conditional transition matrix \(K_j\) is the recorded point mass on each known input, and is uniform among the \(N-q_j\) unused outputs for every unknown input. It is doubly stochastic. A path is called recorded if every actual edge of the path is in the transcript. This event is measurable from the transcript: start at its fixed initial label and follow recorded pairs until it either reaches the end or hits an absent pair; in the latter case no completion can make that first missing edge recorded.

If the path is not recorded, at the first missing edge its conditional next-vertex law has every atom at most \(1/(N-q_j)\). Multiplying by later doubly stochastic transition matrices cannot increase the largest atom. For multiple distinct initial labels, expose any previously counted true paths completely, purely for bounding the conditional probability of the rest. At most \(s-1\) additional pairs per layer are revealed. Their vertices are all distinct from those of the remaining path in the same layers, because every layer map is a bijection. Hence a first originally missing edge of that path stays missing after this revelation. The remaining conditional laws in different layers are still independent uniform completions of the new partial bijections. This proves that for a transcript with exactly \(h\) recorded paths, the conditional probability of all the guessed outputs being correct is at most
\[
W_s^{-(s-h)}.
\tag{4}
\]
In applying the bound sequentially one may reveal the whole previous path before considering the next; whether its guessed output was correct is then already determined. Conditioning on that event supplies no extra constraint on subsequent completions given the reveal.

**Marked transcripts.** Fix a selected subset of \(h\) starting labels. Generate their marked paths first: in each positive layer their ordered \(h\) vertices are a uniform ordered tuple of distinct labels, independent from layer to layer. Then sample each \(\pi_j\) uniformly conditional on connecting the corresponding marked pairs. This produces the original distribution. In the analysis, attach to every answer whether its pair is on any of the \(h\) marked paths and which one. The algorithm need not receive these tags.

An unexposed vertex means one never revealed as an endpoint of a recorded marked pair, other than the already exposed starts. Conditional on the marked transcript so far, unexposed vertices at each layer are a uniform ordered sample without replacement from the labels excluding the observed outputs of its preceding layer, the observed inputs of its following layer, and already fixed marked vertices. These ordered samples are independent between layers. To see this, a compatible choice of all marked vertices gives, for layer \(j\), the same likelihood for its recorded off-path pairs: conditional on the \(h\) marked pairs the remaining map is uniform among permutations of \(N-h\) points, and every consistent list of \(q_j-m_j\) off-path pairs has probability \(1/(N-h)_{q_j-m_j}\), where \(m_j\) is the number of its recorded marked pairs. If a pair is tagged, both its vertices are fixed. If it is untagged, its domain and image labels are excluded from every unexposed marked vertex in the corresponding layers. The consistency conditions thus separate by layer and only require distinctness within a layer. Adaptivity adds no restriction once the transcript and the private tape are fixed. This proves the stated conditional law.

## 3. Visible intervals and the adaptive factorial bound

Call a **new seed** a distinct marked vertex whose address is submitted in a round while that vertex is still unexposed at the start of the round. A point query at such a vertex succeeds in recording the marked edge incident to it in the chosen direction; if both orientations incident to the same vertex are queried in the same round, count only one seed. The terminology is for the marked analysis: the algorithm cannot in general tell whether a chosen address is a seed.

For an edge to be recorded by round \(d\), either it is reachable from zero in at most \(d\) ordinary directed steps, or it is in the interval \(I_i\) of some new seed on its path. Indeed, whenever an actual query starts from an exposed vertex its first exposure came either from the start or from a shorter time chain of already recorded neighboring edges. Following this ancestry gives a directed walk that uses at most one edge in each earlier round. A query from an unexposed vertex roots such a walk at a new seed, with at most \(d\) rounds available even if we give it the whole budget. Because the layer index graph is a path, walking around cannot extend the attainable interval: going to the left requires precisely the inverse-enabled edges on the intervening contiguous run. This proves the claim. In particular a recorded path requires at least \(k\) distinct new seeds. This remains true if different queries in one batch happen to share a marked address, because the source vertex was counted only once. Formula (1) follows since a forward seed covers at most \(d\) edges of the suffix, while a bidirectional seed covers at most \(2d\), and contiguous blocks of those sizes attain the covers.

We now bound the number of seeds without assuming adaptive rounds or paths are probabilistically independent. In a round with \(q'\) point queries, consolidate distinct submitted addresses by **(layer of the addressed vertex, label)**, so an address used for both adjacent edges is counted just once. Let \(A\) be the number of new seeds in the round among the \(h\) selected paths. Conditional on its past marked transcript, for any \(j\) distinct consolidated addresses to all be new seeds has probability at most \((h/W_h)^j\). Within a layer this follows from sampling without replacement: the number of unexposed marked labels is at most \(h\), and after excluding the already fixed marked vertices and all relevant earlier recorded pairs the successive denominators are at least \(N-Q-h+1\). A requested address already excluded gives probability zero. Across layers use the exact conditional independence proved above. Therefore
\[
\mathbb E\left[\binom A j\ \middle|\ \text{past}\right]
       \le \binom{q'}j(h/W_h)^j.
\tag{5}
\]

Let \(S\) be the total number of new seeds among these paths. The adaptive factorial bound is
\[
\mathbb E\binom S j\le \binom Qj(h/W_h)^j.
\tag{6}
\]
An induction on rounds left proves this even if round sizes depend on past answers. At a history with budget \(b\), the currently chosen \(q'\) is fixed and the remaining budget is at most \(b-q'\). Expand \(\binom{A+S_{\rm future}}j\) by Vandermonde, use the inductive bound conditional on each current outcome, then use (5). This gives \(\binom b j(h/W_h)^j\). The argument works for an arbitrary fixed selection of \(h\) paths, independent of all transcripts.

If at least \(h\) paths are recorded, some fixed subset of \(h\) each required \(k\) new seeds, all counted as distinct because they lie at distinct labels within each layer, even when paths share an oracle. Markov's inequality in (6) and the subset union bound give \(\Pr(\#\mathrm{recorded}\ge h)\le\binom{s}{h}\binom Q{hk}(h/W_h)^{hk}\). Combining with (4) proves the sum in (2). For the simpler bracket use \(W_h\ge W_s\), \(\binom Q{hk}\le(eQ/(hk))^{hk}\), and ordinary binomial expansion. This proves the upper bound. \(\square\)

## 4. Lower witness and a limited precomputation corollary

The baseline guess succeeds with probability \(1/(N)_s\), since the output tuple is uniform ordered distinct. For the other term, select a minimum cover of \(k\) distinct interval centers. Track the initial prefix for all \(s\) paths over \(d\) rounds. Concurrently, choose \(M\) distinct fixed labels at each selected center and record the permitted paths outward to the ends of that interval; both directions are handled in the same round when allowed. The cost is at most
\[
sd+M\sum_{i\text{ selected}} |I_i|,
\]
and all queries fit in \(d\) rounds. If, at every selected center, the actual \(s\) vertices lie in its selected label set, then all edges on all those paths have been recorded, and following the recorded pairs from the starts gives all outputs. The event has probability \(((M)_s/(N)_s)^k\), by the layer independence and distinctness of the ordered actual vertices. For fixed structural parameters and the stated \(Q\) range one can take \(M\) a positive constant fraction of \(Q\) with \(M\ge2s\). Together with the baseline and upper (2) this proves (3). This comparison only uses abstract point queries and not the auxiliary tags.

An oracle-dependent classical advice string of \(S_0\) bits prepared **before** a uniformly sampled single starting label changes the setup. If the average single-output success is \(\epsilon\) using \(Q_0\) point queries and \(d\) rounds, then for every \(s\) with \(W=N-sQ_0-s+1>0\),
\[
\epsilon\le \frac{s-1}{N}
  +2^{S_0/s}\left[W^{-1}+
              \left(\frac{e\,sQ_0}{kW}\right)^k\right].
\tag{7}
\]
To prove (7), for a fixed tuple of permutations and its advice let \(b_x\) be the conditional success probability for start \(x\), over the algorithm's private randomness; write their average as \(\bar b\). Take \(s\) random distinct starts and run \(s\) independent copies of the algorithm in parallel with the common advice. Conditional on the oracle, the probability of simultaneous success is the average product of the \(b_x\)'s over distinct lists. Sampling a list without replacement removes at most \(s-1\) from the total weight, so iterative conditional expectation gives at least \((\bar b-(s-1)/N)_+^s\). Jensen gives the same lower bound with \(\bar b\) replaced by \(\epsilon\). For each fixed advice value the combined algorithm uses at most \(sQ_0\) queries, and (2) holds uniformly in the sampled distinct starts. Union bounding over the \(2^{S_0}\) advice values and taking \(s\)-th roots gives (7). This is only a classical small-advice inequality for random starts; there is no assumption that a particular software object has such an oracle representation.

## 5. Precedents and checks

* [Carolan–Gilani–Vempati, ITCS 2025](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2025.31) and [Vempati's parallel-query exposition](https://www.cs.umd.edu/sites/default/files/scholarly_papers/202501_Vempati%2C_Mahathi_Scholarly_Paper.pdf) study parallel query complexity including pointer chasing. In particular the randomized pointer-chasing argument in the latter uses iterations of a **single** random permutation and a decision output at constant success. Here the independent-layer completion law is essential for the complete-label posterior and the success exponent under several short rounds.
* [Assadi–N, *Graph Streaming Lower Bounds … via a Streaming XOR Lemma*, Proposition 4.12](https://arxiv.org/abs/2104.04908) use the same independent matching-layer distribution but a reverse-ordered streaming input, a space budget, and a decision predicate. The model here pays for point queries, not stored state or passes. These are antecedents for the model and the conditioning idea; neither is invoked to infer (2).
* The companion exact verifier checks the interval-cover rule for small access patterns, full posterior completion for synthetic partial bijections, the marked conditional laws under both kinds of query, and the lower witness on small independent layer tuples. These finite checks do not replace (4)–(6).
