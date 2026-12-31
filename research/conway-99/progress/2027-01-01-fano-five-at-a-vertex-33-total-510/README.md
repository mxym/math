# Five Fano axes per vertex, 33 in total, and at least 510 genuine 026 when 018 is absent

Zhang, Yongxian

For a putative station-rank-38 SRG(99,14,1,2), let F be the number of genuine unoriented Fano axes and let h count their unordered pairs of absolute product four. We prove

* each vertex is in at most **five** Fano supports;
* **F≤33**; at F=33 one has h≤8, and at F=32 one has h≤46;
* for the genuine unoriented 018 and 026 counts N and T, **T+13N≥497**, and **N=0 implies T≥510**.

These are necessary conditions. No entrance is excluded by these results.

## The local six-axis obstruction

Select any six axes through a vertex x, oriented positive at x. By the [physical edge theorem](../2027-01-01-fano-coedge-at-most-two/), each neighbor of x is a negative tip of zero, one or two of these six fields. A field has four tips. Thus for u singleton tips we have 12−u/2 double tips and 2−u/2 empty ones, so u=0,2,4.

Form the multigraph on the six field labels whose edges are the double tips. As in the [rooted Fano description](../2026-12-31-fano-seven-light-sixteen/), pair multiplicity 0,1,2 corresponds to product 1,2,4. Write H for pairs of multiplicity two and B for those of multiplicity one. The maximum multigraph degree is four. In particular H has maximum degree two, and by the [triangle](../2026-12-31-fano-four-contact-triangle-free/) and [four-cycle](../2026-12-31-fano-no-four-cycle/) exclusions it is a union of paths (singletons allowed) and possibly one cycle of length five or six. Generate all H up to permutations using partitions of the path vertices. For each H choose every 12−u/2−2|H| element subset B of the other pairs. Remove excessive degrees, quotient by all actual permutations preserving H, and fill the residual degrees with singleton columns. The remaining tips are empty. This covers the full domain, not just pencils with many product-two pairs.

The fields lie modulo seven in the six-dimensional square-discriminant space of the rooted proof. Their Gram matrix has diagonal zero modulo seven and off-diagonal entries 1,2,4 as above; its determinant must be zero or a square. We use symmetric elimination by congruences. This leaves 134 of 199 unlabeled overlap types. For a second check, `cross.py` directly assigns the 15 multiplicities on **labeled** pairs with degree and total-size bounds, filters triangles and four-cycles of doubled pairs, and uses the signed permutation formula for the determinant. It finds 83,178 labeled graphs, with 56,148 surviving the determinant rule. After quotienting by all 720 label permutations its complete histogram agrees with that in `verify.py`.

## Realizing tip, sign and neighborhood data

Use the same [six-field specialization](../2027-01-01-fano-six-eleven-447/) of the pinned rooted checker. Match the fourteen tips in seven pairs, with disjoint memberships in a mate pair. A pair of fields sharing one tip requires a mate crossing between their exclusive triples. Equal columns are interchangeable. The canonical key records the entire paired membership list up to renaming. The seventh field used in this key has no tips, and is deleted before any sign assignments. It is not a seventh geometrical constraint.

Each of the 84 remote sites is labeled by a nonmate terminal pair. For each field the six remote positive labels are the pairs on its four tips. The three remote negatives match the six terminals of its untouched mate pairs, using no mate edge. Try all eight matchings for each field, with no private negative shared by another support. Apply the six internal templates, exact remote degree and codegree constraints, blind-set lists and simultaneous propagation described in the [rooted checker](../2026-12-31-fano-seven-light-sixteen/). At a two-tip overlap only the [non-cheap four-contact](../2026-12-31-fano-four-no-cheap-edge/) is possible. The full seven physical mate pairs are retained throughout.

Counts after the Gram step, grouped by u and q=|H|. The successive columns count mate lists, renamed keys, signed diagrams, template survivors, blind-list survivors and unresolved diagrams.

    u q    mates   keys  signed   tmpl  blind   left
    0 1      238     42     196     89      8      0
    0 3      154     28     562    320      0      0
    0 4      106     38    1449     11      0      0
    0 6       98     19    2193      0      0      0
    2 0     1025    180     236    225     68      0
    2 1     1676    798    1210    518     55      0
    2 2     3699   2286    4510   1111     70      0
    2 3     3394   2234    6365    741     21      0
    2 4      826    435    1994     15      0      0
    4 0     2504    629    1411   1067    320      0
    4 1     4175   2459    6718   2610    263      0
    4 2     7931   5759   13048   2829    174      0
    4 3     4638   3102    8184    704     29      0
    4 4     1692    913    3177     64      9      0
    4 5      113     60     176      3      1      0

There are 51,429 signed diagrams and 1,018 enter the joint test. All fail. A partial individual blind list is discarded in its entirety, not treated as an exhaustive list. A bounded local row check imposes no deduction on exhaustion; an unfinished joint search keeps the diagram. All fifteen final survivor files are empty, with no joint-limit exits. Hence six axes cannot pass through x.

