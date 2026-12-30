# A joint small-axis bank when both 020 and 024 are allowed

Zhang, Yongxian

In the rank-38 first entrance (genuine 018 present, genuine 026 absent) with no ordinary 016, write x=L20=G020/2, y=L24=G024/2 and W=2x+2y+G226. The first two counts are unoriented real lines; G226 counts genuine positive-charge fields. **W≥38 without any assumption on x,y,226,121,123,228,230 or the native Hoffman population.** More informative is the physical inventory on the x+y≤18 slab:

|x, with y≥1|1–4|5–7|8–10|11–13|14–17|
|--:|--:|--:|--:|--:|--:|
|W at least|343|198|45|38|42|

Thus x+y≤18 and x≤7 force at least 162 genuine 226s (at least 307 if x≤4). At x=0, the [one-marker absence price](../2026-12-30-first-short-marker-alternatives/README.md) gives W≥635. At y=0 that source gives 10G020+G226≥546, so W≥546−18x≥222 on the slab; if both are zero the stronger 634-field certificate separately applies. For x+y≥19 use the two signed populations alone. Nothing here excludes the entire first entrance.

## Translating the finite 020 table into a common *global* budget

Let T0,T1 denote actual (20,24,28) boxes with native and nonnative long axis, T=T0+T1, V the (20,22,30) boxes, V32 the (20,20,32) boxes, and U0,U1 the (22,22,28) boxes split by nativity. The complete genuine pair transfers give these types without requiring the raw neutral 026 shell to vanish. In particular an 018 pair at absolute product 5 would supply a genuine 026 at rank 38. For a fixed physical 020, let m be its number of unordered 018 splittings, s its incident (20,20,32) count, e its incident (20,24,28) count, and v=binom(m,2)−s−e its (20,22,30) count. Each of the s receipts uses a different other 020 and each of the e receipts a different 024, by the [physical two-axis theorem](../2026-12-30-018-box-two-axis-024-five/README.md). In the original coordinates the totals of (m,s,e,v) are (a8,2V32,T,V). Distinctness here is per fixed root, not a claim that another root cannot see the same axis.

In a bin a≤x≤b and x+y≤18, y≥1, take y_max=18−a. At each root s≤b−1 and e≤y_max. Delete an endpoint of every exceptional edge; in any retained independent subset of size k the low/high 020-table bounds l_k≤s_sub≤h_k apply, by the [complete 020 polytope](../2026-12-29-020-local-polytope/README.md), also when the full family has exceptional edges. Thus its independence number is at most u=max{k:l_k≤b−1}. We can retain exactly k=max(0,m−e) vertices. Every exceptional edge was removed, so
~~~
m ≤ u+e,     e ≥ β(m,u),
l_k ≤ s ≤ h_k+binom(m,2)−binom(k,2)−e .
~~~
Here β is the number of same-part unordered pairs in a balanced u-partition. The checker enumerates this necessary integer relaxation and tests the exact local linear prices on every row. It does not count a relaxation row as an existing field configuration.

At a fixed 024 the preceding two-axis proof gives m≤5+e, e≥β(m,5) for its exceptional edges, e≤b and 2(binomial(m,2)−e)≤y_max−1. The native part of e is subject to 2T0≤3a6 by the [previously established five-coherent-split obstruction](../2026-12-29-rank38-weighted-024-code/README.md). For the total actual T use the linear hypergraph T≤xy, hence T≤b y, T≤y_max x and T≤18(x+y)/4. The genuine Fano differences at product 2 or 4 inject into L24 or L20 respectively, while 1 requires genuine 026; hence F(F−1)≤2(x+y)≤36 and F≤6.

## Two short roots must pay for the same mixed box

At a fixed 022, write e for its (20,22,30) pairs. The 020 in each of these pairs is now distinct by the physical two-axis theorem, so e≤x≤b. An independent set of pairs with neither endpoint in a vertex cover of the e errors has size at most 16 by the [finite 022 table](../2026-12-29-022-sixteen-split-cap/README.md). For a clean subfamily the [private-overlap proof](../2026-12-30-private-overlap-022-ledger/README.md) gives c_good≤3m+5d+w, d counting native good pairs and w their nonnative double-site overlaps. In general cover the errors with l≤e vertices. The excess over the clean price is ≤l(m−4)−e. Since m≤16+e≤16+b, this is ≤(11+b)e (trivial for m<4); the independent [uniform error bound](../2026-12-30-first-short-marker-alternatives/README.md) gives 24e instead. Thus use the smaller coefficient. Globally sum m=a7, sum e=V and sum c_good=2(U0+U1), sum d=2U0.

At each 028 write j for all genuine 018 splittings, E for nonorthogonal pairs, O for orthogonal pairs, so O+E=binom(j,2). Their totals are respectively T and U0+U1, split by native status. With no ordinary 016, the only nonorthogonal midpoint products are ±1, precisely the (20,24,28) pairs. Orthogonal subfamily size is at most 3 for a nonnative axis, at most 6 for a native one by the [quotient proof](../2026-12-29-028-orthogonal-quotient/README.md), and at most 3 on a native *unit* axis by the [three orthogonal columns lemma](../2026-12-29-121-native-028-refund-prices/README.md). For an independence bound l one has E≥β(j,l). For l=3 this gives O≤3+3E; for native write b0=0 for unit and 1 for nonunit, yielding j≤3+3b0+E, O≤3+12b0+9E and O≤j+9b0+8E. The native nonunit population is at most HB=6S0−E0, E0=693 a770, where S0 counts native genuine 123s; see the cited refund proof. On a *nonnative* 028 with c double coordinates (c≤2), its charge to the 022 private sum is 2c O≤6c+12E. The original signed 123/Fano registration gives sum 6c≤36Snn+252F [with its full mark accounting](../2026-12-30-private-overlap-022-ledger/README.md); the extra charge now totals at most 12T1. This is why simply importing the old no020 or no024 refund would be wrong.

The remaining active signed-double and neighbor-star prices are reconstructed as in the [previous full-palette station proof](../2026-12-30-first-short-marker-alternatives/README.md). The executable reconstitutes every nonzero original221 column, checks all invoked signed shapes and integer neighbor stars, and checks all 153 positive (x,y) pairs with x+y≤18 across disjoint bins. It calls no optimizer. Run `python3 -IB verify.py` in the repository, or supply the same six upstream paths as the linked proof. Each json is one complete dual certificate.

