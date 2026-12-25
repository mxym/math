# An induced nine-bad four-edge set allows no common long good pair

Zhang, Yongxian

All four rank-38 entries, no color absent. Nine genuine bad 337 sources at a fixed positive root pair P with four short exchanges have **at most one mutually independent good extension**: every two good sources which are long to all nine must be short to each other. This does not say there is literally at most one such source. At any original root containing a nine/four witness the total number of physical short exchanges satisfies **N_P ≥ m+b−15**, where m and b count all sources and bad sources there.

Together with two eight-bad matching exclusions below, the following five full-graph rows hold without conditional inventory corrections (H counts the actual marked 026 partners of bad sources, not all 026):
~~~
 2N ≥ B+3H−124740          3N ≥ B+5H−178794
 4N ≥ B+7H−237006          3N ≥ 2B+4H−203742
 4N ≥ 3B+5H−282744.
~~~
These are separate supporting inequalities for the same population, not five disjoint counts. They do not exclude a full rank or prove that the residual populations are attainable.

## 11 real source fields

The [nine-source theorem](https://github.com/mxym/math/commit/6de843fbb9a174fff36a12a4ca278c259b2c9ded) gives four disjoint short pairs plus a singleton, five missing hat h and four missing j. For any family put L=Σ(r−19) over distinct source pairs; the nine-source total L9 is −37, −38 or −39. Suppose two mutually long good sources are long to all nine. Let S be the actual sum of all eleven, and
~~~
 F=S−6D_P−3d_h−2d_j+2·1.
~~~
Its charge is −2, hence its norm is at least 28. The physical scalar products with S are 286, 24, 17, −363 for D_P,d_h,d_j,1, and S²=18·11²+19·11−2L. Expanding gives **F²=−42−2L**, so L≤−35. All nineteen added pair weights r−19 are nonnegative. At each added label their sum to the nine is at least one because the original nine span the full nondegenerate six-space and the new label has native norm 2.

If L9=−37, each new label must cost precisely one to the nine, and their mutual cost must be zero. The [cost-one catalog](https://github.com/mxym/math/commit/b832945c8c8518c15ba0179085727d5a79f790c1) shows there is at most one such native label, and two identical labels have mutual cost two. At −38 no label of cost one exists, but the budget is only three. At −39 the budget is four; both labels must have cost precisely two and be orthogonal. For each actual named nine-Gram append all possible digit columns e_i+e_j for 0≤i≤j<9, retaining individual norm-2 extensions of native rank ≤6. Append all pairs of retained columns (including repetition) with diagonal 2 and mutual product zero. Across the 2,522 surviving nine-Grams there are exactly twelve unordered candidate column pairs at L9=−39, and **none** with completed rank ≤6. No physical extension is lost by relaxing to the Gram. This exhausts the last possibility.

For the full rooted consequence, fix the nine. Each of the b−9 additional bad sources must make at least two short contacts with them, since [ten bads have at least six short edges](https://github.com/mxym/math/commit/6b70da609a490a363bafccf9ec98bf0fa9c12728). If u good sources have no short contact with the nine they form a short clique by the theorem. The remaining g−u goods, where g=m−b, each pay a short to the nine. These and the four original edges are disjoint charges. Since binom(u,2)−u≥−1 we get 4+2(b−9)+g−1=m+b−15.

## Two genuinely different eight-bad obstructions

A residual short matching at P with eight bads cannot have either of these shapes:

* exactly three short pairs, both endpoints bad in every pair, plus seven singleton sources (two bad and five good);
* exactly four short pairs, both endpoints bad in every pair, plus seven good singletons.

Here the source counts n are 13 and 15, and the physical upper bounds on L(n,8) are −21 and −23 by the [four-block price](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02). Every short bad–bad edge has r≥8, and every long pair has 19≤r≤25. Let W be the sum of the least residues w=(r−19) mod 7 in 0..6. On a matching edge W−L contributes seven for r in 12..18, or fourteen for r in 8..11. The latter requires w≥3. Thus for a chart with native Gram w_ij, s actual matching edges and maximum matching number μ in the simple graph of w_ij≥3, the true physical cost satisfies
~~~
          L ≥ W−7·(s+min(s,μ)).
~~~
No product-2 r=7 correction is permitted on a bad–bad pair.

For n=13 and W≤21, k≤3 orthogonal anchors is impossible since T_3(13)=22. The [published exact four/five/six-frame generator](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) at this cutoff excludes the only four-frame preliminary box in 17 nodes, has no five-frame preliminary box, and retains nine six-frame charts. For n=15,W≤33 that generator already covers all 122 charts, including five-frame and multiple-outsider cases. Native multiplicities may repeat; identical physical sources are never counted. At s=3/4 respectively, compute μ by taking the first unmatched index, either omitting it or pairing it with every eligible remaining index. The minima of the displayed expression are −9 and −16. If W is above the cutoff then L≥(cutoff+1)−14s, giving −20 or −22. In both regimes the full physical budget is violated. The equalities assert only finite lower bounds, not existence of realizing graphs.

## All-fiber transfer and reproduction

Use the [unrestricted matching reductions](https://github.com/mxym/math/commit/b832945c8c8518c15ba0179085727d5a79f790c1), with t components, k short edges and h bad–bad edges. A residual with b=9 has exactly five bad-capable components, including four bad–bad doubles. The t−5 good-only components each contribute a mutually long good source long to all nine; thus t≤6. Delete the two eight-bad patterns proved above as well. For each key the verifier retains all b up to the prior upper bound except the explicitly forbidden cases. For each row dN≥a·m+c·b−I, direct maximization of a(t+k)+cb−dk gives I≤30,43,57,49,68 in the order stated. Each restored vertex contributes ≥2 short edges, and a+c=2d in all five rows, so every original root is covered. Summing over 4158 positive root pairs gives the constants in the statement.

Independent replay (no nonstandard Python modules):
~~~
c++ -O3 -std=c++17 nine.cpp -o /tmp/check-nine-good-pair && /tmp/check-nine-good-pair
python3 -I -B verify.py SHORT_CIRCLE/verify.py FULL_FIBER_PRICE/verify.py BROAD_COMPONENT_PRICES EIGHT_FOR_ELEVEN/anchors.py NINE_BAD_GOOD/verify.py BAD_PARTNERS/verify.py CHARGED_EIGHT/verify.py
~~~
Use the original first three paths named in [a50b041a](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869), along with that package's anchors.py. The final three checkers are respectively from [b832945c](https://github.com/mxym/math/commit/b832945c8c8518c15ba0179085727d5a79f790c1), [d845e985](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9), [26b0b4ca](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983). Digests are checked by the new and imported verifiers. 