## Counting on one support and its blind set

Let k and w be the pointwise multiplicities of supports and blind sets, and A the physical adjacency matrix. For an axis f let S_f be its 14-site support and W_f its 15-site blind set. For g distinct from f the [physical pair table](../2026-12-30-fano-anypair-native/) and the non-cheap theorem give

    absolute product          1   2   4
    |S_g ∩ S_f|               1   2   4
    |S_g ∩ W_f|               3   2   2

In particular the sum of k on the 29 sites of S_f ∪ W_f is 14+4(F−1)+2d_f, where d_f counts the four-contacts of f. Each site contributes at most five, so F≤33. Put δ=5−k pointwise. For every f the deficit on its 29 sites is exactly

    D_f = 135−4F−2d_f ≥ 0.

Consequently, with all sums over vertices unless indicated,

    Q = Σ δ(k+w) = Σ_f D_f = F(135−4F)−4h,
    Σ δ = 495−14F,    w = F−30−δ + (Aδ)/2.

For the last identity each support has 4, 0 or 2 neighbors at a support, blind or remaining site respectively, so Ak=2F+2k−2w. Let Z be the set k=0, and z its size. At its sites δ=5.

### F=33

Here D_f≤3. A site with δ≥4 therefore belongs to no support or blind set. In particular outside Z we have δ≤3, and on Z we have w=0 and Aδ=4. Thus Z is independent. Outside Z, k+w=8−2δ+(Aδ)/2. The first two terms give at least 2 per unit of deficit and edges to Z contribute another 5·4z/2 to Q. Hence

    99−4h = Q ≥ 2(33−5z)+10z = 66,

which gives h≤8.

### F=32

Here D_f=7−2d_f, so d_f≤3. Suppose h≥47. Then Σ_f(3−d_f)=96−2h≤2. At most two axes have d_f<3, and their combined D_f is at most 2+2·2=6. Sites of deficit at least two can only occur in the 29-site sets of those exceptional axes. We obtain

    Σ_{δ≥2} δ(k+w) ≤ 6,     Q=224−4h≤36.

Outside Z, deficit two is impossible: k=3 and w=2−δ+(Aδ)/2≥0, giving cost at least six, and the site would have to occur in at least three exceptional sets. Deficits three or four cost at least six or four, respectively, so there is at most one such site in total. Neither can be adjacent to Z: then Aδ≥5, even by the displayed identity for w, so w≥5−δ and δ(k+w)≥2δ(5−δ)≥8.

Let n be the number of sites of deficit one. The total deficit is 47, since 495−14·32=47. Thus n≥43−5z and z≤9. Every member of Z has Aδ=6+2w; the budget six forces w≤1 there, so this value is 6 or 8. Its positive-deficit neighbors outside Z must all have deficit one. At least one is necessary since neither 6 nor 8 is divisible by five. Each deficit-one site contributes 5+(Aδ)/2 to Q, hence

    36 ≥ Q ≥ 5n + 5z/2.

For z≤7 this gives a contradiction since 5(43−5z)+5z/2≥57.5. At z=8 the remaining deficit is seven. Either all seven are ones, or at least three are ones and an additional site contributes at least four to Q. In both cases Q>36. At z=9 the remaining deficit is two, so there are exactly two sites of deficit one and no other positive deficits outside Z. Each member of Z must have exactly one neighbor in Z to reach 6 or 8 with at most two additional units available. This would give a 1-regular graph on nine vertices, impossible. This proves h≤46.

## Marker consequences

Write p=binom(F,2). By the [edge-disjoint squares bound](../2027-01-01-fano-coedge-square-pair/) we also have h≤floor(5F/2). Apply the [empty-endpoint price](../2027-01-01-ordinary-empty-middle-price-468/):

    2399T + 30223N ≥ C₀ + 292(p−h) − 18600F,

with C₀=1684949 for N=0 and 1653335 otherwise. For F≤31 the lower estimate obtained by replacing h with floor(5F/2) decreases with F, so use F=31. The three lower bounds on the right for N=0 are

    F≤31: 1684949 + 292(465−77) − 18600·31 = 1221645,
    F=32: 1684949 + 292(496−46) − 18600·32 = 1221149,
    F=33: 1684949 + 292(528−8)  − 18600·33 = 1222989.

The minimum exceeds 2399·509=1221091. For N≥1 subtract 31614 for the smaller C₀ and add 964N for the slope 13. Then 2399(T+13N)≥1190499>2399·496. The stated results follow by integrality.

## Reproduction

Run `python3 -IBu verify.py` with the six pinned inputs in the sibling directory `2026-12-31-fano-seven-light-sixteen`, or supply that directory as the first argument. Use Python 3.10+ and a GNU-compatible C++17 compiler. Run `python3 -IBu cross.py` for the independent labeled domain check; this uses only the standard library. No deck, stored search output, numerical solver or floating-point infeasibility is used.
