# A 21/20 inapproximability threshold for quadratic circuit width

For every fixed α<21/20 with α>1, it is NP-hard to distinguish a pure quadratic polynomial f over F₂ of Montanaro width w(f)≤k from one with w(f)≥αk. This strengthens the explicit 49/48−ε factor of [Ji, Liu and Zhou, TQC 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.TQC.2026.7) in the same degree-two model. Separately, factor 1+1/1500 is already NP-hard when every variable is in at most 102399 quadratic monomials, an absolute constant. The larger factor is not claimed under that bounded-occurrence restriction.

The result concerns the optimization of the normalization in [Montanaro's quantum circuit-to-polynomial representation](https://arxiv.org/abs/1607.08473), not BQP-hardness of evaluating a quadratic gap (which is polynomial-time), and not a separation of P and BQP. We use the twin-clique idea of Ji–Liu–Zhou with a different signed-constraint encoding and a simpler bound on invalid merges. This differs from the earlier [sparse cubic Max-Cut identity](./FactorSparseCubicWidthAndGap.md), which left the strongest known explicit factor unchanged.

## 1. Transfer from signed binary constraints

Let I be an instance with n Boolean variables and m unit-weight binary constraints of the form z_u⊕z_v=β_e, with u≠v; parallel constraint occurrences are allowed. Remove isolated variable names. Let Opt(I) be the maximum number simultaneously satisfied. Given an integer K≥2, construct a simple graph Q(I,K) whose edges are the quadratic monomials of the output.

For each constraint e introduce K disjoint **preferred** pairs of distinct symbols (a_e^j,b_e^j), 1≤j≤K. Add their K matching edges. Order the two endpoints u,v of e. At u designate a_e on this incidence; at v designate a_e for β_e=0 and b_e for β_e=1. Here designating a symbol means taking all its K copies. For each variable v add two cliques:
* its designated clique contains all designated copies from each incident constraint;
* its complementary clique contains all copies of the opposite symbols from those constraints.

Use the **union** of these edge sets and the preferred matching, not a sum that would cancel redundant edges modulo two. The preferred edges are not among clique edges, since each constraint has distinct endpoints and contributes only one type to each clique. The polynomial has exactly N=2mK symbols. If every source variable has incidence count at most Δ, each output symbol belongs to at most two cliques of size at most ΔK, and to one preferred pair; its monomial occurrence count is at most 2ΔK−1. Constructing the graph and all monomials is polynomial time for fixed K, even for unbounded source incidence.

We will prove the transfer inequality

    K(2m−Opt(I)) − 6n   ≤   w(Q(I,K))   ≤   K(2m−Opt(I)).             (1)

Here and below the width of a simple graph means the width of the sum of its edge monomials. A wire is a sequence of distinct symbols with internal Hadamards between consecutive symbols. Such consecutive symbols must be an edge of Q, and any edge between symbols on separate wires must be supplied by a CZ while both symbols exist. A quadratic monomial from a Hadamard cannot be canceled by a diagonal gate using the same symbols: the predecessor and successor symbols never coexist. With N symbols and h internal Hadamards the width is N−h.

**Completeness.** Fix any assignment x and merge every preferred pair on a satisfied instance constraint into a two-segment wire, and no others. For each satisfied constraint, orient all these wires so that at a vertex v its designated symbol is early for x_v=0 and late for x_v=1. This gives the same orientation at both ends because the constraint is satisfied. All other symbols are permanent. Each designated clique can therefore be realized by diagonal gates all before or all after the layer of internal Hadamards, according to x_v; the complementary clique can be realized in the other phase. If a graph edge belongs to more than one clique, place its gate only once in one compatible phase. The preferred edges of unmerged pairs are diagonal gates on permanent wires. The result saves K times the number of satisfied constraints.

**Clique limit.** In any circuit, at most one H edge can have both ends in a fixed clique. Two such edges on one wire would force a nonconsecutive clique pair on that wire, which is a monomial the circuit cannot produce. On distinct wires the two H edges have distinct early and late symbols. One requires the early endpoint of the first to coexist with the late endpoint of the second, and also the reverse pairing. Those CZ gates require contradictory strict orders of the two H transitions. This remains true when the transitions are part of much longer wires.

**Soundness.** Call an H edge bad if not preferred; it then belongs to a designated or complementary clique. There are at most 2n bad edges by the clique limit. A preferred H edge is tainted if an endpoint is incident to any bad H edge, and there are at most twice as many tainted preferred H edges as bad edges, because the preferred graph is a matching. Every other preferred H edge, called clean, is on a wire of exactly its two segments. At a fixed source vertex, all designated symbols on clean pairs, across constraints and across copy indices, must have one common chronological side. Otherwise their required designated-clique CZ and their required complementary-clique CZ give opposite strict orders of two separate wires. Even if they are copies of the same constraint they are on distinct clean wires, and the identical argument applies. Set x_v=0 for the common early side and x_v=1 for the common late side; if none are present assign arbitrarily. Across each clean preferred pair the two chronological sides are opposite, so the two source colors agree or disagree exactly as required by β_e. Each source constraint has at most K clean copies. Thus the circuit has at most K Opt(I)+6n H edges, yielding (1). This lower bound places no restriction on the number of segments on a tainted wire.

## 2. The 21/20 factor

Use the constant-gap Max-E3-LIN2 theorem of [Håstad, Theorem 5.4](https://www.cs.umd.edu/~gasarch/TOPICS/pcp/hastadopt.pdf), in which s three-variable parity equations have satisfaction at least (1−δ)s or at most (1/2+δ)s. We use the cube gadget in the proof of his Theorem 5.14, retaining its explicit total number of constraints. Here is its unweighted version.

On the eight vertices of the three-dimensional cube put inequality on each of the twelve cubical edges and equality on each of the four opposite-vertex diagonals. The terminals for a 3-XOR clause are the cube vertices 011, 101, 110, and the vertex 000 is a single reference variable shared between clauses. Each clause has its own other four vertices. In the gauge where the shared reference variable is zero, for a fixed assignment to the three terminals the maximum number of the sixteen constraints satisfiable over the four auxiliaries is twelve if their parity is zero, and ten otherwise. This identity follows by enumerating the sixteen auxiliary words for each terminal word; the accompanying checker verifies all eight terminal cases. For a parity-one clause flip the literal at one terminal, equivalently toggle the signs of its incident constraints. Simultaneous complement of all colors preserves every binary XOR constraint, so assuming reference zero costs nothing. Hence the total number of constraints is m=16s, and the two cases of the source instance give

    YES: Opt(I) ≥ (12−2δ)s;        NO: Opt(I) ≤ (11+2δ)s.

The source variables may have unbounded degree and the signed constraints can repeat, neither of which affects (1). The variable count is n≤2m=32s. Define the integer target threshold k=floor(K(20+2δ)s). Then

    YES: w ≤ k;
    NO:  w ≥ K(21−2δ)s − 192s.

The ratio of the NO bound to the unrounded YES bound is

    (21−2δ−192/K)/(20+2δ).

Taking a sufficiently small fixed rational δ and then a sufficiently large fixed integer K makes this ratio greater than any specified α<21/20. Rounding the YES threshold down cannot harm either implication. The reduction is deterministic and polynomial time for those fixed choices; it outputs only simple quadratic graphs. This is stronger than the previous 49/48−ε factor for this Montanaro width, without asserting an optimal approximation threshold.

## 3. A bounded-occurrence variant by degree splitting

For completeness we give an explicit independent constant degree bound, at a smaller ratio. Before applying (1), split every source variable of incidence d≥1 into q² copies, where q=ceil(sqrt d), assigning each incidence to a distinct copy. The remaining copies have no original constraint. Inside each cluster use the standard degree-eight [Margulis–Gabber–Galil expander](https://doi.org/10.1016/0022-0000(81)90040-4) on Z_q². In the common explicit form (see also [Hoory–Linial–Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf)), generate edges from (x,y) to (x+2y,y), (x+2y+1,y), (x,y+2x), (x,y+2x+1), modulo q, for each (x,y), treating each forward incidence as one undirected edge. Keep multiplicities, remove loops, and make each retained edge **three** parallel equality constraints.

The cited second eigenvalue bound 5√2 for adjacency prior to dropping loops gives, for a set S of at most half the cluster, at least (8−5√2)|S|/2 crossing expander edges. This follows by the Rayleigh bound on the mean-zero part of its indicator; removing loops does not change the boundary. Three repetitions give more than |S| crossing constraints if S is nonempty. Round a cluster to its majority color. The gained equality constraints are at least the number of changed copies, while the number of original constraints lost is at most that number. Thus sequential majority rounding proves that the new optimum is **exactly** the old optimum plus L, the total number of added equality constraints. This works also for q=1, when no equality constraints are added.

Since q²≤2d, the split instance has n′≤4m=64s variables. Its maximum incidence count is at most 1+3·8=25, and L≤3·4n′≤48m=768s. Its total number of constraints is m′=m+L. Use δ=1/16 in the PCP gap and K=2048 in (1). The unrounded YES threshold for the width is

    K(2m′ − L − (12−2δ)s) = K[(20+2δ)s+L] ≤ K·(6305/8)s.

The NO excess over that same threshold is at least

    K(1−4δ)s − 6n′ ≥ K·(9/16)s.

The multiplicative gap is therefore at least 1+9/12610, strictly greater than 1+1/1500. The target monomial occurrence bound is 2·25·2048−1=102399. The large value is an explicit constant, not a sparsity assumption on the original PCP graph. All graphs and constraints in this bounded-degree reduction are deterministically constructed; no sampling or conjecture about expansion is used.

Normal replay:

    python3 theoretical-cryptography/verify_factor_quadratic_width_gap.py

The checker verifies the cube tables, generates the simple quadratic graphs, and independently checks timing feasibility in small wire-path instances. It also replays finite expander/majority examples and the exact ratio and degree arithmetic. The proofs use fixed PCP and expander theorems, not the finite sweep for those general statements.
