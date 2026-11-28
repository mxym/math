# A sharp sparse boundary for the Montanaro circuit width

The minimum width in Montanaro's Hadamard-and-phase representation is already NP-complete when the degree-two monomials form a matching and **every variable is used in exactly three monomials**. In the hard instances, each variable appears in one quadratic and two cubic monomials, and any two distinct cubic monomials share at most one variable. On the same quadratic-matching restriction, every-variable occurrence at most two admits a simple exact polynomial-time width algorithm. The hardness proof is an exact identity with maximum cut in a simple 3-regular graph. Separately, the exact *gap* is already #P-hard for pure cubics of occurrence two and linear incidence, where the width is just N.

[Montanaro, arXiv:1607.08473](https://arxiv.org/abs/1607.08473) introduced the width and asked for its complexity in Problem 9; [Ji–Liu–Zhou, arXiv:2606.18201 / TQC 2026](https://arxiv.org/abs/2606.18201) already settled general NP-completeness, degree-two hardness, and the general approximation factor 49/48−ε. The contribution here is the much more restricted monomial incidence, its exact Max-Cut characterization, and the complementary occurrence-two result, not a new claim about the general problem. The width theorem is an obstacle to a particular optimization used in the normalized gap representation. The separate gap result concerns exact answers, not additive physical estimates. Neither gives a result about whether P equals BQP.

## 1. Model and the matching condition

Use exactly the circuit-to-polynomial model of Montanaro. A single symbol labels a maximal segment of a wire between its internal Hadamards. Each internal H contributes the product of its predecessor and successor symbols. A Z, CZ, or CCZ contributes the product of the symbols at its gate modulo two. The initial and final Hadamard columns are external and not counted as segment transitions. Circuit width w(f) is the minimum number of wires whose associated polynomial equals the supplied f (up to naming of distinct symbols). Variables are explicit; zero constant term is understood.

A quadratic monomial from an internal H cannot cancel with anything: its two variables occur on the same wire, never simultaneously, so no CZ can use that pair, and the corresponding transition occurs once. If all quadratic monomials of f are edges of one matching, every wire consequently has at most two segments, and a two-segment wire must use one of the matching pairs. Call such a pair merged. Unmerged symbols each have their own wire. With N symbols and m merged pairs, the width is exactly N−m. The quadratic term of an unmerged pair can be supplied by CZ on its two permanent wires. Here a permanent wire means a wire with no internal H, not the absence of the external boundary operations.

A cubic term requires its three symbols to coexist before some internal gate time. If two merged pairs switch at times t_i and t_j, requiring the early symbol of i to coexist with the late symbol of j gives t_j<t_i. The converse early-late pairing reverses the strict inequality. Equal times cannot help, since a phase gate using either wire must be serialized on that wire. Canceled pairs of phase gates are irrelevant to the constraint; every monomial present in f has some contributing gate. An extra unused symbol on a moving wire would force a quadratic monomial containing it; adding unused permanent wires never helps.

## 2. A graph family whose width is exactly the complement of Max Cut

Let G=(V,E) be a simple 3-regular graph with m edges. Give each edge e a pair of distinct variables a_e,b_e. For each incident pair (v,e) designate u_(v,e) as one of the two variables on e, with opposite choices at the two endpoints of e. Denote the other variable by u'_(v,e). Define

    f_G = sum_(e∈E) a_e b_e
          + sum_(v∈V) [
                prod_(e incident to v) u_(v,e)
                + prod_(e incident to v) u'_(v,e)
            ]                       over F₂.

Each variable occurs once in a quadratic, and once in exactly one of the two cubics at each endpoint of its edge. Thus all occurrences are exactly three. No two cubic terms cancel: the two at a single vertex are disjoint, and two distinct vertices share at most one incident edge. The same observation gives the promised pairwise intersection condition.

**Lower bound.** In any realizing circuit, color a vertex v by whether the designated u_(v,e) on its merged incident edges is the early or the late symbol. This is well-defined if any incident edge is merged: if two such designated symbols had opposite chronological sides, the first cubic at v would force one order of their two transitions, and the complementary cubic the reverse order. If no incident edge is merged, choose the color arbitrarily. Every merged edge crosses this cut, since its opposite endpoint designates the complementary symbol. Therefore at most MaxCut(G) pairs merge, and w(f_G)≥2m−MaxCut(G).

**Upper bound.** Given any cut, merge exactly the crossing edge pairs. Choose their orientation so that at a color-zero vertex every designated symbol of any incident merged edge is early, and at a color-one vertex it is late. The choice is consistent across a crossing edge because the two vertices designate opposite symbols. All unmerged-edge symbols are permanent. Place the two cubic gates at each vertex in the early and late phases, in the order dictated by its color. Every variable in each such gate is then available: either it is a permanent segment or it has the appropriate chronological side. Put all internal H transitions between the two phases and each required unmerged-pair CZ at any time. This constructs a circuit of width 2m−|cut|. Hence

    w(f_G) = 2m − MaxCut(G).

There is no requirement to find a common ordering of different internal Hadamards for this construction; early-before-all and late-after-all suffice.

## 3. Complexity consequences

Membership in NP follows either by supplying the merged pairs, their orientations and a phase-gate schedule, or by a general circuit certificate (cancel duplicate diagonal gates on identical symbols and retain the H transitions). The certificate is polynomial in the explicit monomial representation. The identity and [Alimonti–Kann on Max Cut at maximum degree three](https://doi.org/10.1016/S0304-3975(98)00158-3) prove the stated restricted NP-completeness. To pass from maximum degree three to simple 3-regular graphs when needed, attach one copy of a K₄ with an edge subdivided for each missing degree at each original vertex. Join it by one bridge from the degree-two subdivision vertex to the original vertex. The resulting graph is simple and 3-regular. The subdivided K₄ has maximum cut six (choose the original endpoints of the subdivided edge on the same side, and the two other original vertices and subdivision vertex opposite); flipping its entire cut always cuts the bridge too. Thus each attached copy contributes exactly seven independent of the old cut. This regularization has linear size.

The structural reduction is also approximation preserving. One can decode a cut of size at least 2m−w from any realizing circuit of width w by the lower-bound proof. Since MaxCut(G)≥m/2, the optimal width is at most three times the optimal cut size, and the decoded cut error is at most w−w(f_G). This is an L-reduction. If starting from max-degree-three without regularity, remove isolates before the bridge padding; the number of attached gadgets is at most 3|V|≤6|E|, the additive optimal-cut shift is O(MaxCut(G)), and solution error cannot increase when restricting a cut to the original vertices. Hence this sparse family is APX-hard under the same standard reduction notion. No improvement to the general numerical 49/48−ε threshold is claimed.

The hardness also rules out a uniform polynomial-time compiler guaranteed to attain w(f)+O(log N) on this sparse family, unless P=NP, where N is the number of symbols. One can use disjoint graph copies: their polynomial widths add by the identity, while the supplied occurrence and intersection restrictions persist. With N copies of an N-symbol polynomial, the allowed logarithmic error is eventually smaller than the gap N between two consecutive possible underlying widths; divide the returned width by N and round down. For a two-sided approximate value rather than a circuit, nearest-integer rounding works once the error is less than N/2. This addresses specifically the low-additive-overhead compilation contemplated by Montanaro after Problem 9, not a claim about approximate gap estimation without such a compiler.

## 4. Two occurrences are easy with a quadratic matching

Suppose the quadratic monomials form a matching and every variable lies in at most two monomials. A paired symbol then appears in at most one other monomial (linear or cubic). If the two endpoints of a quadratic edge occur together in one cubic term, they cannot share a wire: that gate needs both simultaneously. Call such edges blocked. No other pair need remain separate.

Indeed order all linear and cubic gate events arbitrarily. For each unblocked pair, its two endpoint symbols, if used in such events, occur in distinct events. Put the symbol used earlier first on its merged wire and insert its H between the two events. If an endpoint has no other event, place its segment first or last so the sole required symbol is available; if neither has an event the H may occur anywhere. These placements never obstruct a gate or each other: each merged wire changes only once, and each of its symbols is requested in at most one event. Unpaired symbols and both endpoints of each blocked pair are on permanent wires. Put the CZ for any blocked pair on those permanent wires. Thus the exact width in this case is

    N − (number of quadratic edges not blocked).

One finds the blocked matching edges by scanning the cubic supports. This polynomial regime and the 3-regular construction exhibit the occurrence-two versus occurrence-three transition under the same quadratic-matching restriction.

## 5. The exact gap has a different boundary: occurrence two is already hard

For a simple 3-regular graph G, give each edge e a variable x_e, and let

    g_G(x) = sum_(v∈V) prod_(e incident to v) x_e.

Every variable occurs in exactly two cubic monomials, and any two distinct monomials share at most one variable. There are no quadratic terms, so the width is trivially the number of symbols. Nevertheless, computing gap(g_G)=sum_x (−1)^{g_G(x)} is #P-hard under polynomial-time Turing reductions.

First allow cubic multigraphs, with a loop counted twice in the incidences of its vertex. View the gap as a tensor contraction, with one bit per graph edge and the vertex signature F(a,b,c)=(−1)^{abc}. Its two-term expansion is

    F = u⊗u⊗u − 2v⊗v⊗v,        u=(1,1),  v=(0,1).

On summing the edge bits, the resulting two-component spin model uses edge bilinear inner products u·u=2, u·v=1, v·v=1, and weight −2 per vertex assigned the second component. Since it is 3-regular, distribute that factor across the three incidence slots by using α=cuberoot(−2) on each second-component endpoint. The edge-weight matrix becomes

    [ 2       α  ]
    [ α       α² ].

This is exactly the fixed-interaction partition function with no vertex weights. By the [Cai–Kowalczyk dichotomy for spin systems on regular graphs](https://doi.org/10.1016/j.tcs.2012.01.021), it is #P-hard. For this condition one may also consult the explicit Cai–Kowalczyk criteria reproduced in [Cai–Guo–Williams, §2.5](https://arxiv.org/pdf/1204.6445): the off-diagonal value is nonzero, neither diagonal vanishes, and the diagonal product 2α² is neither α² nor −α². All their tractable cases are excluded. The rank-two expansion, including the α³ factor, is valid even for loops.

To ensure simple graphs without assuming any such promise on the source of that theorem, use this explicit interpolation. Take a copy of K₄ with one edge removed. Its two degree-two vertices are ports, each with one external bit. Put F at its four vertices. The resulting binary matrix from contracting the five internal edge bits is

    D = [ 20  12 ]
        [ 12  12 ].

For example, with port bits x,y and internal bits a,b,c,d,e, the exponent is xab+ycd+ace+bde. Summing e imposes ac=bd and contributes a factor two; the remaining sixteen assignments give the displayed entries. The two eigenvalues λ±=16±4√10 are distinct and strictly positive. Write D=λ₊ P₊+λ₋ P₋ for its two complementary spectral projections.

For each k≥1, replace **every** original edge by a series chain of k such gadgets, with fresh internal vertices for every chain, and keep F at all original and fresh vertices. The original spin graph may have loops or repeated edges; the new 3-regular graph is simple in all cases, since each incidence connects to a fresh distinct port and no original edge remains. A chain contracts to D^k. Thus, for an original graph with m edges, its new gap divided by λ₊^(km) is the evaluation at t=(λ₋/λ₊)^k of a single polynomial of degree at most m. That polynomial uses the edge matrix P₊+tP₋ in the original F contraction. The m+1 evaluations k=1,…,m+1 interpolate the value at t=1, which reinstates the identity contractions and hence gives the original hard value. Everything is exact in Q(√10); fixed-field powers and the products in the interpolation formula have polynomial bit lengths because all exponents and all numbers of factors are polynomial in m.

For comparison, with at most one occurrence per symbol the exact gap factors over disjoint monomials: a degree-d nonconstant monomial contributes 2^d−2, and every unused symbol contributes two. Hence here the occurrence-one versus occurrence-two boundary for *exact gap* is sharp, whereas occurrence two was tractable for the separate *width* problem. No assertion about BQP-hardness of unit-scale additive amplitude estimates follows from this exact-counting result.

Normal replay:

    python3 theoretical-cryptography/verify_factor_sparse_cubic_width_and_gap.py

The checker uses explicit term-event precedence (rather than the cut identity) to find the exact width in small cases, checks constructive schedules and the graph padding, tests the occurrence-two width formula separately, and checks diamond contraction and fixed-field interpolation against direct gap counts.
