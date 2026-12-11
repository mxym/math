# No 22-point nine-section in a locally 30-bounded 46-point binary Sidon set

## Statement and scope

Let H be a 46-point subset of F₂¹¹ with pairwise distinct sums of unordered pairs of distinct points. Suppose every affine ten-flat meets H in at most 30 points. Then every affine nine-flat meets H in at most 21 points.

This is a local restriction. It is not a proof that a 78-point binary Sidon set cannot exist. One immediate conditional application to an ambient subset S of F₂¹² with |S|=77 or 78 and ten-cap 30 is explained at the end.

## Reduction to four actual parallel layers

An affine nine-flat containing t points has three other parallel nine-flats inside the eleven-space. Each companion joins it in a ten-flat and therefore has at most 30−t points. Thus 46≤t+3(30−t), or t≤22. If equality is attained, the four actual layers have sizes 22,8,8,8. Write their coordinates as C,R,Q,B at quotient labels 00,10,01,11. Apply a fixed certified affine representative for C; the map extends by two more basis elements.

The archive pinned below gives all 127 affine classes of 22-point sets in dimension nine. Evaluate all 511 nonprincipal Walsh characters of each. Their largest eight-section sizes are exactly 18 for indices 0–2, 17 for indices 3–43, and 16 for indices 44–126 (zero-based, preserving archive order). The three blocks are checked by separate exact enumerations. No polar rank or XOR assumption is used.

## Ordinary four-layer search

A single translated eight-set is admissible only if it is itself Sidon, its pair differences avoid ΔC, and all genuine nine-cuts of its union with C have size at most 22. For each character v≠0 of the nine-dimensional base, the latter is |W_C(v)|+|W_R(v)|≤14. The two possible signs on the extra coordinate of the ten-flat are the reason both inequalities are required. One may use this necessary condition for each of R,Q,B.

Every internal eight-set has a unique least pair difference: translate one endpoint to zero, then use the lexicographically smaller of the two rooted coordinate lists. Any other rooting has a larger positive smallest second coordinate. The least pair search enumerates all remainder cliques by disjoint pair differences, deletes prospective fourth points as triples are formed, and uses a proper greedy coloring only as a clique upper bound. If k of the eight positions are chosen, the signed contribution of the remaining (8−k) positions is bounded by their count, so the bitwise partial Walsh filter is a necessary condition, not a floating-point heuristic.

Normalize R and Q independently by a quotient-linear shear at independent labels 10/01. The fourth bank then receives the induced translation. A simultaneous affine stabilizer of C acts by a linear map on normalized directions, plus a removable translation. Choose the smallest available normalized R among transformations and permutations of the three nonzero quotient labels. This R must be an orbit leader; the actual Q has strictly greater normalized index, since equal normalized lists would repeat an internal pair difference. Partial use of stabilizer generators is safe because each used coordinate map is explicitly checked and missing maps would only cause extra owners.

For each (R,Q) with internally disjoint pair supports, the exact hole for each B point is the complement of C+R+Q. All within-layer difference sets must be disjoint from one another. These two tests cover the possible patterns of a forbidden zero-sum using four distinct points: all from one quotient label, two from each of two labels, or one from each of all four labels. The native code uses the inverted pair-difference incidence, intersects the real hole, and greedily colors both the weaker and complete available-pair graphs before exact final search. For a hole of size n with n_- negative positions at a character v, a legal 8-subset has between max(0,8−(n−n_-)) and min(8,n_-) negative points. Intersect that integer contribution interval with the sign constraints imposed by the four quotient characters. Disjoint intervals reject necessarily. When a leaf remains, evaluate the signed cap at every required nonzero character. There is no numerical tolerance.

## A17 enhancement for indices 3–43

Select an actual 17-point eight-cut of C. Its seven parallel eight-banks inside H have sizes n_x≤5 and sum 29, because a pair with the designated bank is a nine-flat. In the true quotient F₂³ set d(x)=5−n_x for x≠0, so Σd=6. For each nonzero dual u, the actual ten-cut through the selected 17 has deficit e(u)=Σ_{x≠0, u·x=0}d(x)−2≥0. Each quotient point occurs in three such planes, giving Σe=4. The exact incidence inverse is 2d(x)=Σ_{u≠0,u·x=0}e(u). Hence the multiset of four nonzero u repeated by e(u) has XOR zero, by evaluating against every x. It is four equal, two equal pairs, or four distinct forming a plane not through zero. Inverting gives the width multisets 3³5⁴, 3·4⁴5², or 4⁶5.

