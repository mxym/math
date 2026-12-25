# The nine-bad four-edge residual admits at most two jointly long good extensions

Zhang, Yongxian

All rank-38 entries, no absent colors. Start with nine bad 337s on one positive pair with four short exchanges. Among additional good 337s long to **every** one of the nine, no three are mutually long. This is an independence cap, not a limit of two on the whole number of extra goods. It gives new whole-fiber lower bounds without a bad–bad-edge or other exchange correction:

|left side|lower bound at one root (m genuine sources, b bad)|
|---|---|
|2N|m+3b−31|
|3N|m+5b−44|
|4N|m+7b−58|
|3N|2m+4b−50|
|4N|3m+5b−69|

Keeping the same slopes and summing over the 4158 roots replaces m by B, b by H26, and multiplies the constant by 4158 (e.g. 2N≥B+3H26−128898). These are joint support rows, not five bounds to add independently. H26 counts actual marked negative-three-path 026s, not the whole norm-26 shell. No whole marker entry or rank has been excluded.

## Completion of the nine real labels

The [previous nine-bad theorem](https://github.com/mxym/math/commit/6de843fbb9a174fff36a12a4ca278c259b2c9ded) leaves 4K2+one isolate, hats five/four and L9=Σ(r−19) in {−37,−38,−39}. Its named-Gram enumeration has 2,522 rank-≤6 tables. The new checker also checks that all have **exact rank six**. They span the whole native space, which is nonsingular. Every long new source has positive total native cost to the nine; zero cost would be the zero vector, not square two.

If three additional goods were jointly long then the full twelve cost would be L9 plus their nine-to-three costs and three nonnegative mutual costs. The [four-region bound](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) on these 12 sources with nine bads split 5+4 is **−34**. The remaining allowance is 3, 4 or 5, respectively. Each native vector costing just one must have scalar-product column a single unit coordinate e_i. For each named Gram, append e_i with diagonal 2 and test exact rank ≤6; there are just nine checks per survivor. At L9=−38 or −39 **none** is possible. At L9=−37 there is at most **one** possible e_i for that Gram; only 38 named tables have one. Three costs already total at least six in the former case. In the latter, allowance three forces all three new labels to equal the unique possible vector (the spanning nine determine it), whereas two copies of that label spend a further two on their physical long pair. Contradiction.

## Transfer from an actual matching to arbitrary graphs

Peel vertices of degree ≥2 in the physical short graph, leaving a matching and singletons. Let t count its components, k the number of short matching edges, h the number bad–bad among those, c the number mixed, s the number of bad singletons and z=h+c+s the number of groups with a bad. Their maximum-bad transversal is long, its size is t and its bad quota is z; the total b=z+h and m=t+k. The updated caps for z by t=0,…,18 are

    0,1,2,3,4,5,6,6,6,5,5,5,5,4,4,3,2,2,1.

These combine the prior true [six-bad plus two-good cap](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1), the [13/5 ban](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849), and the [15/4 ban](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3), while keeping the existing long-fiber caps on the other shelves. Adding two genuine endpoints to each of five bad–bad groups would be an induced matching of five on ten bads, [now impossible](https://github.com/mxym/math/commit/6b70da609a490a363bafccf9ec98bf0fa9c12728). Therefore h≤4. At z=6, h≤1 from the six-group switch theorem, so b≤9 everywhere. At b=9 only z=5,h=4 can remain. The nine bads have exactly four shorts; the t−5 groups without bads supply t−5 mutually long goods, all long to the nine. The new theorem gives **t≤7**. At t=12,z=5 and t=14,z=4, h is zero by the [two boundary no-switch results](https://github.com/mxym/math/commit/224cd1345532b08033c483a08158b0732f174848).

The attached integer enumeration applies these restrictions simultaneously to the [all-size partner chart](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9). In particular it uses the previous pointwise native-cost floors, physical lower-deficit tests on any submatching, and the previous correlated hat bound for t=14…17. For smaller t it conservatively permits all early-switch counts (no claim that a given table is natural). For each row dN≥am+pb−C, maximize a(t+k)+pb−dk. In the table's order the necessary equality triples (t,k,h,b) are (10,3,3,8)/(11,4,4,8); (7,4,4,9)/(10,3,3,8); (7,4,4,9); (11,4,4,8); (11,4,4,8). These refer to the **peeled matching**, not the entire original fiber. Reinstating a removed vertex increases the slack by at least 2d−a−p≥0 in all cases.

Reproduce:

1. `c++ -O3 -std=c++17 nine.cpp -o /tmp/conway-nine-plus && /tmp/conway-nine-plus`
2. `python3 -I -B verify.py PATH_TO_BADPARTNERS_VERIFY.PY PATH_TO_CHARGED_EIGHT_VERIFY.PY`

The two predecessor checkers are the respective verify.py files in commits [d845e985](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9) and [26b0b4ca](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983); checksums are pinned. No external numerical optimizer is used.
