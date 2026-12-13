# A 118-cap in PG(6,3) must have a hyperplane with at least 47 points

Author: Zhang, Yongxian.

## Result and inputs

**Theorem.** Every 118-point cap X in PG(6,3) has a hyperplane of width at least 47. This eliminates the complementary range of widths, not all 118-point caps.

Here a cap has no three collinear points, width is the size of the intersection with X, and a solid is a projective three-space. Suppose to the contrary that all hyperplane widths are at most 46. We use the following results in mxym/math:

* 214d7cec3210e05c0e0932c12b3f656564011760 forces a nine-point solid J under the width limit. All solids have width ≤9 (9c7b21213266e25a8e82eb2ea91e4128d77532de).
* Every four-space through J has width ≤18 by 159e902e6994813f1d06b7287a688b1244bc9c62.
* By 0a927c2e57feb82efcb97355acb1e749f6379f56 (including b152b2a70f5cc4c29b11ef2f01eca21f2632c840 and its other stated inputs), every such J belongs to at least one width-44 section, no section containing J has width ≥45, and the marked width-44 sections are covered by sixteen.txt. We take this exact file, SHA-256 b0e9e8314cc7532705e4ea986d633d90c179333ee25debb7dd830dde055b4441. Its 16 rows are presentations, not asserted inequivalent.
* Use the solid coordinates and checked stabilizer from c9729be8fb1d93dea4840dcdbb4af959d56c1cf8, also used in 0a927c2e. No assumption is made on whether an arbitrary 43-section has a Hill parent.

We will show first that J belongs to at most one width-44 hyperplane. If there is a unique one, an incidence count provides an exact second panel of width 43 and six further banks, each of size eight. A separate complete search eliminates that alternative too.

## Quotient plane

Write V=F₃⁴ for the vector space of J. In the quotient plane PG(2,3) by J the 13 points y correspond to four-spaces, with widths 18−d_y. Each has 9−d_y points off J on that ray. Their sum off J is 109, so the d_y are nonnegative and sum to eight. Each line ℓ of the quotient gives a hyperplane of width 45−s_ℓ, with s_ℓ=Σ_{y∈ℓ}d_y. Therefore min s=1 and the lines with s=1 are precisely the width-44 panels on J. Each such panel has three rays of size nine and one ray of size eight.

Suppose first that there are two such panels. At the intersection ray their common bank Q has size 8 or 9. They contribute together 44+44−(9+|Q|)=79−|Q| points including J. The six unaccounted rays must therefore supply 39+|Q| points: **47 or 48**.

If there is exactly one such line, verify.py tests every one of the binomial(20,8)=125,970 multisets of eight quotient points, with multiplicities d_y. Exactly **468** have min s=1 attained just once. All have eight ones and five zeroes. On the unique line take the point y₀ with d=1, giving |Q|=8. The three other lines on it have s=2,4,4 in some order. The line with s=2 is our second panel, of width 43, with banks of sizes 9,9,8 off the axis; the two lines with s=4 each have the axis and three banks of size eight. In particular the remaining target is not just 48: it is **eight on each of six specified rays**. The quotient labels in this count do not impose any extra coordinate choices on the cap.

## Physical alignment on the shared axis

The nine points of J are (1,x,y,x²+y²) for x,y∈F₃. Use trit index 27w+9x+3y+r and the unsigned 81-bit mask order on label sets. A bank on a representative u records the labels v∈V of actual points v+u.

Each input lists banks a,b,c,d₀ on quotient representatives x,y,x+y,x−y, respectively (here x,y denote independent quotient vectors). For the intersection ray pick a representative d. The other three banks form the left triple A_i on e+i d, i=0,1,2. We use all four choices:

| d | e | Q | A₀,A₁,A₂ |
|---|---|---|---|
| x−y | x | d₀ | a,−c,b |
| x | y | a | b,c,−d₀ |
| y | x | b | a,c,d₀ |
| x+y | x | c | a,−d₀,−b |

For a second panel use g+i d and banks B_i; V,d,e,g give ambient coordinates. All changes on the axis must be shared. A projective map on this axis space preserving J can be normalized by its scalar to act by M on V and d↦d+t. Use every one of the 288 verified linear maps M of the nine-solid and choose a canonical Q by minimizing over them and translations. For fixed M it is enough to try translations putting one label at zero: choose the least among centered images, without claiming it minimizes over uncentered masks. It is invariant on every orbit. To obtain all maps to the chosen Q, try sending a fixed label to each of its eight or nine target labels, and check the entire image. The triple transforms as A_i↦MA_i+i t.

Fixing V and d pointwise, e↦±e+j d+u gives cyclic reindexing or index reversal with negation, and a common translation on the three banks. Minimize lexicographically over these choices with one label of the first bank at zero. Again this is the least among centered images, sufficient for orbit normalization. The analogous g freedom on the right is independent. No part of the right axis is independently reset. In particular the remaining two quotient lines on the axis may be interchanged, but the total requirement for two 44s and the equal per-ray requirement for 44 with 43 are invariant under this change.

For two 44-panels take the minimum left triple over maps to Q, and on the right **all** triples from all maps to that same Q, after the pointwise normalizations. The common map taking the left to its minimum merely selects some one of the allowed right options. The 16×4 input choices give 37 canonical axes, including 13 of size eight. There are 213 ordered pair tests, including self-pairs as needed. Python independently reconstructs all 213 from the input and compares the point sets with the native records.

