# At most 590 twelve-word pairs per physical Fano

Zhang, Yongxian

**All ranks, all palettes.** Let S be the 14 roots of any genuine Fano in a hypothetical SRG(99,14,1,2). A word is a binary set meeting each open neighborhood evenly. There are at most **590 unordered pairs of words of size twelve whose symmetric difference is S**. At most eight use five blind exterior points; at most 582 use one blind point and four bright points.

In particular 590 replaces 1,434 in the [fixed-X inverse](../2026-12-31-twelve-fano-word-fiber/) **under exactly the hypotheses there**. It counts actual repeated-field pairs in the indicated bands, not their presentations as squares. No existence of a repeated field, or of a graph, is implied.

## The exterior data

Use the [Fano geometry and first bound](../2026-12-31-twelve-fano-word-fiber/), [unique blind octad](../2026-12-31-fano-unique-blind-octad/) and [puncture theorem](../2026-12-31-fano-three-puncture/). The seven roots on each shore are indexed by nonzero binary three-vectors. The cross incidence at (i,j) is their binary dot product. The cell (i,j) contains 2−(i·j) bright sites, each adjacent to just these two roots. The 70 bright sites are identified by their distinct triples of neighbors among 15 blind sites. The triples form a simple 2-(15,3,2) design. Each root is incident with exactly two bright sites through each blind point: these are their two common neighbors. Bright sites sharing two blind points have different root rows and different columns, since they cannot share a third neighbor.

A word pair has a common exterior set C of size five, and complementary root subsets of size seven. It is determined by C because the only words inside S are empty and S. Its bright triples XOR to zero by the blind rows. Hence there are zero or four bright sites. Also no word has a nonempty exterior part of size below four.

## Five blind: a totally singular set of root signatures

For a blind-only exterior set of size w occurring in a word, the root equations imply zero vector sum on each shore. The two bit functions are therefore affine linear there (the 16 possibilities per shore). A bright site sees an odd number of selected blind points exactly when its two root bits mismatch. Let W be the number of mismatches with multiplicities, h the number of triples entirely inside the exterior set. Counting all hits and the twice-covered pairs gives
~~~
 W = 14w − 4 binom(w,2) + 4h = 16w − 2w² + 4h.
~~~
If r,c are the numbers of selected rows and columns, let M,N count bright sites hit at least twice in selected rows and selected columns respectively. On each root the hit count is 2w. The difference between the mismatch totals on the selected rows and columns is 10(r−c), since selected/selected cells cancel in the difference of incidences. Thus M−N=(w−5)(r−c). Modulo two M−N counts the multi-hit sites with mismatching roots, exactly the h triple hits.

For w=5 with seven selected roots, taking one whole shore would require W=70, impossible since hits overlap. Normalize by complementing both shores if necessary to take a line on the row side and a line complement on the column side. Write their bits as 1+x·i and y·j with x,y nonzero. Then W is 38 or 34 as x·y is zero or one (sum the 49 cells). Since h is even, W=38, **x·y=0 and h=2**.

For the XOR of two such words, w is even and the two root functions are linear with even weights. Hence h is even and W is divisible by eight. The linear functions with parameters s=x+x′ and t=y+y′ have W=36 for s·t=1; otherwise W is 0,32 or 40. Thus (x+x′)·(y+y′)=0. All occurring signatures lie in a totally singular subspace for the nondegenerate hyperbolic quadratic form (x,y) ↦ x·y. Its dimension is at most three, by orthogonality to itself under the polar form. It has at most six usable nonzero points: if all seven had both coordinates nonzero, both projections would be bijective. The subspace would be the graph of an invertible alternating three-by-three matrix, impossible.

Each signature has multiplicity at most two: its blind solutions differ by a word in the triple kernel. If a signature occurs twice, that kernel has a unique nonempty word K of size eight and both solutions have four points of K. Any projective line in our subspace carries total multiplicity at most four. Indeed otherwise all three of its points occur and two occur twice. Choose one solution per point. Their mismatch vectors XOR to all ones, so their blind sets XOR to the entire blind set or the seven points outside K. Switching a doubled solution if necessary gives XOR all fifteen. The three five-sets must then be disjoint. The two doubled signatures use up K, leaving the third five-set among the other seven points. But on those seven the fourteen triples form a 2-(7,3,2), so every five-set contains 14−6−6+2=4 triples, contradicting h=2.

