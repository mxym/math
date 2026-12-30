# Seven possible blind forests at an ordinary 016

Zhang, Yongxian

This necessary classification holds at every rank, with no palette restriction. It does not claim that any of the seven forests extends to a graph. Notation is as in the [ordinary exterior load budget](../2026-12-31-ordinary-exterior-load-budget/README.md): the 11 blind stations induce a graph B with five edges, and the eight height-two stations form the independent set X. Write g(b)=deg_B(b), N_X(b)=N(b)∩X; then |N_X(b)|=2+g(b), and g(b)≤3. The [one exterior triple theorem](../2026-12-31-ordinary-one-exterior-triple/README.md) bounds the number of height-one sites seeing three X by one.

Up to adding isolated vertices, if B has no degree-three vertex, its five edges form paths with one of the length partitions
```
3+2,  3+1+1,  2+2+1,  2+1+1+1,  1+1+1+1+1.
```
If it has a degree-three vertex, it is a whole claw component K(1,3), with either a path of length two or two separate edges outside the claw. In particular B has at most four isolated vertices. Its wedge count W=Σ_b binom(g(b),2) is at most four, and W=4 forces the claw plus a length-two path. These are blind components, not induced components of the whole 99-vertex graph.

**The claw is isolated.** Let b be the degree-three vertex. Its X-neighborhood has size five. Each of its three blind neighbors c sees at least three X, but at most one in N_X(b), by λ=1. They each see at least two of the remaining three X. Two distinct such c already have b as a common neighbor, so their X-sets intersect in at most one. Their traces on the three remaining X must therefore be the three distinct two-element sets. They have precisely one more X-neighbor each, in N_X(b), proving g(c)=1. Those three extra X-neighbors are distinct because each pair of c already has a shared X outside N_X(b). Only two blind edges remain outside the claw.

There is an additional named constraint within the claw: the three leaves and center have pairwise disjoint height-one neighborhoods. A pair of leaves already has its two common stations (center and one X); each center-leaf edge already has its one X common station. Of the six height-one neighbors of the center, exactly two have X-load one and four have X-load zero. Indeed the other two members of N_X(b), outside the three center-leaf triangles, must each form a triangle at b with a height-one station (the neighbors of a station form seven disjoint edges). Their height-one mates are distinct. The individual blind row in the exterior load budget gives total X-load 14−3·3−(1+1+1)=2 on these six neighbors.

**Paths.** If there is no claw, suppose three degree-two vertices form a path on three distinct vertices (allowing a closing edge). Each pair is adjacent or has a common blind neighbor, so their X-sets, each of size four, have pairwise intersection at most one. Their union has size at least 3·4−3=9>8. Thus no cycle exists and every path has at most three edges. The five listed partitions are all possibilities.

**An obligatory height-one cost.** If n2,n3 count height-one sites of X-load two and three, then n2+3n3=9−W≥5. Since n3≤1, there are always at least two height-one sites of load two. Without the claw-plus-path exceptional shape n2+3n3≥6 and n2≥3. This counts actual sites on one specified ordinary line, not a globally disjoint inventory across different lines.

Run `python3 -IB verify.py` for an independent finite replay of the X-set intersection obstructions, all forest partitions and the load bounds.
