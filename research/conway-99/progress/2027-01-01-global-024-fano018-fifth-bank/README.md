# A fifth disjoint source of genuine 024 lines: Fano/018 four-contacts

Zhang, Yongxian

Let H count unordered physical pairs of one genuine Fano and one genuine 018 with absolute product four. In any putative SRG(99,14,1,2), **at all ranks and on every palette**,
~~~
L24 ≥ b4 + m1 + m2 + M3 + H.
~~~
The other quantities and their stronger optional endpoint-bank version are as in the [four-source theorem](../2026-12-31-global-024-four-banks/): b4 counts ordinary 016/016 four-contacts, m1,m2 Fano/Fano one- and two-contacts, M3 Fano/ordinary three-contacts, and L24 actual unoriented signed-unit 024 lines, not splits with multiplicity. In particular any previously certified positive multiplier of L24−b4 may retain H as well as the other three payments, if they have not already been retained.

## Output and unique inverse

After aligning signs write Z=f−b, f²=14, b²=18, f·b=4. Z²=24 and f·Z=10. It is signed-unit: at a double the suitable station shift would have charge one up to sign and cost at most 24+23−28=19<21. Fixing a sign for Z fixes the sign of every possible oriented parent f by f·Z=10; then b=f−Z. Below, every neutral integral field of positive cost at most 24 is signed-unit by the same station shift. Positive neutral cost below 14 is impossible.

If f,g were different Fano parents, c=f·g is among 0,±1,±2,±4 by the [full intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). Put K=Z−f−g. Then
~~~
K²=12+2c,       K·f=K·g=−4−c.
~~~
For c≤0 the cost is positive below 14. At c=1, K is Fano with absolute product five with f, impossible. At c=2, K is ordinary 016 with absolute product six with f, excluded by the [mixed-class theorem](../2026-12-24-fano-mixed-class-excluded/README.md). At c=4, −K is genuine 020 and has product eight with **both** f and g. Both yield genuine 018 complements: f−(−K)=Z−g and g−(−K)=Z−f, the negatives of the given parents' 018 fields. They are two distinct unoriented Fano/018 six-contact decompositions of the same unoriented 020. The [all-rank single-owner theorem](../2026-12-31-fano018-six-unique/README.md) forbids this. Thus the inverse is globally unique.

## Separation from all four old sources

* For Z an ordinary difference, any Fano has absolute product with Z at most 8: ordinary/Fano products have magnitude at most four, by the [physical bound excluding five](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) followed by the mixed-class exclusion of six. For an endpoint Hoffman difference from the four-source theorem the corresponding upper bound is also eight, even if one Hoffman set is an endpoint of f.
* For a two-angle Fano difference its two owners have absolute product 12 with Z, and every other Fano has absolute product at most eight. In particular no Fano has ten.
* Suppose Z also paid a Fano/ordinary three-contact, with oriented Fano g satisfying g·Z=11. Since f·Z=10 the lines are different. For c=f·g and K=Z−f−g,
~~~
K²=10+2c,       K·f=−4−c,        K·g=−3−c.
~~~
Only c=2 or 4 can give cost at least 14; the other costs are still positive. At two K is Fano with |K·g|=5; at four K is genuine 018 with |K·f|=8. Both have already been excluded at all ranks (the second is exactly the mixed-class theorem). This completes the five-source inequality.

Run `python3 -IB verify.py` for the full contact table and arithmetic. No solver or input files are needed.