Pair the six actual companion eight-banks of C by the real offset of the width-5 bank contained in C. The three 8-banks R,Q,B split across the original cut normal as either three (3,5) pairs, one (3,5) and two (4,4), or three (4,4). Equivalently their absolute Walsh values are in {0,2}, with the number of 2s equal to 0,1,3, never 2. This argument applies simultaneously to every genuine 17-cut of C. Enforcing all such tests preserves the unordered owner reduction; none designates a special R. The rest of the search is the same exact ordinary enumeration. The row counter distinguishes the A17 filter from the ordinary Fourier-hole filter.

## A18 branch, indices 0–2

For each of the first three pinned representatives, the actual 18-cut is at normal 256 and its coordinates are the same 18-point set
`[0,1,2,4,8,15,16,32,51,64,85,106,128,150,172,216,225,255]`.
The actual other half is respectively `256+[0,41,196,250]`, `256+[0,52,194,250]`, `256+[0,29,206,250]`. All seven exterior eight-banks of H have width exactly 4, because each is at most 4 and they sum 28. Thus it suffices to enumerate an anchored width-four frame in F₂⁸ × F₂³, without any outer ambient assumption.

An admissible four-bank is a tetrahedron, not an affine plane. Its six pairs determine the translation type: the unique missing nonzero vector of its 3-dimensional span is its XOR. Keep the minimum rooted tetrahedron. There are 1,938 types relative to the 18-anchor. Exact affine basis-image enumeration gives 2,448 automorphisms of the 18-anchor. For the three displayed opposite tetrahedra the stabilizer orders are 4, 2, 24, and the respective orbits have 612, 1,224, 102 members. The input coordinates are checked by the affine group replay, not merged by spectra.

Keep the displayed 18-bank and its first tetrahedron U at labels 0 and 1. Normalize labels 2 and 4 independently by shear. Their paired labels 3 and 5 then hold translated tetrahedra. Orient each pair by increasing distinct internal-support ID; choose the least first edge obtainable among those two pairs under the actual stabilizer of U and allowed relabelings. This first edge is an orbit leader and its mate has larger ID (the same internal support cannot repeat). An edge with tetrahedra P and Q at adjacent labels and physical offset t for Q is considered precisely when its differences are disjoint, t avoids the real forbidden sum C+U+P+Q according to the normalized coordinates, and the true 30-point ten-flat cap is respected. The actual endpoint of each affine-group action is checked against an existing edge.

For two allowed physical edges (P,Q),(W,Z) at 2,3,4,5, the ordinary cross-plane constraints rule out repeated sums at matching opposite label sums. The individual holes for labels 6 and 7 omit respectively
```
H6 excluded: C+P+W, C+Q+Z, U+P+Z, U+Q+W
H7 excluded: C+P+Z, C+Q+W, U+P+W, U+Q+Z
```
where each displayed sum denotes the full set of sums. Choose a four-set X in the first hole with legal internal differences. The other four-set Y must also avoid X+(C+U), X+(P+Q), X+(W+Z) and all old or X internal differences. This is sufficient to cover every mixed four-label relation and forbids every repeated internal difference. The executable additionally checks any complete output directly. Across 21,258, 33,355 and 3,166 first-edge leaders there were zero complete raw candidates. Two independently phrased hole conditions were positively checked on 12 projected Sidon graphs of x³ over F₂⁵, each with eight groups of four (6,144 single and 221,952 paired insertion windows). The positive control is for the guards, not a 46-point witness.

## Finite verdict and ambient corollary

All 127 fixed source rows are exhausted by the 3 tight A18 rows, 41 A17 rows and 83 ordinary rows. The native full owner intervals have zero legal completions. Thus no genuine 22-point nine-flat in H exists.

If S has 77 or 78 points in F₂¹² and every ten-flat contains at most 30 points, then every nine-flat has at most 22 (apply the same pairing bound to seven companions). A real 22-cut in S78 has all seven parallel companions of size 8. In S77 exactly one has size 7 and all others size 8. In the three-dimensional quotient choose any two-plane through zero avoiding that one deficient nonzero point, if there is one; its inverse image gives a real 46-point H containing the cut. It inherits the ten-cap. The local theorem therefore gives max nine-section ≤21 in either size under the stated ambient cap. This corollary neither excludes the two ambient sizes nor uses an assumed bound of 77.
