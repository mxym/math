# Return amplitudes with arbitrary long-loop phase coupling

Consider the ordered Pauli circuits of [the return-walk note](FactorPauliReturnWalks.md): each generator flips the two endpoints of a loopless bounded-degree multigraph, and may have other \(Z\)-labels. Retain its rational \(R>1,0<\alpha<1\) and its weighted nonbacktracking resolvent tests. **Do not require either global phase-factorization test from that note.** Write \(n\) for the number of graph vertices, \(m\) for the number of gates, and let \(R_0=(1+R)/2\). Choose the least nonnegative integer \(b\) with
\[
 b\ge \left\lceil\log_2(n+m+1)\right\rceil,\qquad
             \frac{n\alpha}{1-\alpha}(R_0/R)^{b+1}\le\frac18 .  \tag{1}
\]
This is \(O_{R,\alpha}(\log(n+m+1))\) and can be computed by rational comparisons.

Require only the following **short-component phase condition**: whenever \(C\) is a connected even nonempty edge set of size at most \(b\), its ordered phase has zero binary cross term against every even set vertex-disjoint from \(C\). Equivalently, for the ordered symmetric phase matrix \(J\), \(c^TJt=0\) for every such pair, with \(c,t\) their edge selectors. This is recognizable in deterministic polynomial time: enumerate connected edge sets of size at most \(b\) using the bounded-degree line graph; for each even one test the linear functional \(c^TJ\) on a cycle-space basis of the graph off its vertices. One can equivalently test the simple circuits of length at most \(b\), because any such even \(C\) decomposes into edge-disjoint simple circuits within it.

Then the return amplitude is nonzero and has a deterministic fully polynomial-time relative approximation scheme. The phase condition is independent of the requested precision. Long connected even components may have **arbitrary** crossed phases between each other, including globally nonlocal ones. In particular, if the graph's girth is greater than \(b\), no phase test is needed at all. This is a logarithmic-girth condition combined with the absolute walk test, not a claim that any fixed girth suffices.

## 1. Exact isolation by component size

Use the scaled return polynomial \(\Xi(\zeta)\) of the preceding note, with constant term 1. It sums over even selected edge sets by \(\zeta^{|S|}a_S\), and \(|a_S|\le\prod_{e\in S}w_e\). Split the connected components of any selected even support into **short** (size at most \(b\)) and **long** (size at least \(b+1\)). Because each short component is cross-orthogonal to every vertex-disjoint even set, the actual ordered coefficient factors as the product of its short-component coefficients times the ordered coefficient of the union of all long components. We do not split the latter coefficient into individual phases.

Let \(Z_s\) be the hard-core polymer partition function for the short connected even components, with their respective ordered weights. Its polynomial can also be defined combinatorially as the sum over even sets all of whose components are short. Write \(Z_{s,G-W}\) for its restriction to the graph off \(W\). The return-walk inequalities imply the same deletion-ratio induction for \(Z_s\) as for the globally factorable model, because removing polymer species cannot increase any of the absolute sums. Hence \(Z_s\) has no zeros for \(|\zeta|\le R\), and
\[
           \left|Z_{s,G-W}(\zeta)/Z_s(\zeta)\right|
                         \le (1-\alpha)^{-|W|}.               \tag{2}
\]
Let \(\mathcal L\) range over vertex-disjoint families of long components, \(E(\mathcal L)\) their edge union, and \(V(\mathcal L)\) their vertex union. Decomposition of a selected support is unique. It gives the exact identity
\[
 \frac{\Xi(\zeta)}{Z_s(\zeta)}
       =\sum_{\mathcal L}
          \zeta^{|E(\mathcal L)|} a_{E(\mathcal L)}
                       \frac{Z_{s,G-V(\mathcal L)}(\zeta)}{Z_s(\zeta)} .
                                                                 \tag{3}
\]
The empty family has contribution 1. Distinct long components may be coupled in \(a_{E(\mathcal L)}\), even though they are vertex-disjoint. The ratio is analytic on a neighborhood of \(|\zeta|\le R\) because its denominator is nonvanishing.

## 2. A uniform analytic margin

The weighted nonbacktracking test, without any phase hypothesis, bounds the local absolute sum over **all** connected even edge sets:
\[
 \sum_{C\ni v} \left(\prod_{e\in C}Rw_e\right)
                  (1-\alpha)^{-(|V(C)|-1)}\le\alpha .
\]
This is the Euler-tour estimate from the return note; its proof only bounds nonnegative magnitudes. Summing over vertices, and replacing \(R\) by \(R_0\) for long components, gives
\[
 Q:=\sum_{|C|>b}\left(\prod_{e\in C} R_0w_e\right)
                      (1-\alpha)^{-|V(C)|}
       \le \frac{n\alpha}{1-\alpha}(R_0/R)^{b+1}\le\frac18 .     \tag{4}
\]
The sum over vertices counts each connected component at least once, which is enough for the inequality. For \(|\zeta|\le R_0\), by (2) the modulus of every long-family contribution in (3) is at most the product of its component weights in \(Q\). Dropping disjointness only increases this absolute upper bound. Thus
\[
                      \left|\frac{\Xi}{Z_s}-1\right|
                         \le e^Q-1\le\frac17 .
\]
In particular \(\Xi\) is zero-free on the smaller disk. This comparison does not approximate the entire circuit by discarding all long components at arbitrary precision; rather, it gives a controlled analytic ratio that can be computed to the full requested relative precision.

