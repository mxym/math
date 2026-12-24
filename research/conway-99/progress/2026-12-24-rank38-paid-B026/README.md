# A real 026/337 alternative on two rank-38 faces

Zhang, Yongxian. Put F=G026/2 (actual unoriented neutral axes) and B=G337 (actual positive-charge fields). **Do not assume either is absent.** At rank 38:
* G020=G022=0 implies B+F≥22,523.
* G022=G024=0 implies B+F≥18,898.

In particular, if B=0 these two hypotheses force respectively at least 45,046 or 37,796 directed norm-26 fields. Both results allow arbitrary 016 population. Neither closes the full rank or either face without an additional upper bound.

Use the original inputs, populations a_t,b_t,x_t, real harmonic fourth-order graph frame, five-dimensional positive square-type kernels and all physical weight conventions of [the two three-absence prices](https://github.com/mxym/math/commit/d3298cb04cb95ab6c1e72c42b2983d5541e1adc0). Keep all coordinates for 026 and boxes involving 026; remove only the two absences stated. W_j denotes the actual box count with indicated unordered costs; it includes every physically appropriate native tag if tags are not shown. Use the unconditional per-016 nineteen-split limit E10≤19D. On the first face only, the [two-e12 private difference](https://github.com/mxym/math/commit/f70f880a22f45a7e1e0092536b3f45bb6a384ea1) r=x_i−x_j is itself an actual norm-20 field whenever two distinct e12 decompositions exist on one 016. Since G020=0, at most one e12 is possible; at most sixteen other splits give E10≤17D. The earlier theorem's angle-16 pair count of real norm-26 fields is not a count of (16,26,30) boxes and is not used in either price. The same-axe red graph and its balanced/unbalanced triangle theorem are [proved at every rank](https://github.com/mxym/math/commit/1cceda647aed1dbb0447c0a629213c10eafa3418).

On **both** faces every norm-28 split family is entirely red and has size ≤2: the other box pairs would need the missing 020 or 024, or two missing 022; a red triangle would require a real 022. Thus a4≤2L28. When 020 and 022 are absent every norm-26 split family likewise has size ≤2, giving a5≤2F. Every norm-32 family on this face is all red: the possible partners are (16,24) and (20,20), and the latter is absent. Thus n≤3 by the K4 exclusion and binom(n,2)≤n proves W_(16,24,32)≤a2. When 022 and 024 are absent the nonred pairs of a norm-26 family are exactly the boxes with partner costs (20,26); summed over all physical norm-26 axes, their number is 2W_(20,26,26). A K4-free graph on n vertices has at most n²/3 edges by Turán, so its number u of nonred pairs has 6u≥n²−3n. Because n²≥2zn−z², after summation
```
12 W_(20,26,26) + (3−2z)a5 + z²F ≥ 0
```
for every integer z. The current second price uses z=15. All other shell-sum/rank rows used are as in the earlier manuscript. No numerical bound on the number of 016 axes or 026 axes is needed. Unused candidate rows in the generator carry no weight.

The adjacent standard-library verifier reads the two original compressed files atlas.json.gz and unres.json.gz, hashes the decompressed bytes and recomputes all 168 or 169 coefficients, including the constant. Keep prices.json beside verify.py and run python3 -I verify.py /path/to/input-directory. The exact lower prices for B+F are 1617821310162016981/71830264573232 and 226187401009960471434/11969387303715941, respectively. The first uses 64 positive rows and 52 equalities; the second uses 66 and 44. The integer ceilings are those in the claim.

