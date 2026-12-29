# At least four genuine markers on the mixed no-337 subface

Zhang, Yongxian

Assume rank 38, genuine 018 and 026 present, genuine 337 absent. On this whole subface at least four of the twelve monitored genuine marker families occur. If there are just four, the two in addition to 018 and 026 must be one of

| First | Second |
|---|---|
| 020 | 125 |
| 125 | 230 |
| 024 | 121 |
| 020 | 024 |
| 024 | 127 |
| 024 | 230 |

These are necessary support possibilities, not constructed graphs. The 337-present portion of the third entrance is not being classified here.

**Three quantitative clauses.** Write L20,L24 for physical neutral line counts, g for the positive-charge 121 count, A125,A127 for genuine positive-charge unit field counts, and G230 for the positive-charge 230 shell, which is unit. Then

* A125+L24 ≥ 4,442 ([previous single clause](https://github.com/mxym/math/commit/ca35e65f4fb309f48f1d1c2b77d6776d858b5f2d));
* L20+L24+G230 ≥ 197;
* g+L20+A127+G230 ≥ 52.

In particular no true family is inferred from its raw nonunit population. A125 and A127 are 344 times their native selected-unit chart forms. In the 230 shell, a coordinate at least two would translate down to charge one of square at most 17, below its minimum 21. At a coordinate at most minus two, translating upwards gives a charge-three field of square at most 33. The mass of a charge-three field is minus 33; equality forces every nonzero coordinate to be minus one. A coordinate equal to minus two instead becomes plus one after translation, and a coordinate below minus two gives square strictly below 33. This proves purity. Neutral squares 20 and 24 are likewise unit by the charge-one minimum.

The verifier rebuilds the [original 221-coordinate mixed-subface rows](../2026-12-29-both018-026-no337-upper-envelope/README.md), with nonnegativity of the two actual selected-unit counts and the integer inequality `(N-5000)(N-5001)≥0`. Here N counts 018 lines and `N(N−1)=2Σa_i`, so the last inequality is an explicit original-coordinate row. It checks all 370 exact nonzero multipliers in the three certificates. Logical enumeration uses the letters d=016,l=020,k=024,g=121,a=125,u=127,c=226,v=228,w=230. Each support must meet each of ak,klw,gluw. Of 512 formal supports, 176 violate these three clauses; the numbers not excluded by them for total support size 2,…,11 are 0,0,6,33,77,99,76,35,9,1. No sufficiency is asserted for any of the 336.

Run `python3 -IB verify.py` from the checked-out directory with its dependencies, or pass the original atlas zip, base script, stock script, and mixed upper-envelope verifier paths. No optimizer is needed.
