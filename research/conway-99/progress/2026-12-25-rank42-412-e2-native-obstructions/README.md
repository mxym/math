# Native obstructions on 73 support boards and a matching of opposite-edge exchanges

Zhang, Yongxian

Work on the selected rank-42 determinant-49, no-Fano, unique-extra-123 endpoint N=412, with the scope and shell zeros of the [two-axis theorem](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). The [preceding classification](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) found 5,196 canonical sign-support adjacency boards when both shores of an oriented 022 have two edges. This note excludes **73** of those boards. The 5,123 others are not claimed to extend. Neither the doubly matched family nor N=412 is excluded here.

## Explicit integral obstructions

Write q for the true 022 field, P,Q its plus/minus eleven-sites, and x its unique blank center. Include x as site 22 after the support in the previous classification's vertex order. Then x has no edge to the other 22. For integer coefficients form
$$
g=z_0q+\sum_{j=1}^{22}z_j d_j+h\mathbf1,\quad
a_0=\sum_{j=1}^{22}z_j,\quad h=\lfloor(a_0+4)/9\rfloor,\quad a=a_0-9h .
$$
Each g is a genuine native field if the board extends. Omitting station zero is just a basis choice, not a restriction on validity. Its norm and all 23 indicated values are determined exactly by the board: q²=22, q·d_j=7q_j, d_j²=23, d_i·d_j=2−7A_ij for different sites, and d_j·1=−11. If it is translated by l d_j and normalized by adding c times the all-ones field, the new charge and square are a+l−9c and
$$
g^2+23l^2+2l(7g_j+2a)-22(a+l)c+99c^2 .
$$
The recorded integer coefficient vectors, followed if needed by a single station translation, yield missing shells: 39 boards force 127, 22 force 226, six force 125, three force 018. Three more force a 123 which takes the value +1 somewhere (after orienting its charge to +1). No station has a +1. Therefore this is the unique extra s, whose positive sites must be independent and whose negative sites induce just one edge. The indicated positive or negative sites of each of these three boards already contradict one of those requirements. No conclusion uses completeness of a floating-point short-vector search. Each certificate is a single explicit integer obstruction independently checked against its pinned board.

## Opposite-edge exchange on all actual 022 axes

Let A be an edge of P and B an edge of Q with no edges between their endpoints. Put D_A and D_B for their station sums. Then w=q−D_A+D_B is another true oriented 022. Indeed D_A²=D_B²=36, D_A·D_B=8, q·D_A=14, q·D_B=−14. Hence w²=22, q·w=−6, and in w the endpoints of A are negative and those of B positive. The exchange is an involution on the eligible **unoriented** axes.

There is at most one such pair on any axis. Each endpoint of a positive edge sees five negatives. The shared triangle cap lies in Q, so their union misses exactly two Q sites. There is at most one compatible negative edge and vice versa. If two pairs existed, then both shores would have two edges and all cross-adjacencies among their eight endpoints would lie in the other two 2×2 blocks. Each such block has at most two entries: three would form an L, giving one cross edge two common neighbors (one on each shore). This permits at most four entries in the full endpoint core, against the proven lower bound five. Reorientation interchanges A,B. No eligible axis equals its own exchanged axis since |q·w|=6. Thus these exchanges give disjoint pairs globally. Of 5,196 canonical doubly matched boards, 377 have the local pattern; 376 of them survive the preceding 73 obstructions. These are counts of support types, not of actual axes in a graph.

If m counts eligible unoriented axes of every e, the number of true positive-charge 230s having two positive edges is exactly m. For an eligible q there are two such fields D_A−q and D_B+q. For the first, the positive edges are A and B (four positive sites is the entire positive shore). Choosing either edge as the inverse recovers one of the two distinct physical axes q,w. The second charge-two field gives the same two axes with opposite choices; the two fields differ since otherwise q·(D_A−D_B)=2q², whereas the left side is 28, not 44. Conversely any true 230 with two positive edges A,B gives the two disjoint no-cross edges in the inverse 022 D_A−h: A positive and B negative. This proves the exact count. In particular m is even. In terms of the sum E of the two-shore matching size e over the 110 axes, there are 2E−2m one-positive-edge 230s and 1744−2E+m with none, by the [published incidence count](https://github.com/mxym/math/commit/f3d2e6620de62cde6ff6ed63f27bf8b3c60008ea).

At a blank center x of q all four A,B sites are remote. A remote site bears its two labels in N(x) by μ=2. Labels of the two endpoints of A are disjoint: their only common neighbor is in Q, not N(x); likewise for B. The center remains blank for w iff the four labels of A as a set equal the four labels of B. Indeed the difference on N(x) is the difference of their two label occurrence functions and the value at x is unchanged. In that case the two edge pairings of the same four labels differ: two distinct points of the remote layer cannot bear the same two labels since the labels already have x as a common neighbor. They therefore form a four-cycle on those labels. This criterion does not assume that every exchanged pair shares a center.

## Replay

Use Python 3.10+ without third-party packages. First run the predecessor's `python3 -I -B verify.py OUT` to produce the two compact enumeration files, or use its already generated OUT directory unchanged. From this note run `python3 -I -B verify.py OUT`. Hashes pin both inputs; `witnesses.txt` uses zero-based board IDs in the canonical order. There is no numerical optimizer in the verifier.