## The six remaining pools and their conflicts

On e+g+k d the pool U_k excludes every A_i+B_j for i+j=k. On e−g+k d the pool Z_k excludes every A_i−B_j for i−j=k. Both follow from the cross-panel secants. Labels in different pools are distinct vertices. Use the following conflict edges, all arising from collinearity with a fixed cap point:

* Within a pool forbid differences in ±J.
* In two U pools or two Z pools, x at i and y at j conflict if y−x∈(j−i)Q.
* For x∈U_i and y∈Z_j forbid −x−y∈A_{−i−j} or y−x∈B_{j−i}.

All subscripts are modulo three. Indeed the sum or difference of the two vectors, normalized on the resulting ray, gives exactly the labels shown. Partition into cliques greedily: start from all unused candidates, then each time a vertex is added intersect the current part's options with its conflict neighborhood. Each part contributes at most one vertex. No claim of sharpness is made.

For two 44s the maximum part count among the 31 tests with |Q|=8 is 43, below 47; among the 182 tests with |Q|=9 it is 44, below 48. Thus only the unique-44 alternative remains.

## Enumerating all right panels in that alternative

The left panel now has |Q|=8, with three other banks of size nine. Keep Q and the minimized left triple as before. The right panel need not come from the 44 list. Instead, keeping this **exact Q**, enumerate its triple on g,g+d,g−d.

* Changes of g fixing the axis pointwise permit an arbitrary permutation of its three rays, with negation when needed. Choose sizes 9,9,8 in that order. Translate all three banks together to make B₀ a centered minimum. Enumerate every such B₀, not one per linear orbit. The original nine-bank generator from 0a927c2e enumerates 179,712 through-zero banks, keeping 17,250 after translation and the solid test: for each projective p on V and phase j the number of J points in ker p plus the number of bank labels evaluating to j is at most nine.
* Within any bank forbid differences in ±J and triples summing to zero. Start B₁ disjoint from B₀+Q and B₂ disjoint from B₀−Q. For each b selected in B₁ remove b+Q and −b−B₀ from the B₂ pool. These are necessary: B₂−B₁ cannot hit Q since (g−d)−(g+d)=d, and triples using all three banks cannot have sum zero.
* Insert labels in increasing order, forbidding pair conflicts and newly completed triples with earlier labels. Prune if insufficient cardinality or if the greedy conflict partition within a pool has fewer parts than the number needed. No further maximum-width filter or linear minimization is imposed on these triples. They are an overcover, not necessarily globally realizable.

For each completed triple with every corresponding left member, require all six raw pools to have size at least eight and at least eight individual clique parts. On survivors require at least 48 parts for the full conflict graph. The final 31 cases reach the following two tests.

1. The procedure exact checks existence of an eight-subset in each pool avoiding internal forbidden pairs and zero triples, by the same increasing-order recursion. All 31 pass separately, not jointly.
2. Tentatively fix one actual vertex x in a pool. Remove it and every neighbor from all six pools. Seven further vertices are now needed in its pool, eight in each other pool, and 47 in total. Apply the same individual and full clique bounds. These are upper bounds even if new triple restrictions involving x are ignored. If fewer than eight possible choices of x in any original pool survive these necessary tests, that pool cannot contribute eight points. All 31 fail already in U₀: 27 cases allow no choice and four allow just one.

| Stage | Count |
|---|---:|
| B₀,B₁ prefixes entering the B₂ recursion | 7,994,408 |
| Right triples | 3,398,980 |
| Pairs with the left list | 3,601,358 |
| All raw pool sizes ≥8 | 1,331,041 |
| All individual clique counts ≥8 | 5,929 |
| Full cover has ≥48 parts | 31 |
| All six isolated eight-subset searches pass | 31 |
| Still open after point fixing | 0 |

These checks rule out the sole remaining type of marked panel, a contradiction. Therefore the maximum hyperplane width is at least 47.

## Verification

Run from the extracted directory with Python 3, assertions enabled, and GNU C++17 with unsigned 128-bit integers and POPCNT:

    python3 -B -S verify.py
    python3 -B -S verify.py --full

The short command enumerates the quotient distributions, regenerates the marked input maps, verifies all 213 double-panel alignments and checks the stored physical controls. It reconstructs the points in seven coordinates, verifies actual caps, forms the six pools directly from secants, and checks the clique counts by direct collinearity with the fixed points. For every large-cover case it repeats the point-fixing tests by this independent method and verifies a one-point extension as a local positive control. It does not require the isolated-subset step to reject the 31. No recomputation of upstream classification archives is implicit.

The full command also recompiles j44test.cpp and compares complete native logs byte for byte. The original runs covered half-open axis intervals [0,1) and [1,13) on a single core. The double-panel tests appear in both logs and are counted once. MAP records source row, axis-map and option counts, axis and left minimum. PAIR and CHK give axis, left triple, right triple, six pools and cover count. CHK is printed for the first survivor of the separate capacity bounds in each nonempty axis and for every cover of size ≥48. ROW records index, Q, the first seven table counts and the maximum part count after the individual bounds (zero if none). A surviving right case would cause immediate OPEN and failure. The double-panel inequalities are checked by the separate seven-coordinate verifier on the complete list.
