# The physical gate-incidence threshold is two versus three

We count actual listed gates; in particular, a SWAP-like primitive counts as one two-qubit gate even when it transports a state into a fresh qubit. The graph has the physical qubits as vertices and one edge per listed two-qubit gate, including multiplicities. The input is a computational basis product state, and the readout is one final computational-basis bit.

* If every physical qubit occurs in at most **two two-qubit gates**, the output probability can be computed deterministically in polynomial time (exactly over a fixed algebraic gate alphabet).
* The same promised decision is **PromiseBQP-complete** with at most **three gates of any kind per physical qubit**, no intermediate measurements, and all-zero input. All two-qubit gates are the single fixed involution \(G=\mathrm{SWAP}\,CZ\); all other gates are \(H,T\). The two-qubit interaction graph is a simple square-grid subgraph, and the ordered two-qubit gate list can be fixed as a function of only width and size parameters, independently of the programmed computation. For every fixed \(0<\beta<1\), one can simultaneously require girth \(\Omega(N^\beta)\) and only \(O(N^{1-\beta})\) vertices of degree three, where \(N\) is the number of physical qubits.

No statement is made that changing the native alphabet preserves the sharp lower threshold, or that P differs from BQP. In particular synthesizing \(G\) with CNOTs before counting them would be a different promise.

## 1. Compress each physical worldline to one tensor

Write the circuit probability in the density-operator picture, with local four-dimensional Liouville spaces. A two-site channel \(\Phi\) is a 16-by-16 matrix. Group its rows and columns as a local output-input pair on the first site versus the second, yielding the exact expansion
\[
                  \Phi=\sum_{a,b=1}^{4} E_{ab}\otimes M_{ab},
\]
where \(E_{ab}\) is the local 4-by-4 matrix unit on the first site and the 16 local matrices \(M_{ab}\) are blocks of \(\Phi\). This uses no diagonalization, and it can be done separately at each gate.

Fix one index \((a,b)\) on each two-site occurrence. Then the input product density breaks into separate one-site lines. On each line multiply its local channel factors in their actual temporal order, including its arbitrary single-site gates, and close the line with the appropriate final effect (identity on unmeasured sites). This gives a tensor on each physical vertex with one dimension-16 index for each incident **occurrence**. Sum over all indices to get exactly the original probability.

With occurrence bound two, the vertices are scalar, vector or matrix tensors. Each component is a path or cycle, including a two-parallel-edge cycle. Contract it from one end, or take a trace of a matrix product around a cycle, transposing index order where needed. This takes polynomially many field operations. For a fixed alphabet in a finite algebraic number field, a fixed coordinate basis and common denominator give polynomial bit complexity: the local entries and field structure constants are fixed, and each intermediate coordinate is a sum of at most exponentially many products of \(O(T+N)\) such entries, with denominators dividing a fixed constant to that power. Exact comparison with the rational gap thresholds is polynomial in their bit lengths. For uniformly specified efficiently evaluable unitary gates, one can replace every matrix entry by a dyadic rounded value accurate to \(O(\varepsilon/(T+1))\) and contract the resulting network with exact rational arithmetic. Each rounded unitary has norm at most \(1+O(\varepsilon/(T+1))\); telescoping bounds the final amplitude-vector and probability error by \(O(\varepsilon)\), and denominator and numerator lengths are polynomial in the circuit size and \(\log(1/\varepsilon)\). The exact-alphabet claim suffices for the dichotomy.

More generally in a subcubic occurrence graph with \(k\) degree-three vertices, fix all indices on edges incident to those vertices (at most \(3k\)). What remains again contracts as paths and cycles. Thus one gets a deterministic \(16^{3k}\operatorname{poly}(N,T)\) bound in this parameter, not a guarantee when \(k\) is an arbitrary sublinear power of \(N\).

## 2. A programmable identity or controlled phase using the same two interactions

Use the companion identity \(G(|\psi\rangle|0\rangle)=|0\rangle|\psi\rangle\), valid also for input entangled with other sites by linearity. Thus the same \(G\) can carry each current work qubit into a fresh site. For coupled pairs with arbitrary live inputs,
\[
    G^2=I,\quad G(I\otimes X)G=X\otimes Z,\quad
    H S H=e^{i\pi/4}e^{-i\pi X/4},\qquad S=T^2.
\]
Two consecutive logical \(G\)'s with all local pulses turned **off** implement identity. To turn them **on**, the chronological logical word is
\[
  H_1,\quad G,\quad H_2,S_2,H_2,\quad G,\quad
                   H_1,\ S^\dagger_1,\ S^\dagger_2 .
\]
In matrix order this is
\((S^\dagger\otimes S^\dagger)(H\otimes I)G(I\otimes HSH)G(H\otimes I)\).
The conjugation turns the rotation into \(e^{i\pi/4}e^{-i\pi Z\otimes Z/4}\), and the final two inverse phase pulses yield **exactly** \(CZ\), including global phase. Write each \(S\) as two \(T\)'s, each \(S^\dagger\) as six \(T\)'s. The two physical \(G\)'s need not act on the same sites: move the logical row to fresh sites between them.

