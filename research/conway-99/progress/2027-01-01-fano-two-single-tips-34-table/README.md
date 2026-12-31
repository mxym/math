# Two single tips constrain five Fano axes; the necessary 32/34 deficit table

Zhang, Yongxian

Work in station rank 38 of a putative SRG(99,14,1,2), without palette assumptions. A pair of genuine Fano axes is strong if its absolute inner product is four, blue if two, and red if one. Select any five different axes through a common station. **If exactly two incident edges belong to just one selected support, at most two of the ten pairs are strong.**

For the full population of 32 axes with 34 strong pairs this forces at least **23 stations** with five axes, exactly two singly occupied incident edges, and exactly two strong pairs among the five. There is just one necessary aggregate defect table. It also forces an equitable partition of orders 9,54,36 and at least six vertex-disjoint three-axis paths in the strong graph. We do **not** exclude that table or assert that it is realizable.

## The five-axis test

Use the [physical pencil description and non-cheap intersection test](../2027-01-01-fano-five-single-edge-35/) and the [rooted enumeration](../2026-12-31-fano-seven-light-sixteen/). Orient at the common root. The fourteen neighboring tips split into seven mate pairs. Each Fano label occurs on four tips. By the coedge theorem no tip contains more than two labels. With two single tips there are nine double and three empty tips. The multiplicity of a label pair is 0,1,2 for red, blue, strong. Thus there are at most four strong pairs.

For q=3,4 strong pairs choose these and 9−2q blue pairs disjoint from them as sets of pairs. Fill the deficits of the five label degrees to four with singles, rejecting excessive degrees. Quotient by the 120 permutations. The independent ternary enumeration in `deficits.py` gives the same four orbits of sizes 60,60,60,120 at q=3 and one of size 60 at q=4. Enumerate all matchings of tips disjoint in membership at mates; each blue pair needs a mate across the exclusive triples. Reduce by the label stabilizer and sorting the unordered pairs of masks. Each axis has six remote positives P (pairs of its four tips) and three remote negatives N (a perfect matching of the six tips on untouched mate pairs joining distinct pairs). Enumerate all eight choices per axis, requiring private negatives distinct from every positive and from each other. The key of the whole signed diagram is its least image under the actual stabilizer of the matched tips, computed by all label permutations preserving the two graphs and compatible permutations and swaps of the seven pairs.

Apply the pinned template and blind-set filters as for fully doubled pencils. A budget-limited search keeps its input, and an incomplete individual list cannot reject. The counts below start with named legal mate lists and end with survivors of the new row test.

    q   mates   keys   signed   orbits   templates   blind   rows
    3    5856     51     3832     1876          88       0      0
    3    5472     43     3350     1714         553       0      0
    3    6096     93     9715     4867        1515     174      0
    3    6036    172    15511     8490        1991     222      0
    4    9228     76    10280     5300          88      13      0

**Row test.** Work on the union of the five remote supports, a subset of the 84 nonmate pairs. Recompute the forced/possible adjacency and blind constraints with the rooted propagation rules; do not fix the internal templates. For each remote support vertex u enumerate its neighbors on this union, satisfying simultaneously the following counts on each P,N:

* An own positive has counts (0,2); an own negative has (4,0), omitting opposite edges of the four-tip complete graph.
* An outside bright vertex has (1,1−t), where t counts its two tips in this field (0 or 1 here). A blind vertex has (0,0). An incident supported tip precludes blindness.

Previously visited overlaps are fixed, not chosen twice. For each tip a the row contains at most 2−[a in u]−[mate(a) in u] pairs carrying a. For two rows require reciprocal adjacency, and that the common entries plus common tips plus the adjacency bit are at most two. Use equality for same-sign supports of any one field since their two common neighbors are already inside that field. Adjacent vertices cannot both be blind for a common field.

The row determines all five blind flags. For ordered fields i,j the blind set of i must meet (P,N) of j in (3,0) for red and (1,1) otherwise. Moreover two blind sets intersect in 3,2,5 sites for red, blue, strong respectively; the visible intersections are upper-bounded by these numbers. Each blind set has size 15, meets a tip fan in at most three sites, and supplies at most three neighbors of a bright vertex, none of a blind or supported one. Apply these conditions to forced memberships and possible memberships, propagating tight counts. Remove a row if it has no compatible row at another vertex, repeat to stability and branch on all choices at a smallest nonsingleton domain. Bits 84 to 88 store flags and are not counted as neighbors. Any complete surviving diagram or exhausted node limit would fail verification. The 409 remaining inputs take 509 search calls in total including dead nodes, with no survivors.

