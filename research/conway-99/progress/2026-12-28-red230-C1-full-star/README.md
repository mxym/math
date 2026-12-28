# Every red one-opposition receipt has the full agreement star
Zhang, Yongxian

Work on either rank-38 fourth-entry support (no genuine 018 or 026; 125 and 230 present; with or without 228). Let two ordinary 016 fields f,g have acute product 2, a repeated same-sign agreement, and exactly one opposition. Normalize by simultaneous negation and exchange so that the three agreements are p,q (both positive) and t (both negative), while the single opposition x is positive in f, negative in g. These four distinct sites are the entire intersection. Let C1 denote the number of such physical source pairs.

**Conclusion.** Both pt and qt are edges. The three agreements induce a full two-edge star, never a single edge and an isolated site. Moreover the actual 230 rooted by the pair p,q has **no positive edges**. This uses no rank computation; the same conclusion holds whenever the actual signed-unit 230 source-shift premise holds. Neither C1 itself nor a whole support is here excluded.

**Counting consequence.** In every ordinary-pair inventory, delete the C1 profile with one agreement cross: each C1 contributes exactly one common two-star, zero missing agreement edges and zero repeated blind-edge incidences. If V0 is the number of independent-positive true 230s and T the number of actual double-root true 230s, then C1≤V0+T (also ≤V−J/2+T, for J the total number of true-230 positive edges). Each pair roots its one field at the repeated agreement diagonal, and a fixed field/root recovers the *unordered* pair: f+g=d_p+d_q−W, and distinct unoriented 016 lines have absolute product at most four here, too small to write f·(f+g)=18 as two such cross-products. A field has at most two roots; a second root can add at most one flag. For the sharper geometric statement no root-count bound is required.

## Exhaustive four-station contact

Write d_i=(3I−A)e_i. Use the [genuine same-shore 230 inverse](../2026-12-26-230-roots-global/): W=d_p+d_q−f−g is a signed-unit genuine 230. It is 1 on p,q. On t it has value 2−[pt]−[qt], so at least one of pt and qt is present. The opposition site x is anticomplete to all three agreements, since for each of them it belongs to the same independent shore of one of the sources. Both roots p,q are nonadjacent. An external common neighbor of p,q would have W=−2 and cannot exist. Inside the two nuclei every common neighbor of p,q is in one of their negative shores: the ordinary signed 016 nuclei have two independent 8-site shores and degree four between them. Let k_f,k_g be their two internal common-neighbor numbers. The only common negative station is t, so
```
k_f + k_g − [pt][qt] = 2.
```

Represent each ordinary 016 by its eight positive rows against the eight negative columns, bit masks (53,77,83,106,154,166,169,212), the standard C8 nucleus. Compute all signed row/column symmetries. The value eight is proved again by direct enumeration of every one of the 8! row permutations with an independently recovered column permutation. In each source enumerate all marked p,q,t,x tuples with the required signs, x anticomplete to p,q,t, and at least one of pt,qt present. Identify only genuine signed-core relabelings and the literal interchange of p,q, not the two differently marked sources. There are 144 normalizations for the first and 74 for the second. Match the two edges incident to t, require the displayed exact common-neighbor count and recheck the partial SRG upper bounds. This gives 228 templates: 108 with one agreement cross and 120 with two. There are 28 stations including both complete signed nuclei.

The missing adjacencies are exactly the edges between one source's 12 private stations and the other's 12 private stations. Two independent algorithms enumerate all legal full 28-station matrices. The first assigns each private station its neighborhood in the opposite 016 using the standard 129 possibilities: 0, any one positive plus one negative, or a deficient positive pair plus a deficient negative pair. These are necessary since the two shore degrees of an exterior vertex are equal, and two ordinary-shore sites can share at most two neighbors (each pair already has one or two of them inside; the deficient pairs form a cycle and have no three-clique). The second instead enumerates all 4096 zero-one rows on the twelve as yet unknown stations, tests signed balance and the actual common-neighbor capacities directly, and then assigns the rows of one shore recursively. Both algorithms require symmetric answers on every chosen pair and the SRG upper bound |N(i)∩N(j)|≤2−[ij]. They return exactly the same 4419 labelled completions on 83 templates. These are necessary placements, not graphs.

All positive sites of W lie among the 28 stations because outside the union W=−[ip]−[iq]. Evaluate W pointwise and count actual positive-positive edges. Exactly four placements have one agreement cross, each with one positive edge in W; the other 4415 have both crosses and have no positive edge in W.

## The four obstructions

For each exceptional 28-board assign one integer price (c,w). Let G_ii=14−deg(i) and G_ij=2−[ij]−|N_B(i)∩N_B(j)|. An actual exterior vertex determines a mask z meeting both full 016s in one of their 129 allowable masks, agreeing on the four shared stations, never adjacent to both p,q, and respecting all old degrees and common-neighbor upper bounds. Rebuild this entire superset independently for each board. The certificate checks
```
c + sum_(i≥j) w_ij z_i z_j > 0       on every such column,
71c + sum_(i≥j) w_ij G_ij < 0        on the actual demands.
```
Summing 71 physical exterior columns gives exactly the second expression, an integer contradiction. The source and 28-board enumeration, sparse prices and independent pure-integer price checker are included. No floating solver is needed for verification.

Run `python3 -IBu replay.py` with Python 3.10+ and a C++17 compiler. Do not disable assertions or compile with -DNDEBUG. The proof does not use the independent e=2/e=3 pure-red search (that different case has zero oppositions).
