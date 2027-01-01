# Eleven ordinary occupants on an edge: at most two are peripheral

Zhang, Yongxian.

In a hypothetical SRG(99,14,1,2) of station rank 38 **with no ordinary light pair**, a physical edge traversed by eleven ordinary 016 axes is peripheral in at most two of them. A light pair here means two distinct ordinary axes which share a full square and have absolute scalar product two. No particular short shell is assumed absent. This statement does not exclude an edge having eleven ordinary occupants of other types.

## Three peripheral axes: the complete finite board

Orient all eleven axes positively at p, negatively at q. Use the twelve paired exclusive tips through pq (v_j on the p side, w_j on the q side). These are named so v_j and w_j are neighbors. Write S_i for the full labels of axis i: three on a central edge, two on a peripheral edge. Write A_i and B_i for its three labels on the p and q sides respectively. We index sets by bit masks in the replay.

The [thirteen-edge theorem](../2027-01-02-ordinary-coedge-cap-thirteen/README.md) already gives y≤3 at t=11. If y=3, evaluating every row of the [twelve-tip relaxation](../2027-01-02-ordinary-no-uniform-four-edge/README.md) before its minimum gives s=9 and c₅=0 in all five occupied-label profiles. Each profile has a fourfold square. The three remaining labels must occur as the private labels of three different axes on each side. Normalize the p assignment by their order of occurrence, and permit both derangements on the q side. The same axis cannot use the same private label on the two sides; it would be full.

On the nine full labels the unused-pair graph has 36−(3·11−2·3)=9 edges. Generate every unlabelled such graph. Choose the three two-label blocks of peripheral occupants and decompose all remaining used pairs into triples for central occupants. The end-mate condition, degree checks, and full generator are the ones in the thirteen-edge theorem. They give 771 graphs, 6,005 labelled two-block choices and 6,190 decompositions, without needing to avoid duplicate isomorphic designs. The standard signed four-anchor test in the rank-38 six-dimensional space leaves just ten boards. Two axes with a common full label have product +4, and the other possible products are 0,1,2. Thus each residue occurring in this computation lifts to a unique actual integer product.

There are 72 remote sites outside the 27 consisting of p, q, their triangle cap and the 24 exclusive tips. Each through-axis has four positive and four negative sites there. Two axes cannot have the same sign at a remote site: equal sign at a second site besides p or q forces the common square through pq, which contains no remote site, by the [same-shore implication used in the upstream proof](../2027-01-02-ordinary-coedge-cap-thirteen/README.md). Consequently the number of remotely cancelled stations between axes i and j is exactly

    r_ij = 2 + |A_i ∩ A_j| + |B_i ∩ B_j| − G_ij,

where G is their ordinary Gram matrix. This is zero for intersecting full-label blocks and 2−G_ij otherwise. The number of cancellations on t retained axes is at least 8t−72; each axis supplies at most eight. Apply these tests also after deleting one axis. The finite.cpp replay uses both allowable fourth-anchor residual types (zero and nonzero isotropic, as in maskgram.cpp), retaining **all distinct labelled Gram matrices** instead of the first success. It gives eighteen matrices on the ten boards. With the two q-side cycles this makes 36 choices. Explicit simultaneous relabellings of the twelve physical labels and eleven axes, preserving both end triples and the actual Gram entries, carry these to three representatives (32, 2 and 2 choices). The program checks each permutation and then tries every legal p-side mate matching. No q-side matching is guessed or assumed identical.

## A one-sided key for every remote site

Look only from p. Each remote site x, being nonadjacent to p, has exactly two neighbors in N(p). Neither is q. If one is the triangle cap, the other is a unique exclusive tip v_j, and we call {j} its key. Otherwise its key is the pair of distinct exclusive tips that it sees. Mated tips cannot form the pair: their common neighbor p is already unique. Conversely every singleton and every nonmate pair have one distinct remote site. For the singleton, the cap and v_j are nonadjacent with common neighbor p; their other common neighbor is not q or any of the exclusive tips. For a nonmate pair their other common neighbor cannot belong to N(p), which is a matching; nor can it be q or a q-side other tip, since any q-side tip sees only its partner on the p side. There are 12 singleton and 60 pair keys, exactly 72 in all.

At each key allow at most one positive owner i and at most one negative owner j, possibly neither. If both occur then i≠j and r_ij>0. A negative owner cannot meet A_j in its key because v_a (a∈A_j) and x would both be negative in the same ordinary core and its shores are independent. For a positive owner i, let H be the intersection of its key with A_i. The core supplies the following necessary masks across the four remote positive sites of i:

* If i is peripheral, put S_i={a,b}, A_i={a,b,c}. The four H are precisely {c}, {a,b}, {a,c}, {b,c}, each once.
* If i is central, |H|=1 or 2, and for each a∈A_i the number having H={a} equals the number having H=A_i minus {a}. This weaker condition suffices; in particular the proof does not demand one prescribed orientation of a central axis.

For reproducibility, the verifier extracts these identities on all 32 edges of the explicit 8+8 ordinary core (16 central, 16 peripheral). It does not infer them from partial drawings.

Each axis has four remote owners of each sign. Charge each pair of opposite owners once to r_ij. Finally at v_a the field equation Af_i=−4f_i gives the exact remote signed neighbor sum

    4 [a ∈ A_i] − 1 + [mate(a) ∈ A_i] − [a ∈ B_i].

Indeed v_a has the old neighbors p, its p-side mate, and w_a, with values +1, −[mate(a)∈A_i] and +[a∈B_i], and has field value −[a∈A_i]. The remaining contributions are from precisely the remote keys containing a.

Form the station-count equations just described, with one nonnegative variable for every allowed key/positive/negative-owner choice. The matching counts of the three representatives are 34,46,46. Every listed integer multiplier vector has nonnegative product with **every** admissible column, and strictly negative product with the right side. The contradiction therefore applies even to arbitrary nonnegative real column counts. Only the p-side key is used, not any spectral floating-point rejection or search for an integral completion.

**Replay.** With a C++17 compiler and the Python standard library run `python3 -IBu verify.py`. Put the two linked upstream compound-edge and nonuniform-edge directories beside this directory or pass their exact paths by `--up` and `--prior`. The replay starts with all nine-label graphs, constructs the actual finite survivors, checks both q-label cycles, exhausts all three lists of physical mates, and checks all 126 integer certificates column by column.
