# An angle-five pair of genuine 018s cannot give a nonunit 026 in rank at most 38

Zhang, Yongxian

Let K = 27I+J−9A for a hypothetical SRG(99,14,1,2). If rank over F7 of K is at most 38, two genuine neutral norm-18 fields at absolute scalar product 5 always give a **unit** norm-26 difference or sum. In particular, if genuine 026s are absent there are no such unordered 018 pairs at all: a5=0. This does not eliminate raw 026s from the lattice, forbid norms 26 of three signed 018s, or exclude the W+121 support by itself. No assumption about 016, 020, 024, 121, 226, 228, or 230 is needed.

Orient the two 018s as f,b so that f·b=−5; h=f+b has squared norm 26. The [adjacent-double theorem](../2026-12-29-121-018-adjacent-double/README.md) excluded two double coordinates independently of rank. If a double remains, orient h so it is +2 at x. Put Y=d_x−h, where d_x=(3I−A)e_x. Then Y is a genuine charge-one norm-21 field and x is one of its three isolated positive vertices. We eliminate this possibility. This theorem uses finite rank; some intermediate principal subgraphs pass both real spectral tests.

### The named graph on 35 points

The preceding theorem proves the full initial decomposition and verifies the 56 signed-station certificates for 68 singleton traces. We use its complete, unchanged 26 tagged 018 supports and its source for half embeddings. Fix the positive edge 01 of Y, and x=2. The 16 negatives of Y each have two known positive neighbors; the 21-site Y graph is fixed and labelled identically throughout. Each of f,b meets Y in eight sites. Off Y there are exactly six opposition sites O where both are nonzero and four negative tips for each separate field; these tips are adjacent to x. Together with the six original Y neighbors of x they expose all fourteen neighbors of x. The union H has 35 vertices. No other vertex carries f,b or Y. The 12 remaining signed traces are 13,28,29,48,52,54,56,60,62,63,64,67.

For each trace `jointall.cpp` tries the two embeddings on their common O with the role-preserving alignments described in the preceding theorem. Remember which pairs of sites have known adjacency (including known nonedges) and which are undetermined. Only reject a row when its possible completions all violate a necessary degree bound, common-neighbor bound or field equation. The full equations in each row are Af=−4f, Ab=−4b, AY=−2−4Y. Undetermined incidence edges may be pinned only if constant over all remaining row options. Saturated pairs forbid further common neighbors; two sites with two already known common neighbors are nonadjacent. Twelve passes is a limit on propagation, not a rejection condition. `complete35.cpp` exhausts all remaining undecided rows by branching. `isokeys.cpp` suppresses a board only on **literal equality of its permuted 35-by-35 adjacency and field signs**; it preserves the five original positives individually and the Y-negative/off-Y distinction. Tied signatures unrecognized by this test are harmlessly retained.

### The 64 remaining positions

Every vertex outside H has two distinct nonmate neighbors in N(x). Each such nonmate pair has exactly two common neighbors, x and the unique distance-two vertex that it labels. The other 20 distance-two vertices are already in H. Thus exactly 64 different physical labels must be filled once each. Enumerate the possible 35-bit neighbor mask of an exterior vertex: its Y part uses k positives and k+2 negatives with k≤3 as in the preceding paper. Its two 018 balance equations hold with at most three hits on either shore. Test degree and all currently available pair codegree bounds. In particular no pair already saturated inside H can recur in a mask. Each label fixes the two N(x) bits.

For every core i,j the remaining masks must realize respectively 14−deg_H(i) single hits and 2−Aij−|N_H(i)∩N_H(j)| double hits. Interval propagation over each of 64 separately labelled cohorts may remove impossible choices. Integral separation is also sufficient: for any **integer** prices on these equations, the sum of the 64 minimum attainable prices cannot exceed the price of the right-hand side. A floating-point update suggests prices only; every rejection recomputes this strict inequality in integers.

Both real matrices G+=11(A+4I)−2J and G−=K are positive semidefinite, since the nontrivial adjacency eigenvalues are 3 and −4. For a principal core block G, select a principal coordinate list L, integer matrix U and integer c, and set V=c(U+Uᵀ)−UᵀG[L,L]U. For a new column with known restrictions z on L, its lifted diagonal c²g−zᵀVz must be nonnegative (test the coefficient vector (−Uz,c)). For two proposed exterior columns with known adjacency choice e, the two lifted columns must have a positive semidefinite 2-by-2 Gram, giving an integer determinant test with signed 128-bit products. Only the **choice** of U is heuristic. Its entries are capped by 5000, c≤4096, core dimension≤35 and both Gram entries have modulus≤42; accumulation is signed wide integer, and the 2-by-2 products fit signed 128 bits. L need not be a maximal or nonsingular principal set for validity.

