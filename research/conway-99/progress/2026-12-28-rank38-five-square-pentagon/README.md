# Fivefold actual squares: either ten pure-four contacts, or exactly a red pentagon

Zhang, Yongxian

Assume rank 38 in the fourth entry (no genuine 018 or 026); no assumption on 228 or 230. At an actual square orient every ordinary 016 which contains it with its positive diagonal at p,q and negative diagonal at a,b. If there are five such axes, their **red (angular-two) pairs form either the empty graph or exactly a 5-cycle**. All other pairs have scalar product four. If there are exactly four axes, at most two of their six pairs are red. These are restrictions on physical square occupancies, not exclusions of either surviving palette.

## Square shift

Use d_x=3 e_x−A e_x; for any neutral −4 field f, d_x·f=7 f(x), and for delta=d_p+d_q−d_a−d_b the SRG parameters give delta²=140. In particular delta·f=28 on every through-field and delta takes values 5,5,−5,−5 at p,q,a,b. The oriented common positions already contain two agreements of each sign; this is the complete agreement set, by the two-per-sign cell bound. The [actual signed-contact inventory](https://github.com/mxym/math/commit/f0fc250be3cc8b68905e53d13e9a0a5a317ac965) permits only +2 or +4 here: absolute zero has at most one agreement per sign; acute one or two has at most two opposition positions and acute four has none. An opposite orientation cannot have these four positions as oppositions. Absolute three would give a forbidden genuine 026. Thus each red pair has precisely two opposed positions outside the square, one of each sign, while a four pair has no other overlaps.

Let s be the actual occupancy, h the number of red pairs, and W=delta−Σ f_i. Then W is neutral and
```
  W²=140−40s+8 binom(s,2)−4h,      W(p,q,a,b)=(5−s,5−s,s−5,s−5).
```
We use the neutral nonzero integer floor 14 and the standard signed-unit short-shell fact: a double in norm 16 or 20 can be shifted by its station to an absolute-charge-one field of norm at most 11 or 15 (since the station vector has squared norm 23), below the floor 21. A norm-16 neutral is a genuine ordinary 016. Five is the general occupancy maximum by the five-cap argument in the signed-contact reference.

For s=4, W is nonzero and has norm 28−4h, so h≤3. At h=3 W is itself a through-016. It is not one of the four: equality W=f_i would require 28=delta·f_i=2·16+Σ_{j≠i} f_i·f_j, impossible. Nor can it be the sign-reversal of an oriented through-field, by the square signs. Thus occupancy would be ≥5, a contradiction. This argument concerns exact occupancy four; choosing four out of five does not impose its conclusion.

For s=5 the norm is 20−4h. The nonzero floor excludes h=2,3,4, and positivity excludes h≥6. At h=5 we have W=0; taking the dot product with each f_i gives 28=16+4·4−2 deg_red(i), so every degree is two. A simple 2-regular graph on five vertices is a 5-cycle.

## Why a single red edge is impossible

At h=1, W has norm 16. Select a source f_i not incident to that unique red edge. Its only intersections with the other four sources are the four square sites. Its eight nonsquare support vertices adjacent to the square each have exactly one square neighbor: inside its induced 016 core the two diagonal endpoints already use both graph common neighbors a,b (and conversely), and same-sign vertices are independent. At such a vertex delta equals exactly the value of f_i, and no other f_j is present. Hence W vanishes there, as well as on the four square sites. The four remaining vertices of f_i are blind to the entire square and at each of these W=−f_i. Thus W·f_i=−4 and the entire intersection of these distinct ordinary 016 axes is the blind tetrad. In the actual C8 nucleus, over its twenty squares, those four induced vertices form 12 two-edge matchings and 8 three-edge paths. None is a square. This contradicts the [full fourth-branch angle-four square theorem](https://github.com/mxym/math/commit/cf1278ce7d669b7d72bccba179da57f5cba33f96).

For h=0 the same calculation on all five sources shows W is an actual 020, supported on their twenty pairwise-disjoint square-blind stations, whose signs are the negatives of those in their respective 016. In particular the four square roots are outside W and adjacent to no W-station. For h=5 the zero field identity gives a different geometric conclusion: all twenty blind incidences are paired into ten opposed shared stations along the pentagon. No three fields can touch a blind station: a same-sign pair there would be a fifth agreement in addition to its square. We make no claim that either abstract fivefold mode is realized.

Run `python3 -IB verify.py` for the full C8 check and all 64/1,024 labeled degree patterns (no search cutoff).
