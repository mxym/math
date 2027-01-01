# Twelve is the ordinary edge cap; its occupied squares are not fivefold

Zhang, Yongxian.

In a hypothetical SRG(99,14,1,2) of station rank 38, **assume no ordinary light pair** (two ordinary 016 axes sharing a full square with absolute scalar product two). No additional short-field hypothesis is made. If a physical edge is traversed by t ordinary axes, then

* **t≤12**.
* At t=12 every occupant is central, no square through the edge is occupied by five ordinary axes, and its deficit δ is at least 24. Here δ=Σ j(4−j)c_j, with c_j the number of full labels of occupancy j.

Equivalently every edge on a fivefold square has at most eleven occupants. These are necessary properties, not a complete graph exclusion.

## All thirteen-occupant edges

By the [thirteen bound and centrality theorem](../2027-01-02-ordinary-coedge-cap-thirteen/README.md), only t=13 with thirteen **central** occupants needs elimination. Retain the notation of that theorem: s full labels, the t axes are triples of these labels, and G is the simple graph of unused pairs. A label used j times has degree s−1−2j in G. The complement decomposes into the actual triples and G contains a matching of size at least s−6. The four-anchor test only uses the necessary residues +4 on intersecting triples and 0,1,2 on disjoint ones.

The verifier regenerates all 18 scalar occupancy multisets for t=13 from the [nonuniform-edge table](../2027-01-02-ordinary-no-uniform-four-edge/README.md), before minimizing any deficit. The [nine-unit proof](../2027-01-02-ordinary-coedge-deficit-nine/README.md) already excludes the multisets 3·4⁹ and 1·2·4⁹. The remaining **16** domains and exact stages are in domains.json. They yield 1,910,450 marked missing-graph templates and 703,676 triple decompositions, with zero finite lifts and zero untested designs.

We use precisely the complete missing-graph generator and coherent Gram test from the thirteen bound, except that the default occupancy on the unmarked vertices is now allowed to be g=3 instead of 4. For a exceptional labels and r=s−a regular ones, the induced base graph has maximum degree b=s−1−2g and minimum degree max(0,b−a). Attach its prescribed deficits to the exceptional vertices, whose target degrees are still s−1−2j_i; then complete pairs among the exceptions. An automorphism must preserve the marked and regular sets (their prescribed occupancies differ). All exact-twin pruning, degree-preserving permutation tests, graph completions, triangle decompositions and actual four-anchor residue tests are thus unchanged. The driver pins the source files and makes just the indicated one-line change to the default degree. The formerly subcubic core generator enumerates by its supplied integer bounds and also works for upper bound five. Each of these sixteen domains has an occupancy-four anchor.

## Twelve axes and a fivefold square

Suppose now t=12 and five sources share a square through pq. They are all central. At p orient pq positive–negative. Across the twelve labels the five sources have triples {i,aₗ,bₗ} with common square label i and ten different wing labels aₗ,bₗ (1≤l≤5). The eleventh other label m is the mate of i. Any of the seven external axes also gives a triple of these twelve labels. It cannot use i or both wings of one source: i is a fivefold already and two shared full labels identify an axis. So an external axis either takes three wings from different sources or two such wings and m. Call the latter number x; x≤4 because two fivefold squares cannot share an edge. These deductions use the [fivefold edge packing](../2027-01-02-fivefold-ordinary-edge-packing/README.md).

The five source Gram matrix is 5I+4J modulo seven; its inverse is 3I+4J. Its determinant is 5⁴·4, a nonzero square, so in the square-determinant six-dimensional neutral space its orthogonal complement is a single square line. Encode one external axis by its five integer products v with the sources and its residual coordinate r. Each source with a selected wing has product 4; each other source has product in {0,1,2}. The necessary norm equation is

    3(v·v)+4(Σv)²+r² = 2 mod 7.

There are 1480 choices of (v,r,wing choices), including both kinds. Test two rows via 3(v·w)+4(Σv)(Σw)+rr′: if their triples meet in one label the residue is 4, if disjoint it is in {0,1,2}, and if they meet in more than one label the pair is impossible. Choose seven compatible external rows, with exactly x of the two-wing type. For x>0 distinguish one such row first; otherwise distinguish a three-wing row. The five sources may be permuted, each wing-pair exchanged independently, and the residual line reversed. Hence this first row may have sorted v, all its selected wings in the low-bit positions, and r in {0,1,2,3}. No subsequent row is individually normalized. The remaining rows of each type may be chosen in increasing index order. The search uses **all** x=0,…,4, without requiring an external bound on x from other incidence prices.

As a necessary final incidence condition each of the ten wings has total occupancy at most four, and the ten vertices admit a physical mate matching avoiding all pairs of wings in any of the twelve triples. This follows even if m is not itself used: the complementary pair (i,m) is physically forced. Before these last two conditions there are respectively 40,824, 0, 56, 0, 0 completions; after them there remain only the 56 at x=2.

The labels through pq account for eight support stations of each axis (p,q and three exclusive neighbors on either side); its remaining eight are in the **72** stations outside p,q, their common cap and all 24 exclusive neighbors. A remote station cannot be shared with the same sign: two common positive sites (one being p) or two common negative sites (one being q) force the same common full square through pq by the rank-38 same-shore theorem. Its four sites are not remote. Therefore remote multiplicity is at most two, and any duplication is a cancellation. For two axes sharing a label there is no cancellation: their square supplies four agreements and their scalar product is four. For disjoint triples their only agreements are p,q, and their (integer) scalar product is 0,1 or 2, so their number of cancellations is exactly two minus that product. No additional opposite overlap can occur on the two sets of exclusive tips because the sign there is fixed by its side. Thus the sum of these counts over unordered disjoint-triple pairs counts the actual doubly occupied remote stations exactly once.

The 56 completions have cancellation totals 13 (32 times) and 15 (24 times). But 12 axes with eight remote sites each on 72 stations require **at least 24** cancellations. This excludes a fivefold here. The count is a conditional physical incompatibility, not a failure to find realizations of finite solutions.

## Twelve axes, no fivefold, and small deficit

Testing all of the original scalar multisets at t=12, y=0 with c₅=0 and δ<24 gives exactly 16 remaining cases (low12.json). For each, all G and all decompositions of its complement are enumerated exactly as above. The signed six-dimensional test eliminates every one. At least one degree-four label exists in each of these ranges; the all-degree-three case has δ=36 and is **not** included. No claim that t=12 is attained, or that it has been entirely excluded, is needed.

**Verification.** Run `python3 -IBu verify.py` with a C++17 toolchain and Python standard library. The three public upstream directories in the links should be siblings; alternatively pass them explicitly as `--up` (thirteen cap), `--prior` (nonuniform) and `--nine` (deficit nine). Case indices 1–16 replay the t=13 list and 17–32 the low-deficit t=12 list. Only the full run invokes the fivefold proof and checks all domains. `--direct` uses the original slower four-anchor verifier instead of its precomputed bit masks. Nothing is fetched or sampled.