## 3. Computing all required long corrections

The analytic ratio in (3) has magnitude at most \(8/7\) on radius \(R_0>1\), so its Taylor prefix of order \(k=O_R(\log(1/\varepsilon+1))\) approximates its value at 1 to \(O(\varepsilon)\) additive error by Cauchy's coefficient bound. Since its modulus is at least \(6/7\), this is also \(O(\varepsilon)\) relative error. The constants are independent of \(n\). One may safely use the larger \(O_R(\log((m+1)/\varepsilon))\) order.

Only families with at most \(k\) total edges contribute to the prefix. Their number of components is at most \(k/(b+1)\). To enumerate them, choose a canonical root edge in each component. This costs at most \((m+1)^{k/(b+1)}\le2^k\) choices by (1). Enumerate the component sizes with sum at most \(k\) and each size at least \(b+1\), at most another \(2^{O(k)}\) factor. Enumerate anchored connected edge sets of those sizes by bounded-degree depth-first exploration; the product cost is \(D_\Delta^k\). Require components to be vertex-disjoint and even, and deduplicate families. This gives a singly exponential enumeration in \(k\), **even though** different long components need not factor and may be arbitrarily far apart. The fixed logarithmic cutoff, not a cutoff dependent on \(\varepsilon\), keeps the root choices affordable.

For each retained family, compute its full \(a_{E(\mathcal L)}\) from the original ordered Pauli product. Compute the needed exact truncated quotient of \(Z_s\)'s by formal division (constant term 1), or by a difference of their formal logarithms followed by a formal exponential. Their coefficients to this order are computable by the connected-support logarithm procedure of the return note: \(Z_s\) factors over disconnected edge restrictions, and on a small selected-edge restriction one can enumerate all subsets and test that each component is even and at most \(b\). Formal exponentiation of its truncated log gives the coefficients of \(Z_s\). Bit lengths remain polynomial for the same input-field and power-series denominator reasons as in the return note. This proves a deterministic polynomial bit-time ratio evaluation in \(m,1/\varepsilon\) and the input lengths.

The short polynomial itself is approximated relatively by its zero-free logarithmic expansion on radius \(R\), followed by multiplication by the exactly specified positive gate normalization and the estimated ratio. Using, for instance, \(O(\varepsilon/8)\) error in each of these operations suffices for final relative error \(\varepsilon\). No lower bound on the absolute size at the scale of a typical quantum amplitude is assumed.

## 4. Strict extension and comparison

On a pair of disjoint long cycles, place an early flip at a chosen vertex of the second cycle, then one gate of the first cycle with a \(Z\) there, and place the other flip of the second cycle at that vertex after it. The two full-cycle phases then have crossed sign \(-1\). Global phase factorization fails; so do both of the old sufficient phase tests. Nevertheless, at length much larger than \(b=O(\log n)\), the short condition is vacuous. For sufficiently small fixed nonzero rational weights the absolute resolvent condition is satisfied (each directed cycle has a geometric return), and the new theorem applies. Local bridge gates with sufficiently small nonzero weights can connect the two cycles without changing any even selection or invalidating the strict walk inequalities. The graph need not be planar for the theorem. This does not contradict the earlier counterexample with many fixed-length remote loops: there the aggregate long-loop tail need not satisfy (4) and the offending short phase cross is not accepted.

[Mann–Minko](https://doi.org/10.1103/PRXQuantum.5.010305) use a factorable connected-polymer representation for circuit amplitudes, and [Patel–Regts](https://arxiv.org/abs/1607.01167) provide the connected-support truncation machinery. The new step here is to require locality only up to a logarithmic component size, to retain arbitrary interactions of the other components in a bounded analytic quotient, and to compute its exact low prefix with the root-count tradeoff above. This is an extension of the specified return-amplitude computation and not a solution to P versus BQP itself.

Run `python3 verify_factor_pauli_long_phase.py` next to the closed-walk checker. It checks 64 exact random quotient identities and 105 long-component absolute terms, plus a connected fixture with two nonfactorable long cycles, a short cycle sharing a vertex, and a strictly accepted cutoff. The first Taylor coefficient at which the long phase changes the mixed example is checked exactly.