If the dimension is at most two there are at most six solutions already. Otherwise choose a missing projective point; the four lines not through it cover each remaining point twice. This gives **at most eight** solutions. The verifier also checks this small weighted bound by enumerating the 21 possible signatures.

## One blind: colored bins and triangle-free lifts

The four bright triples of an actual exterior set will be called an actual quartet. It has at most one blind completion by the puncture theorem. Also its four row indices XOR to zero, and likewise the column indices: in the word equations at the row roots the parities of bright counts are a linear function of the row index. The support of a linear function on the seven nonzero vectors has vector sum zero. The same argument applies at the column roots. Call a quartet **balanced** if its four triples XOR to zero and these two root XOR conditions hold. A balanced quartet need not be actual.

Put every unordered pair of distinct bright sites in a bin according to:
* the symmetric difference U of their blind triples, of size 2,4 or 6;
* the XOR of their row indices and the XOR of their column indices (the color).

In a bin of size m the vertices are these pairs. Two different vertices share no bright site since U and one triple determine the other. Each edge of the complete graph on this bin gives a balanced quartet. Keep only edges with actual quartets. There is **no triangle**: XOR a word from each edge; the three vertices cancel on the bright sites, leaving one or three exterior blind points. This is forbidden by puncturing. Thus at most floor(m²/4) edges remain by Mantel's theorem.

Write Rᵢ for all balanced edges in bins of size parameter |U|=i, and Aᵢ for actual edges there. Every actual quartet occurs once in each of its three partitions, so the desired count is (A₂+A₄+A₆)/3.

### Two-set bins and six-set transfers

Fix U={a,b}. A vertex is a switch between triples aX,bX on the same two-set X outside U. Fix its row XOR p, necessarily nonzero. The two triples through a,b occupy distinct rows. Among triples through a but not b each row i has capacity cᵢ=2 minus one if it is one of those two rows; the same holds for b. Put c₀=0. A switch uses row i at a and i+p at b. Hence a color group has
~~~
 m ≤ Σ_{i≠0} min(cᵢ,c_{i+p}) ≤ 10.
~~~
Indeed the three nonzero row pairs not using 0 or p would contribute 12, but at least one contains a row of capacity one.

In any such bin, the switch cores X are edges of a simple graph on 13 points with degree at most two, by the design multiplicity of pairs through a. Thus at least max(0,2m−13) pairs of these edges meet. The **disjoint** pairs count precisely the transfers to R₆. In detail, aX,bX,aY,bY with disjoint X,Y has partition sizes 2,4,6. Conversely two different partitions of the same six-set into triples intersect across partitions in sizes one and two, giving the unique two-set partition. The color condition survives every repartition because it is the zero sum of the four indices on each shore. Consequently A₆≤A₂ and
~~~
 A₂ ≤ Σ floor(m²/4),      R₆ ≤ Σ [binom(m,2) − max(0,2m−13)]
~~~
where both sums are over colored two-set bins.

At a fixed blind point a, the incident bin sizes sum to 14: each triple aX has exactly one partner bX. The bins of size at least eight form a matching, so one of the 15 points has cap seven. For a per-bin score f the maximum incident sum is bounded by D(14), where D(0)=0 and D(n)=max_{1≤j≤min(n,cap)}(f(j)+D(n−j)). The two scores above give 29 and 44 at cap ten, 24 and 40 at cap seven. Dividing incident totals by two gives **A₂≤215, R₆≤328**.

### Four-set bins

For a four-set U, a vertex consists of triples obtained by appending a common third point to both sides of one of the three partitions of U into pairs. Within one color bin let m₁,m₂,m₃ be their counts, each at most two; let d count indices where mᵢ=2. Then
~~~
 3 floor(m²/4) ≤ 2m + 5d,       m=m₁+m₂+m₃.
~~~
The 27 small cases are checked directly. The sum of d is **exactly R₆**: two choices on the same partition give the four triples aX,aY,bX,bY of a disjoint switch transfer, and the inverse takes its unique size-four partition. This identity concerns all balanced quartets, not just those having a word lift.

The sum of m is 15 binom(14,2)−2 binom(15,2)=1,155, counting pairs of triples intersecting in one point. Hence A₄≤floor((2·1155+5·328)/3)=1,316. The one-blind contribution is at most floor((215+1316+215)/3)=582, proving the claimed **8+582=590**.

**Replay.** Run `python3 -IB verify.py` (standard library). It checks the finite mismatch tables, the weighted signature calculation, the row capacities, the three-part inequality and the incident recurrences. The geometric reductions and counting bijections are given above, not inferred from graph samples.
