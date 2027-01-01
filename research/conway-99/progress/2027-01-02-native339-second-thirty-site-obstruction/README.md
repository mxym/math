# A second forbidden 18-site native 339 frame: type 380

Zhang, Yongxian

Adopt exactly the hypotheses of the [seven-frame theorem](../2027-01-02-native339-seven-frames/): station rank 38, no ordinary 016 and no genuine 026, 121 or 230, and neither an original genuine 123 nor an original Hoffman 22. For B₆ the row-major block pattern

    1,6,6,6,2,6,6,6,9

is impossible. It is entry 380 (zero-based) in that theorem's data. The [first thirty-site obstruction](../2027-01-02-native339-first-thirty-site-obstruction/) already removed 373. This leaves at most the five types 378, 385, 387, 389 and 391. No extendibility is asserted for them. These are types within a conditional subcase, not branches in the whole rank-38 problem.

The same verifier is used, with no change to the graph tests or the column prices' interpretation. From the singleton roles it regenerates 200 labelled 30-site graphs. Of these, 94 fail just the following projection on the first 18 sites. Group by the first 18 full adjacency rows (including their contacts on the other twelve named vertices) and their remaining lists of roles. There are six distinct keys. Keep the ten exterior cell counts, the residual pair equations within the first 18, and the degrees into the 69 exterior vertices at the first 18. For each cell allow every unremoved old contact mask subject to mandatory and forbidden sites from the roles, and forbid a pair with zero residual codegree. Two keys have strict integer prices: the scalar product with every possible column is nonnegative while the target has negative price. The test is identical on all graphs in the key.

Of the 106 graphs left, another 34 fail the larger projected test with separate optional incidences at the twelve added vertices. The last 72 all fail the full thirty-site mask and role equations with multiplicity bounds and the indicated triple constraints. No integer branching is needed here. Every leaf price is checked directly, with no numerical solver.

Run `python3 -IBu check.py` with Python 3.10+ (standard library). The linked directories must be present as siblings. Alternatively pass the first thirty-site directory followed by the seven-frame directory as positional arguments. The two reused verifier sources are hash-checked, as are the initial role generator, cross masks, and decoded data for both stages. For independent regeneration of the antecedent use the seven-frame theorem's domain check. This additional packet neither reads the type-373 prices nor assumes a type-373 exclusion to prove the type-380 exclusion.
