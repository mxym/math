# Complexity of the cycle-span test for integer proximity

## 1. Scope and statements

Use the strongly connected observation model from the companion lifting theorem: a fixed rational invertible operator U on a d-dimensional space acts by U^i on the finite packet attached to the i-th edge of each finite directed path. Its uniform-radius question asks whether the integer kernel lattices, in their real kernels and the sup norm, have bounded covering radii over all paths. The graph, packets and operator are now explicit inputs. The already proved cycle criterion characterizes this property by inspecting a finite phase lift.

In the special case U=2I and one label vector a_e∈Q^d per edge, the phase period is 1 and the condition reduces precisely to

    every directed cycle γ has span{a_e:e∈γ}=span{a_e:e∈G}.       (1)

Indeed every cyclic type space is simply the line of its label, and the moving span is the full active span. Call a simple directed cycle **bad** if its label span is proper in the active span. We count simple directed cycles by edges up to cyclic rotation, not by walk length or chosen basepoint.

**Theorem.**
* For U=2I and one label per edge, the uniform-radius decision problem is coNP-complete, and the number of simple bad cycles is #P-complete under parsimonious reductions. The hardness holds with 0/1 label coordinates of support at most two and directed simple graphs composed of one ring of small choice gadgets. These graphs have maximum in- and out-degree at most three.
* The unrestricted explicit model of the companion lifting theorem has a deterministic test running in f(d) N^{d+O(1)} bit time, where N is the input length. Already in the scalar-operator, singleton-packet case, finding a bad cycle is W[1]-hard in d and under ETH neither decision polarity has a deterministic f(d)N^{o(d)} algorithm for arbitrary computable f. In the latter bound the labels may have logarithmic-bit integer entries, rather than 0/1.

The coNP conclusion is for the indicated scalar case. We do not assert coNP membership with arbitrary U when the explicit phase lift can be large as d varies. The #P statement is about the count of bad simple cycles in the scalar case, not the count of finite paths, real dependencies or lattice points.

## 2. Parsimonious reduction using first true literals

Take a Boolean formula with at least one variable and with clauses of lengths one, two or three. Work in the coordinate space with basis e_0,e_1,…,e_n, where n is the number of variables. Define

    L(i,0)=e_i,    L(i,1)=e_i+e_0.

An annihilating row ℓ with ℓ(e_0)=1 satisfies ℓ(L(i,a))=0 exactly when ℓ(e_i)=−a.

Make a ring of stages, one for each variable and one for each clause, with distinct consecutive boundary vertices before identification of the final boundary with the first. Each stage is a set of directed paths from its initial to its next boundary, with private interior vertices, and no other edges. To enforce a list of one or more tests along a branch, give its successive edges the labels of those tests in order; a one-test branch is subdivided and repeats its label so there is no one-edge shortcut or parallel edge. Thus every branch has length two or three in this reduction. At a variable stage for i there are two branches, enforcing L(i,0) or L(i,1).

For a literal l, define a(l) to be its truth-making bit for its variable i(l). At a clause stage with ordered literals l_1,…,l_s, branch j enforces all tests

    L(i(l_h), 1−a(l_h)) for 1≤h<j,   followed by L(i(l_j), a(l_j)).

This branch claims that j is the first true literal of the clause, not merely a true literal. All label entries are 0 or 1, with at most two nonzero entries. The graph is strongly connected: every private vertex reaches its next boundary, the boundary ring can be traversed, and any private vertex can be entered by its own branch. The in- and out-degree bounds and simplicity follow from private interiors. Directed simple cycles consist exactly of one complete passage around the ring using a choice at each stage; two such passages agree up to cyclic rotation if and only if all branch choices agree.

The span of all labels is the ambient space, since the variable stages supply both e_i and e_i+e_0. A selected cycle contains n independent variable tests. If a nonzero row annihilates them, it must have ℓ(e_0)≠0 (otherwise each ℓ(e_i)=0). Normalizing it by ℓ(e_0)=1 gives exactly the Boolean assignment selected by the variable branches. Annihilating each clause branch then forces that branch to be the first true literal of its clause. Conversely a satisfying assignment extends with exactly those clause branches, and its row annihilates the whole cycle. Thus satisfying assignments correspond bijectively to bad simple cycles. Each bad cycle has codimension exactly one, since its variable rows were already independent. This argument also permits repeated or opposite literals in a clause. Trivial degenerate cases of the source problem can alternatively use a fixed graph with zero or one bad cycle (a triangle with all edges having nonzero identical vector gives zero; for one use the above construction of one variable with a unit positive clause).

