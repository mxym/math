# Every six-prism root has one of twelve marked two-word edge types

Zhang, Yongxian · 2026-12-20

This is an unconditional reduction for a **root whose six wing components are prisms**, independent of a global mod-seven rank or graph automorphisms. It does not say every 99-graph has such a root. The subsequent rank-38 completions of the twelve types are a separate problem.

Let x be far from the root triangle; the far subgraph H is 8-regular on 60 vertices. Each far vertex is a six-letter word, one signed wing-colour from each prism and two of each of the three physical colours. In its full degree 14 the other six neighbors are exactly those six old stations. At each of the six contacts u of x, the edge xu has a unique common neighbor z; no other old neighbor of x can lie there (different prism components). Therefore z is a far neighbour of x sharing that station. The six such z are distinct (otherwise the edge xz had two old common neighbours). Call the resulting 180 undirected far edges I; each has exactly one shared literal. In the perfect matching on the fourteen neighbours of x, the six old contacts pair with these six I-neighbours. The remaining two far neighbours pair with each other. Their triangle has no shared-contact edge, since every I-edge already has an old third site. Thus the other 60 far edges form exactly twenty vertex-disjoint triangles.

For a fixed x and prism, the eight H-neighbours of x take its own letter once, each of the three letters adjacent to it in the prism once, and the other two letters twice. Indeed for its own old vertex the x–old edge needs one common neighbour and has none old; for an adjacent letter this nonedge needs two common neighbours, one already given by x’s own station; the remaining two letters have no old common neighbour with x. So exactly one choice has the same colour and opposite sign; exactly three have the same sign (the own letter and the two other-colour neighbours of the same sign). Sum over 60 words and six components, divide by two for unordered edges: all far edges together contribute 180 same-colour/opposite-sign incidences and 540 same-sign incidences.

On an I-edge let l and t count, respectively, the same-colour and same-sign positions **among the other five columns** (no other literal agrees, so same-colour implies opposite sign). Then Σ_I l≤180. Each I-edge already contributes its shared-position same sign. Each of twenty far triangles in each of six columns has a pair of equal signs (three signs take only two values), so Σ_I t≤540−180−20·6=240. Hence Σ_I(l+2t)≤660 < 4·180. There is an I-edge with l+2t≤3.

**Orbit calculation not requiring any graph automorphism.** Relabel prisms, simultaneously flip both triangle signs within any prism, and globally permute the three wing colours; these are isomorphisms of the *input root*, and may permute completions rather than stabilizing one. Move the shared station to colour P+, prism0. The first word can then be changed to 002244 (letter=2colour+sign). The other word has the same centre, differs at its remaining five coordinates, and also uses two letters of each colour. There are 369 choices. To classify unordered edges, encode each of the remaining five coordinates by 2(3a+b)+u, where a,b are the two ordered colours and u is sign disagreement; sort the five integers (column permutations), then take the least list under the remaining P-fixing colour transposition and endpoint exchange. This is a complete invariant: after matching the columns, an independent simultaneous sign flip per column lines up the first sign in that coordinate, whereupon the recorded disagreement lines up the second. All 369 give 47 unordered-edge types. The bound leaves the following 12 representatives with first row 002244:
```
 second    l t   second    l t
 021535    1 1   031535    1 0
 041533    0 1   051523    0 1
 031435    1 1   051533    0 0
 051433    0 1   031355    3 0
 051335    2 0   014533    1 1
 015533    1 0   013535    3 0
```
The various displayed representatives are not claimed to be the canonical least six-digit strings; their keys under the stated invariant are pairwise different and exhaustive.

**Preparing three-word branches.** For each of the twelve fix a third physical P-port not occupied by its two words (one further P letter in each far word determines its port). Every completed star must use the specified port exactly once. Test all 96 six-letter words at that port (remaining four coordinates are two Q, two R, with free signs) and keep only those agreeing with either of the two original words at most twice including the centre. Apply only the explicitly computed stabilizer of the unordered given edge **and** of the fixed third port in the old root to eliminate equivalent third words. Each branch carries the two original words as a matched pair and the third as distinct; none of the seven remaining words or their pairings is prescribed. Picking the port with the fewest resulting representatives gives the 12 branching sizes 54,31,54,22,54,32,31,32,54,18,36,64 (their sum is 482). These type/orbit counts are not a count of globally realizable graphs. Only a full elimination of all twelve edge types would exclude the entire six-prism root for the rank then tested.


[Exact orbit verifier](2026-12-20-rank38-six-prism-necessary-edge-types.py) and [branch data](2026-12-20-rank38-six-prism-necessary-edge-types.json). No finite rank constraint is used in generating these necessary alternatives.
