# The same heavy square at both tips: no 24-field station, no-228 D≤142

Zhang, Yongxian. Under the rank-38 fourth entry with true 125 and **without 228 or 230**, no physical station p lies on 24 ordinary 016s. With the [previous k≤24](https://github.com/mxym/math/commit/ca5dc6200864ae45ff6dbda867d7b448ee1eddf1), this gives **k≤23 and D≤142**. It excludes six further integer levels 143 through 148; this is not an exclusion of the entire support.

## The multicolored graph at one station

Suppose k=24, orient every through-field positively at p, and let h of its 14 neighbors be active. The 14 neighbors are seven disjoint matched pairs. No triple of negative tips can occur in two of the fields (no three agreements in one sign cell). Each field uses four tips, so 4k≤binom(h,3), implying h≥10. The number j of fully active matched pairs ranges from h−7 to floor(h/2). The physical opposite vertex of a square through p is equivalent to its two nonmate tips. We call a tip pair a **full edge of color s** if s fields use that square, 1≤s≤5 (the five-source bound); draw a **color-0 edge** if the pair is the unique singleton tip pair of some field through p. This is one simple graph on the h active tips, disjoint from their link mates. Indeed by the [square-only four-product theorem](https://github.com/mxym/math/commit/1e813dcd2bd4c5ca5d7f6944e7f0b9f66c20cade), a singleton same-shore pair cannot be used by any other field on this support. In particular, positive-singleton diagonals at p are also exclusive among the 84 physical nonneighbors.

For the physical edge pu of an active tip u, let r be the number of through-fields, x the number of them with just two square labels at pu; the other r−x have three. In each field its four tips naturally split into the two **outer** tips (the endpoints of its singleton pair) and the two **inner** tips. Each outer tip forms full pairs with the two inner ones; an inner tip forms three full pairs. Thus x counts outer uses of u, r−x counts inner uses. Let m be the number of distinct full neighbors of u in the colored graph, and q_t(u) the number with color ≥t, t=1,…,5; q_1=m. Its color-0 degree is exactly x. The number of full physical squares at p is sum m/2, whereas sum r=4k and sum x=2k.

The checker recreates the necessary one-edge states of [the preceding rooted inventory](https://github.com/mxym/math/commit/c887f31f9af47fb7090a65af642524c1bfe93e7e), now restricting to genuinely free bins (x+m≤number of active nonmate partners rather than allowing payments), r≤17, and retaining the full chain q_2,…,q_5. Given a multiplicity list, its sum is 3r−x; if two used labels co-occur they do so in at most one through-field. In the checker P is the maximal number of incidences supported by 3-label lines, W the corresponding label-deficit budget as in the cited census. No necessary fields are removed by presuming sufficiency of a local relaxation.

## Two edge and blank budgets

There are at most binom(h,2)−j available unordered active tip pairs, hence
```
sum m ≤ 2(binom(h,2)−j−k).
```
Among all 84 nonmate pairs of the 14 tips (i.e. all nonneighbors q of p), the m-sum/2 distinct full diagonals and 2k positive-singleton diagonals are pairwise disjoint. The pair of tips for a positive-singleton diagonal contains one actual active cap u, and one partner not on the field. Write eta=1 if the mate of u is active, else 0. There are 14−h−(1−eta) inactive, nonmate possible partners w for u. None of the pairs {u,w} can be full, and at most x of them can receive a positive-singleton diagonal: each such field with cap u is one of the x outer uses of u. Thus at least the positive part of their difference is unoccupied; these pairs have a unique active endpoint. All binom(14−h,2)−(7−h+j) nonmate pairs of two inactive tips are also unoccupied. Consequently
```
sum_u [m+2 max(0,14−h−(1−eta)−x)] ≤
    2(84−2k−binom(14−h,2)+(7−h+j)).
```

## Both endpoints see the same square multiplicity

For each t=2,3,4,5, the tips carrying a full edge of color ≥t form a set of size h_t. It is either empty or has at least two elements, and these sets are nested. At any tip with q_t>0 one has q_t≤h_t−1: its actual partners must all belong to the same set. If the tip's mate is also in that set, subtract another 1. This does not identify distinct squares by number: every edge at both ends is the **same pair of physical tips with the same color**.

The integer verifier exhausts all (h,j) and all h_t in the order 4,3,5,2, with no assumption on their sizes beyond nesting and the nonexistence of a simple edge graph with exactly one nonisolated vertex. At each node its variables count allowed directed tip profiles; it enforces h tips, 2j with eta=1, the r,x sums, exact active counts for the thresholds already chosen, and both budgets. It rejects a node only for a supplied integer separating price. At a final node assign each of the 14 tips its largest incident color a (inactive tips have color 0); enumerate every possible multiset of seven link-mate pairs of such colors. For each tip type a, mate type b, enforce the actual number of tips in that group and the sharper q_t≤h_t−1−[b≥t] whenever the tip carries this threshold. For each unordered pair of positive types a,b and color t=0,…,min(a,b), count actual edges of that color between those groups. Their total cannot exceed the number of distinct type-a/b tip pairs minus any link mates. Each such edge contributes one to the color-t degree at each end, twice within the same type. The model includes the color-0 edges and the precise degree q_t−q_(t+1) of every positive color. All constraints are necessary for one actual graph.

At the last step, demand at least one tip different from these two types:
```
small: r=6,  x=6, m=4; all four full neighbors have color 3.
large: r=10, x=2, m=8; four full neighbors have color 3, four color 4.
```
Every possibility with such an extra tip fails. The exact stage totals are 9,51,45,39,43,40 systems; the internal nodes retained are 4,7,5,8,3. All 40 possible mate-multiset systems arising at the last level with the extra-tip demand are infeasible. The **200** integer receipts test every source column for nonnegative price and the real right side for a strictly negative value, including every inequality slack. Numeric feasibility is not an exclusion. Cases not rejected at an internal node are explicitly continued. The model's fractional variables merely relax integer counts.

## Twelve different triangles in an eight-triangle graph

If only the two listed types occur, sum r=96 and sum x=48 force exactly six of each. A small tip is always outer, so a pair of small tips can never be full: in a field the two outer tips form its singleton. Thus every full edge at a small tip runs to a large one and has color 3. The 6·4 color-3 degree units at small tips use **all** 6·4 at large tips. It follows that the graph of full pairs between the large tips is 4-regular on six vertices, all edges color 4; it is K6 minus a perfect matching, with exactly eight triangles.

Only large tips can be inner. For each occurrence of a large outer tip use the unordered triple consisting of this tip and its field's two inner tips. All three are large and all three pairs are full, so each is a triangle in the preceding eight-triangle graph. A fixed field with two large outer tips gives different triples, and different fields cannot use the same three negative tips. The six large tips have two outer uses each: twelve **different** triangles would be required. This contradiction completes the proof.

Check with `python3 -IB verify.py receipts.b64`; Python's standard library suffices. Optional `--make` requires SciPy and only generates prices; it cannot bypass their exact verification. The global double count 16D=sum_p k_p≤99·23 gives D≤142.