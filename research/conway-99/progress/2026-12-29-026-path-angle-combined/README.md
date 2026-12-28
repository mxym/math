# Nonsquare ordinary paths and angular-one receipts share one genuine 026 budget

Zhang, Yongxian

Fix an actual unoriented signed-unit 026 line y in a hypothetical Conway graph. Count P actual unordered ordinary-016 pairs whose four acute agreements induce a three-edge path and pay **this** y. Count Iₖ angular-one receipts at y from an ordinary 016 and an actual centered 121 direction on a physical through edge, with k occupied darks. Each individual path pays exactly one such unoriented y. Both singly and doubly centered edges are included in the definition of the I's. The new fixed-axis bounds include

    P + I₀ + 2I₁ + 4I₂ ≤ e²                    (rank 38, every palette)
    P + I₀ + I₁ + I₂ ≤ 2e − max(W₊,W₋)         (every rank and palette),

where e is the number of internal edges on either shore and W₊,W₋ are those shores' respective counts of degree-two vertices. These are common budgets for *actual* P and I receipts, not a substitution of the separate maxima. In particular an e=1 field cannot simultaneously have a path and a centered payment; for e=4 with no wedges the common cap for P+I₀ is 8. The ten finer bounds below use rank 38 but never assume absence of 018, 026 or any further marker.

**The path leaves.** Orient a paid path as p—s—r—q, with ordinary f,g positive on p,r and negative on s,q. For F=f+g the genuine receipt is y=d_p−d_q−F. The order or signs may be reversed so that any chosen orientation of y is respected. Thus y(p)=y(s)=+1, y(r)=y(q)=−1; E=ps and E′=rq are the marked positive and negative internal edges. The sole physical edge between these two internal edges is sr. The leaves p and q each have own-shore degree exactly one in y. Indeed a common neighbor of p and q cannot be in either ordinary nucleus (it sees opposite signs of an independent-shore field), so it has y=0. At every other neighbor x of p the value is −1−F(x), which equals +1 only when both mothers are negative there. Their only two negative agreements are s and q, and q is not a neighbor of p. Reversal proves the other assertion. At fixed unoriented y [distinct real paths use a matching of the two sets of internal-edge labels](https://github.com/mxym/math/commit/c4c2f52afee2de43f56efa143cb75d7c3c0bec18). Therefore their terminal positive sites p are all distinct (each is a leaf on its one edge); likewise their terminal negative sites q. Different paths need not have different internal vertices.

**Endpoint disjointness in every rank.** On a paid angle-one edge ab orient y and its ordinary h so that a is positive and b negative for both. The [transfer and native-arm calculation](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705) gives y·h=−8. The two path mothers have y·f=y·g=14−20=−6, so h is distinct from either as an unoriented line. Distinct ordinary lines have absolute product ≤4, and a positively oriented product four has *no* oppositions. For **any** path paid to the very same y one has

    h·F = 7(h(p)−h(q))+8 ≤ 8.

If h(p)=+1 then h(q)=+1, forcing h·F=8 and h·f=h·g=4. This is impossible because the two path mothers are negative at q. If h(q)=−1 the same reasoning forces h(p)=−1, impossible at p. Thus a≠p and b≠q for every such pair of receipts. The [angular edges are themselves a matching](https://github.com/mxym/math/commit/fe3f805e07053a91b051c5bafc72b1cf3a92837d), and their ends have positive internal degree. Each individual shore with W centers has exactly 2e−W nonisolated vertices, since it is a disjoint union of edges, three-vertex paths and isolates. Counting distinct endpoints of BOTH receipt systems proves the all-rank inequality.

**Cell disjointness in rank 38.** Index e² cells by the ordered pairs of one internal edge of each shore. A path occupies its single cell EE′. An angular edge ab occupies the entire rectangle of all internal edges at a times all internal edges at b, of size 1,2,4 for k=0,1,2 respectively. The [angular rectangle theorem](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705) makes such rectangles pairwise disjoint. If an angular receipt occupied the cell EE′ of our path, its physical edge must join E to E′, so must be sr. By the [native endpoint roles](https://github.com/mxym/math/commit/dc040e585ad97985f3d937fd51f21fcce4f86f96), *every* own-shore neighbor of its positive end s is negative in h, and every own-shore neighbor of its negative end r is positive in h. Thus h(p)=−1 and h(q)=+1, and both f and g agree with −h at **all** four marked stations. As before h is distinct from both. Now

    (−h)·F=14−8=6.

Both signed products on the left are ≤4 and none equals 3 by [the all-rank angle-three exclusion](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204). Their sum forces the values to be exactly 2 and 4, regardless of any other opposition sites. For the product-two pair its positive agreements include p and r, while its negative agreements include s and q. The [unrestricted rank-38 same-shore theorem, counting slots](https://github.com/mxym/math/commit/033ae6b9) requires an entire physical agreement square for this signed product and a shared same-shore pair. These are the only two agreements per sign and form an induced path (p and q are nonadjacent). Contradiction. This step does not assert such a same-shore theorem in an unverified rank. Summing disjoint cells gives the first inequality.

**Joint physical table.** In an internal-edge cell matching choose the P path links first. On a K₂ used at that shore by a path, one of the two endpoints is now forbidden to angular payments, so angular capacity falls from two to one. On a used P₃ leg the path end is the leaf, not the degree-two center; the leaf was [already unavailable](https://github.com/mxym/math/commit/dc040e585ad97985f3d937fd51f21fcce4f86f96). Thus a P₃ still supplies at most one angular endpoint, occupying both its leg labels. Between two remaining endpoint groups keep only angular types allowed by e and the proven wedge limits. For each candidate its incident-edge rectangle must avoid the path matching and the previous angular rectangles. This overcounts real payments: it does not presume missing physical edges are present. The coordinatewise maximal joint budgets in order (P,I₀,I₁,I₂) are:

    0 0 0 [(0, 0, 0, 0)]
    1 0 0 [(0, 1, 0, 0), (1, 0, 0, 0)]
    2 0 0 [(0, 4, 0, 0), (1, 3, 0, 0), (2, 2, 0, 0)]
    2 0 1 [(1, 0, 1, 0), (2, 0, 0, 0)]
    2 1 1 [(2, 0, 0, 0)]
    3 0 0 [(0, 6, 0, 0), (1, 5, 0, 0), (2, 4, 0, 0), (3, 3, 0, 0)]
    3 0 1 [(2, 2, 1, 0), (3, 1, 1, 0)]
    3 1 1 [(2, 1, 0, 1), (2, 1, 2, 0), (3, 0, 2, 0), (3, 1, 0, 0)]
    4 0 0 [(0, 8, 0, 0), (1, 7, 0, 0), (2, 6, 0, 0), (3, 5, 0, 0), (4, 4, 0, 0)]
    4 0 1 [(2, 4, 0, 0), (3, 3, 0, 0), (4, 2, 0, 0)]

Each row starts e,W₊,W₋ (up to exchanging the shores); each actual tuple is dominated by at least one tuple of its row. These are not feasibility claims. Run `python3 -IB verify.py` independently for every partial path matching and permitted angular bundle. It needs only the standard library.
