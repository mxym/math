# A square of the isolated shore points charges a genuine 444 at both radius-fourteen endpoints, at angle −22

Zhang, Yongxian

This is an all-rank theorem, without any absent markers, on a real 028 line f=S−T with four inner edges per shore and at least one actual same-positive 337 exchange along f. Let I be the union of the two sets of shore isolates (degree zero within their own shore). Each square of the physical bipartite graph on I is a whole connected component there. If C is such a square, every exchange b,b+f produces an actual 44-point set Q satisfying the 444 equation, such that

    Q∩I=C,    Q·f=0,    Q·b=Q·(b+f)=−22.

**Fixed (unoriented f, actual Q) recovers both C and the unordered exchange, across all positive pairs.** Thus, if s_f is the number of squares and n_f is the number of actual exchanges, the sum of s_f n_f over all such lines is bounded by the number of compatible physical (f,Q) flags, with no coefficient for positive pairs, orientations, or possible squares. Each used C supplies two actual 337×444 incidences at −22; these incidences alone are not asserted to determine f. The angle is not −23 and the old radius-25 matching does not price this new flag automatically. The square-free case is not excluded.

## The square transfer and its unique inverse

Use D=3I−A and d_u=D1_u. Orient b negative on S and zero on T and take c=b+D1_S+2*1−3f, exactly the unoriented mother field in the [terminal transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5). That proof gives c²=91−14e=35, sum c=11, (A+4I)c=2*1, c⊥f, and c=1−k on both shores (k the same-shore degree). In addition c·b=−1 because ||c−b||²=130−14e. Each site of I has c-value one. The square C has two sites from each shore. The degree bound in the local graph, or the fact I is bipartite, ensures C is an induced four-cycle.

Write D_C=D1_C. The general station formula is ||D_K||²=21|K|+2|K|²−14e(K), so ||D_C||²=60. Since D c=7c−2*1, one gets D_C·c=20. Hence c−D_C has sum 55 and square 55: it is a genuine 55-point indicator by integrality. Its complement Q=1−c+D_C has size 44 and (A+4I)Q=8*1. No abstract or merely native direction has been substituted. At a square station D_C=1, giving Q=1. At any outside c-positive site, Q=1−c−d_C would be negative if it had a square neighbor. In particular no such site is joined to C, Q vanishes on all other isolates, and there are no positive doubles anywhere. All edges from I to C stay inside C.

Using D b=7b+6*1, b·1_C=−2, and c·b=−1 gives Q·b=−33+1−14+24=−22. Since D f=7f and the square is balanced between the shores we get Q·f=0. Given f and Q, recover C as Q∩I, then c=1+D_C−Q, then b=c−D1_S−2*1+3f. Reversing f switches only the endpoint, so is not counted again. If several squares occur, each gives a different Q; for a fixed exchange two such Qs have intersection 16: the squares are disjoint with no joining edges, so ||D_C−D_C'||²=56.

## Physical restrictions on used shores, including the alternative with no square

In the presence of C every exterior station sees at most two square points; if it sees two they must be the endpoints of an edge. Opposite square points already have their two common neighbors inside C. Each of the four edges has its own unique outside cap. Every cap is outside both sign shores: it cannot be in the same shore as either of the two isolated endpoints to which it is adjacent. Thus a c-negative double (which needs at least two square neighbors for Q≤1) must be among these four actual caps, and c≤1 globally. At a shore site outside C, Q=k−d_C; such a site can see at most one point of C (it sees no isolate of its own shore and the opposite points in C already share their two neighbors). Therefore k≤2, and k=2 forces d_C=1 and Q=1. No triangle or higher-degree assumption was imposed to obtain this restriction.

Whether a square occurs or not, each shore containing four inner edges is a forest: an inner triangle or an inner square on l vertices would give an integral charged field ±f−D_K of sum −11l and norm 28+7l+2l²−14l strictly below 11l. A simple cycle among four edges has length 3 or 4. Thus each shore has 6 to 9 isolates. If s disjoint square components are present, remove their 2s vertices per side: the remaining bipartite graph is square-free and has maximum degree four. For shore sizes a,b after removal let B(a,b) be the largest integer m≤4min(a,b) such that the minimum sums of binomial(degree,2), with degree sum m, on a and b vertices are at most binomial(b,2) and binomial(a,2), respectively. The proof is just that no opposite pair has two common neighbors in a square-free bipartite graph, followed by integer balancing. The number of edges on I is at most 4s+B(a,b). For s=0 the square-free upper bounds at initial shore sizes 6,7,8,9 are

    16 18 19 21
    18 21 22 24
    19 22 25 27
    21 24 27 30.

No table entry or local shape is asserted realizable. Run `python3 -B verify.py` to replay the exact arithmetic.
