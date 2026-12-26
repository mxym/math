# A uniform four-cap for native 339 Hoffman flags and exact extreme wedges

Zhang, Yongxian

Work in native rank 38 of a hypothetical SRG(99,14,1,2). Use the actual native signed-unit 123 fields Y of sum +11, native Hoffman indicators H of sum +22, and the extreme graph on 123s of edges with ordinary product −12 as in the [degree-four theorem](../2026-12-26-rank38-native123-extreme-degree-four/README.md) and [component theorem](../2026-12-26-rank38-native123-extreme-components14/README.md). In particular the five-block physical contradiction below refers to the latter proof's section on the fifteen-field orbit; it does not require small J.

## The same obstruction gives a whole-rank 339 inventory, not just a small-J orbit

Let W vary over actual original-native fields with sum +33, square 39. Count m(W) of native 22-blocks H with W·H=19 for which Y=W−H is genuinely signed-unit (not a literal station). Without any global Hoffman cap or marker absences,
~~~
m(W) ≤ 4,    sum_W m(W) = number X_low of genuine (Y,H) with Y·H=−3,
sum_W binom(m(W),2) = sum_Y binom(d_Y,2) ≤ min(P9,3X_low/2).
~~~
Here P9 is the number of unordered genuine-123 pairs of product 9. To verify the fixed-W bound choose five counted blocks if available. Any two intersect in 8: intersection 1 would give the integer field H_i+H_j−W of sum 11 but square 22+22+39+2−76=9. The intersection-8 alternative has square 23; since W=Y_i+H_i takes no value greater than 2, H_i+H_j−W has minimum at least −2 and cannot be a negated literal station. The native 123 classification makes all ten such fields genuine signed-units. Hence all hypotheses of the [fifteen-field contradiction](../2026-12-26-rank38-native123-extreme-components14/README.md#the-fifteen-field-orbit-is-physically-impossible) hold regardless of any other native blocks. This proves the uniform four-cap.

For the equality a choice of two counted blocks produces one actual center Z=H_i+H_j−W with extreme neighbors Y_i,Y_j: Z+Y_i=H_j and Z+Y_j=H_i. They are distinct since the labels differ. Conversely two distinct extreme neighbors of the same center give exactly this W=Z+Y_i+Y_j and the two labels, using Y_i·Y_j=9. No two distinct centers can have the same unordered pair of extreme neighbors, by absence of four-cycles. Thus the common sum is at most P9; also binom(m,2)≤3m/2.

The 231 literal triangle fields W=−D_triangle have W·H in {5,12}: each d_p·H is 7H(p)−4, and a coclique contains at most one triangle vertex. None contributes. The 22J distinct fields W=H−d_p (p in H) have a −2 at p, and thus also cannot equal the sum of a nonnegative block and a genuine signed-unit. This is the normalization in [the physical 339 inventory](../2026-12-21-native339-empty-Hoffman-four-six/README.md); the exclusions just cited are direct and need no last-six assumption. In particular
~~~
X_low ≤ 4(C339−231−22J),      sum_Y binom(d_Y,2) ≤ 6(C339−231−22J).
~~~
By comparison the high flags Y·H=11 count 2T≤4S. The two extreme levels are disjoint. No lower bound for P2 or X_low is assumed.


The two extreme flags give necessary inventory conditions, not exclusion of the whole rank.
