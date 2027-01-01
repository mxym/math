# At most five literal 339s in an odd pentad

Zhang, Yongxian

Let five mutually anticomplete, disjoint triangles in an SRG(99,14,1,2) be such that every outside vertex sees an odd number of vertices on them. Among the ten associated charge-three, norm-39 fields, **at least five are not images of physical triangles**. No rank or palette condition is needed. This excludes both remaining six-literal cases, not the pentad itself.

In the notation of the preceding theorem this improves the count to

    15P ≤ Σ_{nonliteral G} binom(r_G,2).

Indeed, each nonliteral center in one pentad has three distinguished reflections. Each of the three unordered pairs of them determines that pentad. This replaces the coefficient 12, rather than adding a second inventory. In particular, since a field belongs to at most 30 pentads, five times the number of pentads is at most 30 times the number of nonliteral fields.

## Triangle labels

Use the [odd-pentad theorem](../2027-01-02-042-odd-pentads/). The five anticomplete triangle anchors A_i supply the first fifteen stations. Write Y_d for the triple-hit class *omitting* the pair d of anchors (three sites), S_i for the nine sites hitting only anchor i, and F for the nine hitting all five. A hit on any one physical triangle consists of a single neighbor. The value of G_e on a single hit is minus the indicator that i is in e; on a triple hit it is minus one if d is disjoint from e, zero if k=|d∩e|=1, one if d=e; on the five-hits it is zero. If G_e is literal, Y_e itself is a triangle T_e and membership in its open exterior neighborhood is **exactly** indicated by the value −1, with a unique neighbor there.

## Naming the 33 sites

The literal graph L in the odd-pentad theorem is a graph on the five indices, its edges coded by the ten bits in lexicographic pair order, least significant first. At six edges the two allowed orbits are 187 and 221 of size sixty each. This first step uses only the physical representation and girth restrictions from that theorem. Name all vertices of the five A and the six T. There is a perfect matching from T_e onto A_i for each i not in e, and no edge to the other two anchors. Distinct T_e,T_f are anticomplete unless the labels are disjoint, in which case they form another matching and have one common anchor A_i. Between any two triangles matched by three edges the *nonmatched* cross pairs already have two common neighbors within those two triangles. Consequently a vertex off them meeting both must hit a matched pair. In particular T_e and T_f are matched by equal A_i partners. Thus all edges in the 33-site induced graph are determined by the 18 matchings to the anchors.

Build the 18 matchings one triangle at a time. The first matching to an already named anchor fixes the labels of the new triangle (when no anchor is named, use any order), and any untouched anchor can be labelled by its own first matching. Try all six possibilities for every other matching. At every step require that named common-neighbor counts plus adjacency at every pair are at most two. The final tree-labelled counts are 168,992 and 117,528 respectively. For a further reduction, permute the anchors by any automorphism of L and the three vertices at the initial triangle in all six ways. Read off the labels along the same edges used for the initial choices, propagating the new labels from the initial triangle. Check these orbits partition the actual generated set; 14,585 and 10,316 representatives remain. These are relabelings of a partial graph only.

## The 66 exterior masks

Write K for the adjacency matrix of the named 33 sites. A further station x has a mask m of neighbors on K. A pair u,v of different named sites must occur together in exactly
    R(u,v) = 2 − K(u,v) − |K(u) ∩ K(v)|
exterior masks. A candidate mask must therefore avoid any pair with zero quota. In addition |m ∩ K(u)| + [u in m] ≤ 2 for each u. Any two different exterior stations share at most two named neighbors.

For each of the four nonliteral d, a station of Y_d has one vertex in each of the three A_i not omitted. It also meets precisely those T_e with e disjoint from d. In this case it meets both T_e and the common anchor A_i for the singleton i outside d∪e, so the two hits are matching partners. This makes a complete mask out of each choice among the 27 possible anchor triples. On each such T_e, the three Y_d vertices together use every vertex of T_e exactly once: for a vertex t in T_e all neighbors in Y_d must be adjacent to its A_i partner a, because T_e and A_i are matched. The edge ta has just one common neighbor, hence t receives at most one; by cardinality it receives exactly one. Order the three choices using one such T_e (each d has at least one). Enumerate all combinations satisfying the pair capacities. For disjoint nonliteral d,f, the distributions of Y_d and Y_f on the common anchor A_i agree. Indeed G_d is −1 at each point of A_i, so the signed sum of neighbors there is −2, already accounted for by the two other vertices of the same triangle. Outside A_i the only positive contribution is from Y_d and the only negative from Y_f: an S_j hitting i has j=i outside d, and a three-hit class meeting i whose omitted pair is disjoint from d must have omitted pair f.

Subtract the twelve chosen masks. All remaining pair demands between **different anchors** come from F alone. Test for nine masks choosing one of the three labels at every anchor and no label in any T, i.e. a nine-row five-column ternary array. At each step choose an unsatisfied pair and try an available mask containing it, removing candidates sharing at least three labels or using an exhausted entry. When a pair needs multiple masks, taking its first available actual mask in the branch order loses no solution. The 90 initial pair demands at this stage sum to 90 (each of the ten anchor pairs has 18 common neighbors counted with multiplicity; nine are triple hits), so nine legal rows fill all of them.

The remaining singles S_i have masks on A_i and each T_e with i in e, one vertex per indicated triangle. Within this list of two to four triangles, a residual pair from different triangles is payable solely by S_i: the two anchor families are not both present, and two literal labels intersect only in i. All pairs between the first two triangles have total remaining quota nine. Enumerate the masks covering each such pair, allowing repeated masks if their size is just two, excluding any pair with more than two common stations, and checking that the remaining cross-triangle quotas never go negative. Each used triangle pair has total nine, so no residual can remain if nine choices are made. The single-group check is independent of the particular five-hit array: F never hits any T_e, and a single can share at most its one anchor with a five-hit point. Different single groups share at most one named triangle. These tests only give necessary conditions and cannot certify an actual graph by themselves.

## Testing the remaining edges

At this point there is no freedom left on the 33 named vertices, including their incidences with all 66 others. There may still be freedom in the graph on the 66. Write m_x for the subset of the 33 sites adjacent to the exterior vertex x. For any two distinct exterior vertices x,y the edge xy is initially forbidden if their masks meet twice. Intersection larger than two rejects the entire configuration. For each exterior vertex x its unknown neighbors must number 14−|m_x|. Of those, for each named u, the number adjacent to u must equal

    2 − [u in m_x] − |K(u) ∩ m_x|.

Maintain symmetric sets of compulsory and still permitted edges. If any of the 34 requirements at a vertex lies strictly outside its attainable interval, reject. Equality with the interval minimum forbids every remaining optional edge counted by that requirement. Equality with its maximum forces them all. Iterate until stable. A nonempty unresolved case, even if these simple constraints were all it passed, makes the verifier fail. No assumption of independence between undecided edges is used to accept a contradiction.

In the first orbit there are no complete mask systems. In the second orbit a single 33-site representative reaches this last test, in eight labelled ways. All eight fail. This count is with the program's own ordering of the motifs, not a claim of eight isomorphism types.

## Reproduction

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17 (support for 128-bit unsigned integers). The optional flag `--native` optimizes for the machine doing the replay. The calculation uses only exact discrete comparisons. No precomputed masks or certificates are inputs. The first program generates all triangle gluings; the second quotients by explicit relabelings; the third runs the tests on every remaining representative. For a partial replay use `--mask 187` or `--mask 221` and optionally a half-open interval `--start i --stop j`. Only a full replay or disjoint intervals covering both entire lists validate the exclusion.