## The 32/34 layer

Use the notation and proofs of the [four-axis single-edge theorem](../2027-01-01-fano-four-single-edge-34/) and [the 29-site identities](../2027-01-01-fano-five-at-a-vertex-33-total-510/). Let k be support occupancy, w blind occupancy, δ=5−k and n=(a,b,c,d,z) the populations of positive deficits one through five. Put D=Σδ² and O={δ odd}. At F=32 and h=34 strong pairs the necessary tests are

    Σδ=47,     Σδw=D−147,     2(Σδw−a)≥5z,
    14(D−34)−1090≥6c+30d+72z,
    E=263−D≥99+c+d−z,       Aδ=2(w+δ−2).

The set O has odd cardinality, and every degree into O is even. The identity Σ deg_O(deg_O−2)=2(|O|(|O|−8)−e(O)) gives |O|≥9 and a nonnegative multiple of four inside the parentheses. Each axis f has total deficit 7−2d_f on its support plus blind set U_f, with d_f its strong degree. Thus each U_f meets O at least once and Σ_O(k+w)≥32.

There are 44 population lists. For each distribute the blind totals W_j over positive-deficit classes with W₁≥a, 0≤W_j≤32n_j, the required weighted sum and the odd-set inequality; 237 remain. As in the four-axis theorem enumerate symmetric directed edge counts H_ij on these classes with even diagonal, weighted row sums 2((i−2)n_i+W_i), and the simple-graph, convex codegree and odd-set tests. The 75 tables passing these tests must additionally split each row i into n_i individual neighbor-count vectors with sum at most 14, no self-loop, and weighted sum 2t even, t≥i−2. The upper limit t≤35 follows from 14 neighbors. Only one table remains:

    n=(5,7,0,2,4),     W=(18,0,0,0,0),
    H_11=6, H_15=H_51=4, H_44=2, H_55=4, others zero.

Now |O|=e(O)=9, so every vertex has zero or two neighbors in O, and every element of O has two. Write t=A1_O/2, the indicator of the 63 vertices with two. Since A²=12I+2J−A, At=6·1_O+9·1−t. Partition into O, the other 54 vertices with t=1, and the remaining 36. The equitable quotient is

    2 12 0
    2  6 6
    0  9 5

Here D=165 and E=98, just one above the bound 97. The minimum single degrees at k=1,2,3,4,5 are bounded below by 4,4,2,2,2 respectively and are even. Thus just one vertex exceeds its indicated bound by two. At least six of the seven k=3 sites have single degree two. Each such site has five double tips, hence two strong pairs and one blue pair by triangle-freeness. The middle axis of this path has d_f≥2 and hence deficit budget at most three, so cannot occur at two deficit-two sites. Nor can any axis occur in two such paths: it would have budget at least four, hence d_f≤1, and as an end in both paths would require two distinct middle neighbors. This gives six disjoint paths.

Finally sum the local strong-pair counts over the 99 sites. Every strong pair meets at four sites, so the sum is 136. The five k=4 sites contribute at most three each (at most seven double tips), the seven k=3 sites at most two each; the k=0,1 sites contribute nothing. Among 81 k=5 sites, each nonexceptional site has at most two strong pairs by the new row test, and an exceptional one at most four. If m nonexceptional fivefold sites have two strong pairs, then

    136 ≤ 5·3 + 7·2 + 81 + m + 3,

giving m≥23. In particular there must be at least 23 occurrences of the five-axis two-single, two-strong case, not merely 23 unrestricted five-axis pencils.

**Replay:** run `python3 -IBu verify.py` and `python3 -IBu deficits.py`. The first requires GNU C++17 and the sibling folder `2026-12-31-fano-seven-light-sixteen` or its path as a positional argument, with the two upstream files checked by SHA-256. Optionally set NATIVE=1 for local compiler tuning. The second uses Python 3.10+ alone. Neither consumes saved search output.

