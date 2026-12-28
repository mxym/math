# Even payment degree on the four positive stations of a disjoint 230 double

Zhang, Yongxian

Retain exactly the hypotheses and labels of [the K1/K1 payment nonedge theorem](payment_nonedge.md).
Then **each of p and q has either zero or two neighbors in P**, not one. A zero-neighbor payment is an isolated negative station of the 230: since (A+4I)w=-4 and w(p)=-1, the number of its negative neighbors equals the number of its positive neighbors. A two-neighbor payment is a 230 zero adjacent to b,d (for p) or a,c (for q). The two payments are distinct and nonadjacent. Thus the 16 originally possible ordered payment labels reduce to 00,03,30,33; these four have not been certified realizable. This applies in the whole no-018/no-026/no-228 branch to every disjoint double, and in the +228 branch only for the two singular agreements. It is not a global nonexistence result.

The proof uses the earlier nonedge theorem, hence fix p not adjacent to q. It suffices to exclude 01,11,12,13:
* Exchange the two source roots by (a c)(b d), sending the parents f,g,h,k to h,k,f,g. This interchanges labels 1 and 2 **simultaneously** for both payment stations, leaving 0,3 fixed.
* Exchange endpoints in both roots by (a b)(c d), sending f,g,h,k to g,f,k,h. This exchanges p and q without altering the numerical labels. These are relabelings of arbitrary source data, not assumptions on automorphisms of the 99-vertex graph.

Use the six anchor values, exact integral charge-mass debits, source decks, exterior words and necessary induced/codegree tests of [the adjacent calculation](payment_nonedge.md). The included self-contained checker recomputes them from scratch with the correct *nonedge*. For completeness, one extra lossless filter precedes the signed partial-bijection enumeration: for each given six-bit adjacency mask m whose first two bits and next two bits have equal Hamming weights, both 230 decompositions give f+g=h+k there. Because an unnamed station carries at most one of f,h and at most one of g,k, every nonzero value of f-h must match the same mask with opposite g-k. Thus the multiplicities of signed masks must coincide between the two half-boards. We do **not** equate the multiplicities when the two root-neighbor counts differ.

| Representative | Proof of impossibility |
|---|---|
|11,12|Six-site combination of charge -3, cost 47 violates the integer coordinate mass inequality.|
|01|43 seven-site signatures; four source decks have 0,284,28,24 embeddings.|
|13|56 signatures; 91,2,173,51 decks; 9,450 and 102 two-deck boards. The signed mask filter leaves 28,432 candidate pairs. 101,920 complete gluings realize all four products; 5,904 agree with the induced deck edges and nonedges; none meets the graph-degree and codegree ceilings.|

Reproduction: `python3 -IB payment_even_check.py`. No external files, floating point, or optimizer. Each retained configuration would have to pass every test. In particular this argument permits genuine 228 elsewhere when checking K1/K1.
