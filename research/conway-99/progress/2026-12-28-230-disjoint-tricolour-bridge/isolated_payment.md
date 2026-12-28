# Both K1 payments of an actual disjoint 230 double must be isolated negative stations

Zhang, Yongxian

Keep the same hypotheses as [the even payment degree theorem](payment_even.md). Of its four residual pairs 00,03,30,33, **03,30 and 33 are impossible**. Thus any such real double must use two distinct isolated negative stations of the underlying genuine 230, neither touching any of its four positives. This applies to **every** disjoint double on the rank-38 no-018/no-026/no-228 support. On a +228 support the statement applies only to a double whose two acute-one contacts are both K1. We do not conclude that 00 is realizable or impossible. This is not an exclusion of either support.

The earlier theorem gives p,q nonadjacent and their only labels 0 or 3. Simultaneously exchanging endpoints within the two roots exchanges p and q without changing 0 or 3, so 30 reduces to 03. We give a finite exact necessary-condition certificate for 03 and 33. It uses no assumption about the absence of 228 elsewhere, no real solver and no solver timeout. Here is the complete join argument.

1. Generate all allowable seventh-site signatures on the six anchors and the four established 016 parents as in [the earlier exact construction](payment_nonedge.md). Each extra discarded signature has an explicit signed integral vector in the input producer, checked by the exact mass test from the earlier proof. Enumerate all shore-preserving eight-by-eight 016 source boards with all named embeddings and admissible exterior footprints; apply only the individual deck automorphisms. Group the sources as A=(f,h) and B=(g,k); distinct off-anchor sites within either group cannot coincide by K1. Prune each group if its forced degrees or pair codegrees already exceed the allowed ceiling.
2. For an unnamed site with six-bit anchor mask m, let delta be its number of c,d neighbors minus its number of a,b neighbors. Its four values obey (f-h)+(g-k)=delta. Each summand is zero or a single signed source value. For |delta|=1 the site appears in exactly one of A,B. For |delta|=2 it appears on both sides, and for delta=0 it appears either on neither or both. Where it appears on both, the signed values f-h and g-k agree for |delta|=2 and are opposite for delta=0. We may therefore group by the histograms of (m,sign) before joining. Unknown sites outside all four decks have all four source values zero. Their masks must have either no positive neighbor or one each of a,b and c,d: the two neighbor counts agree, and w=-n_ab is unit.
3. Count the 22 elementary features of the remaining 93 ordinary stations: the constant, six anchor neighbor indicators and their 15 unordered products. Their totals are fixed by the degree-14 and exact codegree 2-A of the anchors after subtracting the other anchors. A nonzero source site is counted on A when possible and on B only for |delta|=1, so its contribution is known before the actual identification of indices. Any row vanishing on every admissible all-zero-source mask must annihilate the residual feature vector. The Python generator computes such rows by exact Gaussian elimination and rechecks each of them. To see that the remaining inequalities are safe, each residual positive cross-pair codegree gives the *exact* number of source-zero sites of that positive mask, since no source-zero site meets any third positive station. Try their four possible p,q attachment masks with repetitions, decrementing the 22 charges. The four counts for mask with no positive neighbor are read from the remaining total, p-degree, q-degree, and pq-codegree. Never rule out a nonzero count for a mask allowed by the seven-site list. These tests overcount if a leftover untested constraint still fails.
4. Exhaust every possible partial identification between the two source partitions: exactly match the indicated signed masks needing both sides, with the complete source-sign word present in the admissible seven-site list. Retain all four scalar products. Two merged vertices that share a deck on both sides must have the same induced edge value. Preserve every existing edge **and nonedge** on every source deck, along with all known six-anchor masks. This both fixes the induced subgraphs and permits unknown edges between unshared residual stations. Demand no degree or named codegree excess and that every exterior projection on a deck can extend to one of its 113 allowed words.
5. For each resulting named partial graph, propagate only forced graph consequences. A saturated degree-14 deletes other edges at that site. Two common neighbors force a nonedge. Once a pair has already used its upper 2-A common neighbors, a known neighbor of one that is not already a common neighbor cannot acquire an edge to the other. For every exterior station with respect to each deck take ALL its currently admissible footprint words consistent with fixed edges and nonedges. Mark their intersection as forced edges and the complement of their union as forced nonedges. Two stations forced to have four neighbors in the same deck cannot be adjacent by the previously published real 016 exterior geometry. Contradictory forced statuses, an empty word set, excessive degree or codegree all reject the board. No assignment is made from an unresolved choice. Stopping after a fixed number of passes can only keep extra boards. Every completing physical graph is preserved throughout.

| Checkpoint | 33 | 03 |
|---|---:|---:|
| two half-board counts | 7,712 / 7,712 | 69,928 / 112,608 |
| signed masks and anchor feature equalities | 1,302,800 | 4,475,240 |
| with possible residual anchor counts | 115,409 | 1,094,672 |
| products and mutual induced-edge compatibility | 17,393 | 371,417 |
| degree/codegree ceiling | 256 | 27,520 |
| one-pass exterior words | 256 | 22,400 |
| survive forced propagation | **0** | **0** |

A positive **non-exclusion control** is 00. With the same filters and just the graph/016 propagation, 32,112 labelled configurations presently survive (31,920 after an additional, nonessential 125/230 field check). These are named partial graphs, not hypothetical full 99-vertex graphs, and are not counts modulo all isomorphisms.

Reproduce from this directory (Python 3 standard library; GNU or Clang C++17, no solver):
```sh
c++ -O3 -std=c++17 isolated_payment_join.cpp -o /tmp/conway-payment-join
set -o pipefail
for k in 33 03; do python3 -IB isolated_payment_input.py "$k" | /tmp/conway-payment-join "$k"; done
# Optional non-exclusion control: replace the two labels by 00.
```
The Python producer imports the already-published neighboring `payment_even_check.py` only for its exact single-site tests and source-deck enumeration.
