# An integer census for six consecutive levels of the single-Hoffman face

Zhang, Yongxian

In the [rank-38 single-native-Hoffman face](../2026-12-30-j1-full-C-triangle/) assume a genuine 018, no ordinary 016 or genuine 020,024,026,226, and exactly one native Hoffman 22-coclique C. **There are at least 1100 genuine 121s and at least eleven fully occupied triangles meeting C.** In fact all the six even population levels from 1094 through 1104 together allow only the three exact records below. They are necessary, not constructed graphs. The other entrance branches and J=1 as a whole are not closed.

|g|N|H|S|E|M|B|L|Z|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|1100|2041|362|177|5|340|30296|9958|46098|
|1102|2041|363|177|1|352|30276|9961|46194|
|1104|2040|362|175|1|332|30308|9963|46097|

Here g counts the positive-charge genuine 121s, N counts unoriented 018s, H=C028/2 and Z=C042/2 count unoriented native raw lines, S counts positive-charge nonnative genuine 123s, and E=G228, M=G333, B=G230. L counts unoriented genuine 022 lines. F counts Fano lines, and S0=C123−99 is the *native* genuine 123 count. Every unit/double distinction is as in the [preceding seven-triangle theorem](../2026-12-30-j1-seven-full-triangles-closed/); the raw 026 shelf is not declared empty. All these quantities are integers. Both the 25-identity and the following modulus-seven price hold throughout the J=1 face, not just at the population levels tabulated.

**Two integer identities.** The original chart gives
~~~
25L = −192150 + g + 33N + 49(H−C339) + 13M + 12B − 3S − 27E − 56F − 150S0.
g/2 + 4E + M + 3B ≡ 0  (mod 7).
~~~
The verifier checks the first in the ambient 221 coordinates, including all vanished terms. For the second, `integer-costs.json` writes its left side **exactly as seven times an integer linear combination of 27 actual integer counts**, modulo 64 original equalities. No estimate or reduction of rational optimizer multipliers modulo 7 is involved. g/2 is integral by the genuinely reflected pair on each occupied edge. Sixteen of these 27 counts use the canonical marked pair/triple atoms. For each fixed pattern the C entry is its averaged native count; 344 times the W entry is the total count plus 343 times the native count. Multiply by the number of ordered type-compatible embeddings (8316 nonedges, 1386 edges, 590436 ordered independent triples), divided by the order of the stabilizer of its specified signs. This counts actual marked objects modulo permutations preserving both the induced graph and the specified signs: the permutation action on distinct ordered sites is free. Here only edges, nonedges and independent triples are used, so the stabilizer order is the product of the sign multiplicity factorials. The checker reads every pattern from the original atlas. The remaining 11 coefficients multiply ordinary named population integers including the unit constant. The coherent sign orientation of each charge shell is unchanged.

**Finite covering argument.** Below or at 1104 we have F=S0=0, C339=253 and H≥362 by the [native-bank prices](../2026-12-30-j1-seven-native-bank/); g is even and at least 1094 by the preceding theorem. For F=0 the published g+2N≥5174 and g−4N≥−7080 supply lower and upper N endpoints. The ordered `prices-*.json` shards give 39 supporting inequalities. Their left sides are affine in the *free* population coordinates, including the actual N². Every right side is a nonnegative combination of valid inequalities plus vanishing equalities; all are replayed in 221 original coordinates. In particular prices found by fixing one g or N need no fixed-g/N assumption **after** those multipliers have been moved back to their left sides. The last four prices only require F=S0=0 and C339=253, all proved over this interval. The raw22 tangent is the sum of (m−7)(m−8)/2≥0 on actual 022s of splitting multiplicity m; tangent rows in N are ordinary squares. No fractional graph is rounded into existence.

Together with the [196Z identity](../2026-12-30-j1-seven-full-triangles-closed/), the 25L identity determines B modulo 175 once (g,N,H,S,E,M) are fixed: first solve 12B≡−d mod25 for the integer part d=25L−12B. Increasing B by 25 then increases L by 12 and changes 196Z by −3360. Since gcd(196,3360)=28 and 3360/28≡1 modulo 7, the remaining seven lifts require at most one residue. The first 35 planes and these two identities leave respectively 0,1,3,10,25,48 records at g=1094,1096,…,1104 (87 total). The modulus-seven identity above leaves 15, and the remaining four ordinary supporting inequalities leave the three displayed records. The finite checker only scans physical nonnegative integer counts between certified bounds; it explicitly verifies that every upper endpoint is furnished by a price. Finally an occupied edge contributes exactly two genuine 121s. The full-C-triangle lower bound g/2−539 gives eleven.

Run `python3 -IB verify.py` from this directory (or supply the same six split-checkout inputs as in the preceding paper). All coefficient equalities, the integer count identity, and the exhaustive finite sieve use exact rational or integer arithmetic and no optimizer.