## 3. One fixed ordered grid schedule, with room for each pulse

Use the standard exact \(\{H,T,CZ\}\) source alphabet. It is universal for bounded-error decisions. Convert a listed source circuit to a sequential nearest-neighbor circuit on a line by standard SWAP routing and the exact \(\{H,T,CZ\}\) decomposition of SWAP. Take its logical width \(W\ge2\) and instruction upper bound \(s\ge1\); relabel the specified final output as logical column 1 (routing at the end if needed). At each of \(s\) rounds reserve a single-site program slot and \(W-1\) optional controlled-phase gadgets, one for each adjacent column pair in ascending order. For an \(H\) or \(T\) source instruction, use that one-qubit program slot on the requested column, with all phase gadgets off. For a source \(CZ\) activate just its matching gadget. Unused rounds are identities. There is no outcome-dependent feedforward.

Here is the physical schedule. Use \(W\) columns and rows from \(0\) through \(2WsL\), where \(L\ge32\) is the integer spacing. Perform vertical \(G\)'s from each row to the next in ascending order of rows, on every column, after that row's local work. The row after each transport is the full live register, and all retired sites are in zero. Round \(i=0,\ldots,s-1\) has base row \(b_i=2WiL\). Its single-site program slot is at \(b_i+1\). For adjacent pair \(j,j+1\) (\(1\le j<W\)), the two horizontal \(G\)'s occur at \(b_i+(2j-1)L\) and \(b_i+2jL\). These horizontal gates always occur whether the optional gadget is active or not. The pre-pulse occupies the row just before its first \(G\), the four middle-target pulses the next four rows, and the seven post-pulse positions the next seven rows after its second \(G\) (with pulses on different columns allowed at the same row). Transports insert identities on the logical labels. Thus no two local pulses use the same site and none uses a horizontal-gate site. The dimensions and all two-qubit gates and their order are determined by \(W,s,L\) alone. The output is column 1 on the last row.

Every physical site has at most one incoming and one outgoing vertical \(G\), and at most one horizontal \(G\). Every such horizontal endpoint is a vertex of degree three and has zero single-site gates. All other sites have at most two vertical gates and one single-site gate. Neighboring sites share only one actual gate; the graph is visibly a subgraph of the bipartite square lattice. A simple cycle must have two or more horizontal moves on distinct rows, so has at least \(2L\) vertical edges and at least two horizontal edges. Indeed the two horizontal gates of an optional gadget give such a rectangular cycle of length \(2L+2\). Consequently the girth is exactly \(2L+2\). The total size is \(N=W(2WsL+1)\), with exactly \(4s(W-1)\) branch vertices.

To obtain the quantitative promises, put \(B=W(2Ws+1)\) and \(L=32B^a\) for any fixed integer \(a\ge1\) with \(a/(a+1)\ge\beta\). Then \(N=\Theta(B^{a+1})\), \(L=\Theta(N^{a/(a+1)})\), and \(4s(W-1)=O(B)=O(N^{1/(a+1)})\). The output circuit and graph are explicit and polynomial in the source size, with no approximate gates, postselection, or hidden state preparations. Expanding each fixed native \(G\) into ordinary Clifford gates proves containment in PromiseBQP, not preservation of the graph after such expansion.

## Relation to earlier simulation and compilation methods

[Markov and Shi](https://arxiv.org/abs/quant-ph/0511069) connect circuit simulation with contraction width and give broad low-treewidth tractability; our worldline contraction here is its degree-two specialization. [Zhou and Aharonov, Definition 8 and Appendix C](https://arxiv.org/html/2102.02991) already put a one-dimensional computation into a spatially sparse grid by transporting logical states into fresh columns. That transportation principle is not new. The points here are the sharp native incidence distinction, a **single fixed entangling involution for transport and processing**, the fixed two-qubit schedule with program-dependent local pulses only, and how it retains the actual degree-three bound even with high girth. Neither high girth nor a small fraction of branch sites is a substitute for a bound on the absolute width needed for contraction.

[Exact regressions](verify_factor_three_gate_incidence.py) check both programmings of the shared two-gate tile, row-by-row compilation, grid girth and incidence, and the low-degree contraction on small field-valued examples.