For any proposed column v in a given label, look for a compatible realization of every other label with adjacency 0 or 1. If adjacency 1 is used, the two classes cannot share more than one core neighbor, nor introduce an extra common neighbor for a saturated original/exterior pair. If they share two core sites the remaining demand of that pair must be at least two. For each original i, its remaining neighbor count simultaneous with v is 2−v_i−|N_H(i)∩v|, so intersect the label-wise lower and upper bounds. Four passes is only a relaxation. A further **bounded** search on the new neighbors of an original i imposes its full remaining degree, all its joint budgets, and unique labels. Two such neighbors cannot share more than two core sites; a neighbor with no mate already in H must be able to find a distinct possible mate among those with no such mate. The link of a vertex is seven disjoint edges. Any exhausted search budget always returns *possible*. No time limit is counted as infeasibility.

### Completing both ends of the positive edge 01

For each survivor, 0 and 1 need 5 or 6 neighbors each outside H. The unique common neighbor of the edge 01 is already in Y, so the two new sets are disjoint. At endpoint i choose all its distinct actual exterior neighbor masks, obeying all residual counts with every core j other than i. `pairedstar.cpp` finds every such 5- or 6-subset by a disjoint ordered 2+3 or 3+3 meet-in-the-middle. Three bits per core site suffice: at most six masks are added, no carry between coordinates. Check original budgets and distinct physical labels in both sets. In one set, exactly the vertices without an already known mate must pair with one another, all matchings being tried. Across the two sets, a vertex u adjacent to 0 already sees 0 as a common neighbor with 1. Since u and 1 are nonadjacent, it must meet exactly 2−|N_H(1)∩u| right-hand new neighbors, either zero or one. The same holds with 0 and 1 swapped. Hence the cross edges are a matching pairing the two lists of residual-one vertices; all permutations are tried. This determines the entire 45-, 46-, or 47-site principal graph, not just two unrelated star completions.

After checking all principal codegrees, compute rank_F7(K) exactly by modular elimination. For each terminal graph passing rank, the C++ replay tests actual integer quadratic forms; an independent standard-library verifier uses fraction-free symmetric elimination directly on both full integer matrices. Matrix order is the original H followed by each endpoint's chosen mask order. Nothing is inferred from a timeout, failed numerical PSD test, or an unverified LP.

### Reproduction and integer census

The fixed 120-iteration certificate search and all other retained-when-undecided limits in this archive are used uniformly. These limits determine the size of the deliberately enlarged domain sent for terminal enumeration; they are not mathematical hypotheses.

|trace|partial cores|completed labelled cores|literal representatives|first exact filters|both-end input cores|completed principal graphs|rank ≤38|real PSD too|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|13|0|0|0|0|0|0|0|0|
|28|0|0|0|0|0|0|0|0|
|29|0|0|0|0|0|0|0|0|
|48|0|0|0|0|0|0|0|0|
|52|0|0|0|0|0|0|0|0|
|54|119|880|111|0|0|0|0|0|
|56|0|0|0|0|0|0|0|0|
|60|0|0|0|0|0|0|0|0|
|62|27910|537612|90818|731|604|51281|0|0|
|63|447|2976|586|8|7|10403|24|0|
|64|3477|100352|14379|381|322|54879|149|0|
|67|9134|288036|41574|343|294|66277|0|0|

In total 182840 ordered candidate principal graphs reach the modular rank test; all 173 passing it fail a full real semidefinite requirement.

Python 3, Node.js (standard modules) and a C++17 compiler suffice. The upstream sibling directory must be the published adjacent-double package identified above. No LP package is required.
```sh
sha256sum -c SEALED.sha256
python3 -IB replay.py --strict
python3 -IB replay.py --restart
python3 -IB replay.py --upstream ../2026-12-29-121-018-adjacent-double
```
The last command verifies the preceding station certificates and reconstructs all 12 traces, rather than trusting the frozen restart. `--front` stops after reproducing the 35-site restart inputs. Supply `--trace 63` to replay just that trace. The restart contains the literal signed fields and graphs surviving the first filtering step (35 sites, 1463 rows). The quick independent `--strict` command decodes the ordered adjacency bitsets of every rank passer, independently verifies field-seven rank, and rejects with exact real integer congruences.

`coverage.json` commits the ordered 35-site generation and first filters. `terminal.json` commits all second filters, uncompressed per-trace matrix streams and strict-rank lists. In `board-ledger.tsv` the columns are: trace, zero-based core index in that trace's restart, first-star configurations, second-star configurations, compatible pairs of labelled stars, balanced cross-matching lists, match assignments, completed codegree-valid graphs, rank passers, real passers, existence flag, and the SHA-256 of the contiguous ordered block of matrices from that core. Matrix encoding is one unsigned byte for dimension followed by that many adjacency row bitsets in little-endian eight-byte words. The terminal sources also verify every strict witness with either integer separating forms or direct fraction-free congruences.
