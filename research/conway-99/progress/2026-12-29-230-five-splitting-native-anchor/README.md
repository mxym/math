# Every native Hoffman coclique restricts the whole five-splitting frame at once

Zhang, Yongxian.

Assume rank 38 on the second-entrance four-family support 026,337,125,230. Fix any original-native 22-coclique C. Such a coclique is compulsory, not a choice of a convenient non-native extension ([anchor and counts](https://github.com/mxym/math/commit/d4fc47c18f047a82089f5515b06a8456a1c3a631)). Put c=−1_C and write h(v)=c·v. The [original-native height congruence](https://github.com/mxym/math/commit/13bf48ac36f894430cd3e604f926068b9b990398) is h(v)+3q(v)=0 mod 7 for every actual integer graph field v. Every vertex outside C sees exactly four vertices in C; the vertices of C see none of C.

**Actual short reflections.** For a genuine 022 y, h(y) is 0 or ±7 (its two shores both have eleven points). If h(y)=7, the charge-two field c−y has cost 22+22−14=30. Every such field is unit: a value ≥2 gives, upon subtracting its site field d_i, charge one of cost at most 17<21; a value ≤−2 gives, on adding d_i, charge three of cost at most 33, and at equality the shifted site is positive, impossible at the mass floor 33. Thus y has no positive point in C, and exactly seven negative points there. Reverse signs for h(y)=−7. This reflection and the purity statement do not use absence of 026 or E230=0.

For a true 230 x, h(x) is its number of negatives in C minus its number of positives there, so −4≤h(x)≤22. The congruence gives 1,8,15,22; 22 would give x−c nonzero neutral of cost 8, impossible. At height 15 this difference has cost 22 and is unit (a signed double would translate to charge one of cost at most 17). Consequently all four positive sites of x are outside C, and precisely 15 negative sites of x are on C.

**The common height classification.** Fix any five-splitting marked sum z, as in the [full four-family normalization](https://github.com/mxym/math/commit/88a79da136b3272e9d5fb6bf2cf1aed84280284a). Its three independent common positives are T, its common true 125 is a=z−D_T, and all (δ_i±δ_j)/2 are true 022s, where δ_i is the difference of the two parents of splitting i. Put w=h(z) and t=|T∩C|. Then h(a)=w+7t−12 since h(d_u)=−3 inside C and +4 otherwise. A true 125 has seven positives and eighteen negatives, including at least one negative edge (in fact at least three: the negative shore has three more edges than the positive shore). Therefore h(a)∈{−3,4,11}, using its congruence and excluding height 18. Each w is the sum of two allowed parent heights, and the same w works in all five splittings.

|w|possible t|absolute δ heights|
|---|---|---|
|2|1,2,3|all zero|
|9|0,1,2|all seven|
|16|0,1|all zero, or just one fourteen (then t=0)|
|23|0|all seven|

In particular 30 would force h(a)≥18. At 23 every split contains a height-15 parent, excluding T from C; the same applies to a height-14 column at 16. Two simultaneous absolute fourteens are impossible, since a transverse 022 would have absolute height 14. These are necessary types, with no existence claim.

**Actual signed sites when the heights are nonzero.** The positive-singleton cases have been [excluded](https://github.com/mxym/math/commit/f609c626c704795e9293b2dece2f1417ed48cfdb). Write O for the 36 negative singletons of z, each with a five-bit word recording its five δ signs; B for its seven negative doubles; and call the ten sites with δ=±2e_i private. Outside O and the private sites all five δ vanish. Let o=|C∩O| and b=|C∩B|. Then w=o+2b−2t.

In the five-sevens case, orient separately so Σ_C δ_i=7. For each of the ten pairs i,j the axis (δ_i+δ_j)/2 has sum +7, hence it never takes −1 on C. Every odd word in C therefore has at most one minus sign, and each private site in C has the plus sign in its own coordinate. Write a_i for the counts at the five words with just bit i reversed, and f_i∈{0,1} for inclusion of the positive i-private site. Coordinate balance gives a_i=(o−7)/2+f_i; the central word multiplicity in C is o−Σa_i. Test these six counts against the literal three remaining population tables, allowing the central word to be any of the 32 choices (no vertex transitivity). In populations 1/2/3 respectively the possible (central word, private-mask) counts at o=7 are 1/1/0, and at o=9 are 0/1/15; all other o are impossible. At w=23 it follows that necessarily o=9 and **all seven B lie on C**. Population 1 is excluded from w=23; population 2 permits only one central word, population 3 eleven. Also at w=23 there are at least fifteen different height-15 actual 230s at this C: the five high parents plus the ten fields c+(δ_i+δ_j)/2. The latter are pairwise distinct by the real orthogonality of the δ, and none equals a high parent because they vanish on T whereas the parents are positive there.

In the single-fourteen case orient Σ_C δ_i=14. For every j≠i both (δ_i±δ_j)/2 have sum seven and do not take a negative value on C. Thus all its odd vertices have the positive i-bit; no private site of a different coordinate belongs to C, and in coordinate i only its positive private site can belong. If that private is absent then o=14,b=1; if present then o=12,b=2. Each of the other four bits is balanced on those o odd sites. In the zero-height case all twenty transverse axes are balanced at C; no one-sided occupancy assertion is made there.

Run `python3 -IB verify.py` (standard library). It enumerates labeled central words and every private mask, not hypothetical graphs. These restrictions use the same physical C for every axis and do not, alone, exclude any of the three entire c0 populations or the four-family support.