With the usual parsimonious 3-CNF encoding of a Boolean circuit (introduce a variable for each gate and impose its gate equality and the accepting output), every accepting input has a unique assignment of the new bits. This shows #3SAT with these clause lengths is a #P-complete source under parsimonious reductions. The construction is polynomial in input length. For #P membership, name a cycle by its edge sequence starting at its least-numbered vertex. Every simple cycle has exactly one such sequence. A polynomial-length nondeterministic certificate can encode its length and this sequence with uniquely specified padding; validity and rank deficiency are verified by rational elimination. Thus each cycle counts exactly once. Existence is in NP by the same certificate, so (1) is in coNP for scalar U. The reduction gives both hardness claims.

## 3. A parameter algorithm and lower bound

For the general explicit model let q be a valid period as in the companion theorem; the universal q=lcm(1,…,2d^4) depends on d only. In a lifted strongly connected component H, write E_θ for the rational cyclic span of a type, V_H for the sum of all its E_θ, and M_H=(U^q−I)V_H. A bad closed walk has a type-span F which does not contain M_H, and hence F is a proper subspace of V_H. Taking a simple cycle from that walk also gives a bad cycle. Conversely a bad cycle is a bad closed walk.

Any type-span F that is proper in V_H can be generated as a sum of at most d−1 of its E_θ: greedily add one that increases the dimension until reaching F. Enumerate all subsets of up to d−1 active types (including the empty set); for their span F, discard if it contains M_H. In each remaining case retain exactly the edges whose every slot type has E_θ⊆F, and test for a directed cycle. If this graph is cyclic its cycle span lies in F and is bad. If some bad cycle exists, its span F is enumerated, so it survives that test. This replaces an exponential enumeration in the number of edges by a polynomial of degree O(d).

The lifted graph size and the number of types are at most q times the amount explicitly encoded. Each E_θ is formed from at most d powers of U^q on U^r a_θ; exponents are O(qd) and the rational degrees and numerator/denominator bit sizes have at most a factor depending only on d times a polynomial in N (clear a common denominator and use integer matrix powers). Rank computations and graph searches take polynomial bit time. The number of trials is at most f(d) N^{d−1+O(1)}, giving the stated bound. This is a decision algorithm for a varying graph, not a claim to construct local horizon tables in that same time.

For the lower bound reduce from k-Clique on a loopless undirected graph with vertex names 1,…,n. Choose d=k+1 and U=2I. There are k choice stages, one per prospective clique position i, with branch test e_i−v e_0 for every vertex v. For every pair of positions i<j there is a stage whose branches correspond to the two orders of each actual graph edge {u,v}, and the branch carries the two consecutive tests e_i−u e_0, e_j−v e_0. Use private intermediates, duplicating a sole test if needed. The resulting cyclic graph is strongly connected when all stages have a choice. Handle trivial inputs (e.g. n<k, k≥2 with no edges, or k≤1) separately by a fixed instance of the appropriate answer; in nontrivial cases n≥2. The active span equals the entire space because the vertex-choice stages contain different vertices and thus their label differences span e_0.

A nonzero row annihilating a full cycle necessarily has ℓ(e_0)≠0 and hence determines exactly the selected integers ℓ(e_i)/ℓ(e_0) at each position. Every pair gadget then forces these values to be adjacent in the original graph; equality is excluded because the graph has no loops. Conversely the choices from any clique make such a cycle. The reduction has polynomial output size, with coefficients of magnitude at most n and d=k+1. It preserves the parameter up to additive one, so establishes W[1]-hardness in d for bad-cycle existence. The classical clique bound of Chen, Huang, Kanj and Xia gives, under ETH, no f(k)n^{o(k)} algorithm for Clique. Since N is polynomial in n and k here, an f(d)N^{o(d)} procedure for the radius decision (either polarity) would violate that bound. The maximum-degree-three and 0/1 restrictions above are only asserted for the #3SAT reduction, not for this parameter reduction.

## 4. Prior and meaning

The phase reduction to periodic tests for real linear observability in automata with dropouts precedes these results, and is already credited in the lifting theorem. Here the new decision reduction depends on *changing observed linear vectors* at stages, even though the operator is always 2I. The counting obstruction applies to graphs whose ordinary simple cycles are straightforward to list as branch choices and whose unfiltered cycle count is a product of the numbers of choices: it is the **rank-deficient subset** that encodes truth consistency. No hardness conclusion follows for a model with just one fixed nonempty measurement vector and variable erasures. The reductions are abstract complexity results for explicit rational systems and do not concern any deployed system.
