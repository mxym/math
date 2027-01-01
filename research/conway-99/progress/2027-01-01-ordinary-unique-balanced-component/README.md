# A physical edge has at most one balanced component of ordinary axes

Zhang, Yongxian

Assume a station-rank-38 Conway candidate, without any missing-palette hypothesis. At each physical edge **there is at most one balanced component** of ordinary 016 axes. In particular two balanced octets on one edge are impossible. A single balanced octet, a twelve-component or a sixteen-component is not excluded by this proof. A second, local-to-global bound below prices the remaining exceptions.

## Which components can coexist?

Fix a physical edge ab. Orient the ordinary axes through it plus at a and minus at b, put d_v=(3I−A)e_v and L=d_a−d_b. We use the [through-edge kernel and six-set inversion](../2027-01-01-ordinary-six-through-unused-123/) and the [individual far-slot count](../2027-01-01-ordinary-far-slot-budget/). To recall:

* There are two private banks of twelve tips each, the neighbours of a or of b other than the opposite endpoint and the common triangle mate. They are cross-matched: each private tip of a has just one further common neighbour with b. These twelve matched pairs are the twelve slots. Each through axis uses three tips on each bank. An agreement beyond a,b forces the whole corresponding square, hence the matched tips. Two axes cannot share two slots. The remaining 72 stations outside the two closed neighbourhoods are called remote.
* Each through axis uses eight remote stations. Any two through axes meeting remotely have opposite signs there; no station can host three. Join the axes sharing a remote station. A balanced component has no singly occupied remote station. Its k members sum to (k/4)L, k is a multiple of four, and a balanced four is impossible. It uses 4k different remote sites. Components have disjoint remote footprints. Hence the only possible coexistence is 8+8.
* In a k-component each private tip occurs k/4 times, by the sum identity and uniform signs on each bank. In particular each tip is used at least twice. The same-shore square rule therefore makes each tip occurrence part of its slot. Every other through axis also uses three full slots: each of its tips is already occupied in this component.

## Two octets

First order the two putative components. In the first one every slot has two owners. Draw the eight axes as vertices, and each slot as the edge connecting its owners. This is a simple cubic graph, without a connectedness assumption. A second-octet axis chooses three slots which form a matching: two incident slots would give it two shared slots with a single first-octet axis. Each slot is chosen twice in the second octet, and two second-octet axes have at most one slot in common.

Write G for the actual signed Gram matrix. Within either octet its diagonal is 16 and **each off-diagonal row sum is 12**, since the octet sums to 2L and each axis has inner product 14 with L. A pair sharing a slot has product 4 or 2. A pair not sharing one has product −2, 0, 1 or 2. The −2 entries form a [matching](../2027-01-01-ordinary-near-edge-matching/). For four members of the first octet, the squared norm of their sum minus L is 8+2w, with w the sum of their six products. This neutral integral field is nonzero by the four-set exclusion, hence w≥3 by the minimum 14. For the second octet we need not use this last test. It suffices to allow at most [three light neighbours](../2027-01-01-ordinary-light-degree-three/) per axis, counting −2 pairs and product-two pairs with a shared slot. The latter test is not imposed on the first octet.

Between the octets the products have **no free choices**. They equal 4 for the six endpoints of the chosen matching and 2 for the other two: there is no remote overlap, and all private contacts agree. At every step a principal submatrix of G must have rank at most six over the field of seven elements and must have square determinant on its nonsingular quotient if that rank is six. This uses the [physical six-space with square determinant](../2026-12-24-rank38-six018-slot-determinant.md), not a rank bound on the real Gram. Pivot columns are a basis modulo the radical, so the same indices give an invertible principal minor of that rank.

## Finite verification

`python3 -IBu verify.py` requires Python 3's standard library and a C++17 compiler (`CXX`, default g++). It reads no stored candidate lists. All tests are integral, without a time or node cutoff.

1. Join each successive vertex to every subset of higher-numbered vertices meeting its remaining degree. This gives 19,355 labelled cubics. All 8! relabellings give six orbits and their complete stabilizers. On each representative assign the first octet's upper triangle in row order. At finished rows compare the known prefix with its images, stopping each comparison on the first undecided entry. Any rejected prefix has a strictly smaller relabelling. A partial row can gain at most four per remaining position, and lose at most two overall. The first-octet tests give 450,991 canonical tables before the finite Gram test and 33,563 after.
2. List all three-edge matchings and write their cross columns. Discard only a failed nine-axis Gram test here. Always take the first slot with fewer than two owners in the second octet and try every matching containing it. When both its owners are still missing take them in increasing matching-index order. This chooses only the order of previously unnamed axes, not a permutation of the first octet. Reject overfull slots and two shared slots. Assign all new products to earlier guests. If h slot-sharing partners are still due among t future partners, the missing signed sum lies between 2h−2 and 4h+2(t−h), with lower bound 2h once the negative partner has been used. Retain the row and modular Gram restrictions at each placement. **No complete second octet remains.** The verifier has 4,510,508 recursive product-assignment calls. A second pass with reversed slot order, without the three-light restriction, likewise left no second octet.

## A simultaneous price for the remaining components

Let b4 count ordinary heavy pairs (product of absolute value four), and B_e,B_n the ordinary near and far light pairs. Thus b4+B_e+B_n counts unordered ordinary pairs sharing a full square, once each. For each physical edge carrying a balanced component let k be its size and m the number of **other** through axes. Let β(x) be the minimum sum of binomial(t,2) in twelve nonnegative integer bins of total x (balanced bins). Then

    Σ_edges [ 5k(k−4)/8 + k m + β(3m) ] ≤ 4 (b4+B_e+B_n).

In particular **5 H8 + 15 H12 + 30 H16 ≤ b4+B_e+B_n**, where Hk counts the edges carrying such a component. These weights do not require excluding any 018 or 026.

To prove the simultaneous charge, work on each ordinary core separately. Of its 32 edges, sixteen lie in three core squares; call these eligible. Only eligible edges can host a balanced component on which this axis is present, even as an outsider, because all three of its slots must be full. The core has twenty squares. For a square Q let n(Q) be its number of eligible edges. Twelve squares have n=2, eight have n=3. At each eligible edge e let t(e) be the number of incident squares of type 3. Eight eligible edges have t=1, the other eight t=2. Give each incidence e in Q weight 4 if n(Q)=2 and 1+t(e) if n(Q)=3. On each eligible edge the three weights sum to 10. On each square the weights sum to 8. These small counts are checked directly on the [signed core](../2027-01-01-ordinary-light-degree-four/) by `python3 -IB weights.py`.

Each **ordered** pair sharing a square has eight units to spend, from the first member's weights on that square. For the physical edge in question charge every ordered pair on each of its slots by the indicated weight. A unit cannot be used on another physical edge. There are at most 16(b4+B_e+B_n) units in total.

* Within the component the charge is 10k(k/4−1), since each axis sees k/4−1 partners at each of its three slots.
* The m outsiders each pay 10k/4 to component members. In the reverse direction there are 3mk/4 contacts of weight at least two each.
* Among the outsiders the twelve slots contain 3m incidences, with at least β(3m) unordered pairs. Each pays at least four across the two directions.

Adding and dividing by four proves the displayed row. In the [six-set ledger](../2027-01-01-ordinary-six-through-unused-123/) the exceptional near invoices inside an eight-component form a matching on its eight members, so at most four exceptions occur on **any one edge**, and at most 4H8 globally. This is not an exclusion of all exceptions.

