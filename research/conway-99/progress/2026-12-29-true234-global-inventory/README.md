# Exact global stock of genuine 234 fields and the positive edges they can supply

Zhang, Yongxian

Let G count genuine fields of **positive charge two and squared norm 34**, each having six positive and 28 negative stations. These are fields, not rooted receipts. Write g for the number of true charge-one 121s and B for the number of charge-three 337s, both with charge oriented positively. In all ranks and palettes
```
G = raw(2,34) − 16g − 2B.
```
For the rank-38 entrance with no true 018 and with genuine 026 one has the unconditional price
```
12714351 G + 190414220 B ≥ 8129342977310.
```
In particular **B≤5000 requires G≥564502**. This is a lower bound on the *actual supply*; it is not a contradiction. The previously established 99,343 required opposite-cap receipts alone cannot give a shortage of total 234 fields in this range.

**Removing exactly the nonunits.** Use station columns d_x=(3I−A)e_x, with squared norm 23 and d_x·Z=7Z(x)+2q. A field of charge q has coordinate sum −11q. Values of absolute size at least three are excluded: subtract d_x at +3 or larger, giving cost at most 7 at charge 1; add it at −3 or below, giving at most 23 at charge 3. Both violate the absolute coordinate-sum bound. At +2, Z−d_x is a cost-21 charge-one field, necessarily a genuine 121 with value −1 at x. Conversely add d_x at each of its 16 negatives. Its negative shore is independent, so the output has just the one +2 and no −2. At −2, Z+d_x is charge three of cost 37, thus a genuine 337 with value +1 at x. (A +2 in a 337 would give cost 20 at charge two; a −2 would give cost 44 at charge four but with a positive station, impossible.) Subtract d_x at each of its two nonadjacent positives: the output has one −2 and no +2. Thus no field appears twice or in both corrections. The small-shell support facts are also in the [121 edge and 337 transfer ledger](../2026-12-20-unit-26-37-transport.md).

**Raw chart.** Sum over the 25 ordered values on an ordered adjacent pair. There is no C contribution. With a_i the W-chart atoms of the original rank-38 atlas, the result is 344 times
```
a646 + a475 + a478 + 2(a617+a645+a539+a540+a574+a577+a579+a476+a477).
```
This counts per single labeled atlas edge (or equivalently averages all such edges); every field has one value pair on every edge, so no multiplicity 693/1386 is inserted. labels.py reconstructs all 25 labels up to marked translations and sign from the original shell definitions. The separate price.json is checked on all 221 original coordinates by exact rational addition.

**What positive edges the supply contains.** Let E be the total one-shore edge count over true unoriented 026 axes; C the number of their shore edges with opposite cap, over both shores; W the number of their shore P3 components over both shores; R=C−2W counts the opposite-capped isolated edges. Put a=2E−C. As established in [the two transfers](../2026-12-20-unit-26-37-transport.md) and [the capped-edge stock](https://github.com/mxym/math/commit/4435a373446660f907fae44576a603251b3c3da7), a counts all pairs of mutually adjacent zero neighbors of a single positive root of a 337, over all roots and fields; W counts marked common zeros of its two positive roots. Such a zero touches neither another zero in either root's neighborhood. The raw single-positive (+1,+1) edge and positive wedge counts at charge two/cost 34 are [238392a478 and 3g, respectively](https://github.com/mxym/math/commit/cd5096c28a77b3e69e6ed616f7f365cf10f821f8).

* In a +2 nonunit built from a 121, the positive singles are the 121 positives not adjacent to the chosen negative. There is precisely one positive edge in the 121; each endpoint has seven negative neighbors and the unique common neighbor is negative. Exactly 16−(7+7−1)=3 choices preserve that edge. The total is 3g and no positive wedge.
* In a −2 nonunit built by subtracting d_p at a 337 positive, the positive singles are its other positive q and the four previously zero neighbors of p. Within these four, edges belong to the matching on the link of p, contributing a summed over roots. Edges from q to these four contribute 2W in total. A common zero, if present, is unique and has no zero mate in the link of p, so this positive-single graph is a matching and has no wedge.

Thus G's true positive-edge total is 238392a478−3g−a−2W = **R+9g**, since 2E=238392a478−12g. All **3g positive wedges** of the raw shell are genuine. A true positive shore has no triangle (subtract its field from the three station columns of the triangle to get a charge-one cost-7 field). No true positive vertex can have degree three: for support P of size six and e internal edges put V=Σ_{x∈P}d_x−2Z, of charge two and cost 70−14e. Hence e≤3; if degree three occurs P is a star plus two isolates, e=3. Then V has value −2 at the star center, which is impossible at charge two and cost 28: adding d_x there would give charge three and cost 31<33. Nor can there be a positive path on four vertices: on its four-station set Q, the field Σ_{x∈Q}d_x−Z has charge two and cost 116−42+34−88=20<22. Consequently the 3g wedges are disjoint P3-components within each graph and account for 6g nonisolated edges. The exact 026 reflection bijection counts R opposite-capped isolated positive edges over G; the remaining **3g are isolated with zero cap**.

Run from this directory with Python assertions enabled:
```
python3 -IBu labels.py
python3 -IBu verify.py
```
Optional alternate input paths: labels.py takes the original shell tarball; verify.py takes atlas.zip, base.py and stock.py in that order. As with the earlier ledger the graph deductions are analytic; the code checks shell labels, coordinate identities and the original finite price.
