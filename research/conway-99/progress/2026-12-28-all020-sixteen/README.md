# Every actual 020 axis receives at most 16 disjoint double-root 230 fields

Zhang, Yongxian

Assume no genuine 018 or 026; no restriction on 125, 228, 230 or rank. Previously the per-axis price was 16 for independent 020 shores and 20 for an edged axis, with m at most 8 or 9, respectively [physical inventory and exact independent-axis proof](https://github.com/mxym/math/commit/c95363d5642ba2faea018b42e934075ecf28a5e2). We eliminate m=9 on an edged axis and the only way of reaching 17 at m=8. Thus **every axis has at most eight ordinary 016 invoices** and the number T of genuine disjoint double-root 230s satisfies

    T <= 16 L20

without any positive-edge correction, where L20 is the number of actual unoriented 020 axes. This is a bound on doubles, not all genuine 230s and not a proof of a whole branch.

**The nine-invoice board.** Apply the linked physical results: all invoices form a matching and their used end sites are independent on each shore. Between two distinct invoices the two possible crossings are both present or both absent. On an edged axis each shore of cardinality ten has precisely one edge. Label the nine actual invoices (p_i,q_i) for i=0,...,8, and call the unused points p_9,q_9. There is an internal positive edge p_r p_9 and internal negative edge q_s q_9 for some r,s in 0,...,8, possibly equal. The square of the sum of the nine invoice sums gives e0=20-[p_9 q_9]/2 where e0 is the integral number of zero-crossing pairs, so the two unused points miss each other. They have five opposite-shore neighbors each because AW=-4W, and the same is true at p_r,q_s; every other used site has four.

Let G be the symmetric zero-diagonal 9-by-9 adjacency from used positives to used negatives, and X={i:p_i~q_9}, Y={i:q_i~p_9}. Both sets have size 5. The row and column degree equations give
```
deg_G(i) = 4+[i=r]-[i in X] = 4+[i=s]-[i in Y].
```
There are just three label cases:
* If r differs from s, X=B+{r}, Y=B+{s} for a common four-set B disjoint from r,s. Core degrees are 3 on B, 4 on the other five.
* If r=s and belongs to X=Y, write these as B+{r} with |B|=4. The same degree counts hold.
* If r=s and does not belong to X=Y, that five-set has degree 3, r has degree 5 and the three remaining sites degree 4.

For any such simple G the two internal edges and X,Y specify the entire induced graph on the twenty named sites. In an srg(99,14,1,2) no adjacent pair can already share more than one named neighbor and no nonadjacent pair more than two. **Every board violates this condition.**

Two independent, exact finite enumerations are included. In the Python replayer, for the first two cases fix B as the first four and enumerate induced graphs on it and the last five up to permutation; add all bipartite rows at their prescribed margins, then try all marked r,s in the high five. The third case uses the four high-degree sites followed by the five low-degree sites, trying every one of the four as degree five. An optional prior filter only discards 9-core pairs already having >2 common neighbors. Exact catalogue sizes (before filter, after, extended role-labelled boards) are (2848,694,17350) and (8092,1346,1346); in both extended catalogues each board violates at least two named-pair inequalities. No distinct mathematical cases are counted by comparing those labelled numbers.

The independent JavaScript replayer fixes actual labels in each of the three cases and fills the 9-by-9 symmetric matrix directly, without using any small-graph catalogue or isomorphism reduction. Its only prunings are prescribed remaining degree and the above necessary named-pair inequalities on the partial 20-point graph (an already excessive codegree cannot decrease by adding edges). Row-depth populations for the three cases are respectively
```
1,49,742,3102,3192,0,0,0,0,0
1,52,942,5592,9816,288,432,192,0,0
1,0,0,0,0,0,0,0,0,0.
```
Thus no edged axis has nine invoices.

**The eight-invoice endpoint.** From the same squared-sum identity at m=8, e0=16+(l-c)/2, where l counts the internal edges among the two unused positives and two unused negatives and c the cross edges between these two pairs. Since l<=2, e0>16 would require l=2,c=0. The two unused positive sites would then be adjacent, and each would have five neighbors among the eight used negative points (both unused negative points are unavailable). Their two five-subsets of an eight-set have intersection at least two, contrary to the single common neighbor of an adjacent pair. Hence e0<=16. At m<=7 the physical projection bound e0<=m+3m²/20 is already <=14 after taking its integer part. Each actually paid double determines at most one qualifying pair on that axis, while not every zero-crossing pair needs to be payable for this upper bound.

**Reproduce** with `python3 -I verify.py` and `node independent.cjs`. Neither verifier requires dependencies, input data or access to an optimizer.