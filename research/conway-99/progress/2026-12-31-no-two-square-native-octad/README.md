# No two-square native octad: a four-unit parity gap

Zhang, Yongxian

**Theorem.** In a hypothetical SRG(99,14,1,2) of station rank 38 over the field of order seven, eight distinct original-native Hoffman 22-sets whose indicators sum to zero modulo two cannot have singleton-intersection graph two disjoint four-cycles. There are no further marker assumptions.

The proof after the [known physical population](https://github.com/mxym/math/commit/a52a4d376cb882a0fdf7a003b85a2a0a2bb4103d) is a direct double count. It uses no enumeration of adjacency matrices, optimization or computer certificate. In fact it forbids that population in any graph with these parameters.

## The marked stations

Write A for the graph adjacency matrix. The eight labels are the Hoffman sets, arranged as two squares, left and right. A station carries the labels containing it. In either square call its two pairs of opposite labels the positive and negative diagonals, in arbitrary order.

The population theorem partitions the stations as follows.

* T: twelve stations carry a diagonal on each side, three for each pair of signs.
* S: eight stations carry a diagonal on one side and an edge on the other. Four have their diagonal on the left, two of each sign, and likewise on the right.
* D: 48 stations carry one label from each side, three for each choice.
* E: 31 stations carry no label.

These facts follow immediately from the four repeated masks and eight singleton four-masks in the cited table. Adjacent stations have disjoint marks by independence of the Hoffman sets. Among the 20 four-sites T∪S, adjacency requires complementary masks. The table has complementary pairs only in T, necessarily with both signs reversed. Write m for the number of these edges and d_x for the degree they give x∈T. We do not need their arrangement.

Each station in S has **eight** neighbors in D. Indeed each of its four missing labels must occur on four neighbors by Hoffman equality. No four-site can be a neighbor, and every neighbor in D accounts for two of the sixteen occurrences. Hence there are 64 edges between S and D.

## Two signed counts and a parity bound

Let f be the left sign on T, twice the left sign on S with left diagonal, and zero elsewhere. Define g with right in place of left. Both have sum zero and squared norm 12+4·4=28. For any station outside T∪S put
~~~
 t = (A 1_T)(x),   r = (Af)(x),   c = (Ag)(x),
 Q(x) = (r²+c²)/4 + (t−3)²/2 − 1/2.
~~~
Since r,c each have the parity of t, Q is nonnegative. Indeed for even t the last two terms together are nonnegative; for odd t the first term is at least 1/2.

At x∈D let a,b be the numbers of its S-neighbors with a left, respectively right, diagonal. Its single left label forbids one of the two left diagonals in every neighbor; likewise for the right. Thus all contributing signs agree in each coordinate:
~~~
 |r| = t+2a,      |c| = t+2b.
~~~
By completing squares we obtain the stronger bound
~~~
 Q(x) − 2 − 2(a+b)
   = (a−1+t/2)² + (b−1+t/2)² + (t−1)²/2 − 1/2 ≥ 0.
~~~
For odd t the two half-integer squares pay at least 1/2, and for even t the third term does. The 64 edges just counted now imply
~~~
 Σ_{D∪E} Q ≥ 2·48 + 2·64 = 224.
~~~

## The same sum from the graph equations

Put W=Σ_{x∈T} d_x². From A²=12I+2J−A, where J is the all-ones matrix, we have
~~~
 Σ_{D∪E} r² = Σ_{D∪E} c² = 336 + 2m − W,
 Σ_{D∪E} t² = 432 − 2m − W,       Σ_{D∪E} t = 168 − 2m.
~~~
Indeed fᵀAf=gᵀAg=−2m since both signs switch on each internal edge, while 1_TᵀA1_T=2m. The unrestricted t second moment is 12·12+2·12²−2m. On S all three counts vanish, and on T all three have absolute value d_x, explaining the subtraction of W.

Expanding the same expression for Q over these 79 stations gives
~~~
 Σ_{D∪E} Q = (336+2m−W)/2 + (432−2m−W)/2 − 3(168−2m) + 4·79
           = 196 + 6m − W
           = 220 − Σ_{x∈T} (d_x−1)(d_x−2) ≤ 220.
~~~
The last inequality uses only integrality of the degrees. This contradicts 224.

Together with the [empty-octad exclusion](../2026-12-31-no-empty-native-octad/) and the [four possible singleton diagrams](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de), this leaves only the complete bipartite and matched-cliques diagrams for a binary native eight-word. Neither is claimed to occur. This does not close any whole rank-38 entrance.

An optional arithmetic replay of the population and the identities is provided: run `python3 -IB verify.py` with the Python standard library.
