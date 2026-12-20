# At most one shared low site in the two-edge case

Continue the notation of [the common-endpoint calculation](README.md) and [the disjoint-edge calculation](matching-five.md).

**Corollary.** In the residual norm-18 problem, suppose $e=2$. The two exceptional sites have at most one common neighbor in $Z_1$. If the two edges between the distinguished signed pairs share an endpoint, the exceptional sites have exactly one common neighbor in $Z_1$.

The low contacts of the two members of $B$ together cover $Z_1$. The maximum possible intersection has size two, and that case requires low counts 2 and 3. The [disjoint-edge calculation](matching-five.md) excludes these counts when the distinguished edges are disjoint. For the other orbit, represented by $P_2=\{1,2\}$ and $N_2=\{1,5\}$, apply exactly the same reduction to the 78 signatures with low counts 2 and 3.

| Stage | Count |
|---|---:|
| Signatures | 78 |
| Charts on the 28 old vertices | 1,130,638 |
| Projected covers | 49,720,298 |
| Passing the Hall tests | 38,711,334 |
| Reaching the label search | 32,102,564 |
| Complete assignments of labels | 1 |
| Passing all local tests | 0 |

The only complete assignment occurs at signature 324. Thus the intersection of the low contacts has size at most one also for this orbit. The [earlier lower bound](README.md) gives equality in the common-endpoint case.

## Replay

Use the same [generator](signatures.py) and [checker](extension.cpp) as in the disjoint-edge calculation. The checker includes [the projected cover search](search.cpp). Run from this directory.

~~~sh
python3 signatures.py
c++ -std=c++17 -O3 extension.cpp -o extension
./extension --range 290 367
./extension --range 324 324 --reverse
~~~

The [full counts](star-five.txt) concatenate contiguous forward ranges. The [reversed check](star-five-check.txt) changes the order for the one signature reaching the final test. This exclusion is independent of the adjacency result for $B$ and uses no assumption on the graph's symmetry or modular rank.
