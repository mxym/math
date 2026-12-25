# Every cheap square has at most one cube, giving an inventory-free convex short-pair price

Zhang, Yongxian

At any Seidel rank, with all genuine colors allowed, fix any selected family of genuine 337s at a common nonadjacent positive pair, or sum over such subfamilies in different positive fibers. Let B be the selected population, C the number of distinct unordered selected pairs of radius 7 or 8 (cheap), E16 the selected unordered pairs of radius 16, and N all selected unordered pairs of radius at most 18 (short). Set d(v) to the actual number of selected cheap neighbors. Unlike the separate radius-24 body-diagonal uniqueness theorem, **this does not use the exclusion of 016 absolute product five**, and the selected family need not contain the unobserved corners of a cube.

For d≥0 integers put ψ(d)=ceil(3d²/4)−1[d=3], and interpolate linearly between successive integers. For B>0,
~~~
 2N ≥ Σ_v ψ(d(v)) ≥ B ψ(2C/B),
 2(N−C)+(2/3)E16 ≥ Σ_v [d(v)(d(v)−1)−floor(d(v)²/4)],
 3C² ≤ 2BN+(B/2)E16.
~~~
When C≤B or C≥2B the clean quadratic **3C²≤2BN** holds with no E16. In the interval B≤C≤3B/2 the pure count gives 2N≥6C−3B, and at 3B/2≤C≤2B it gives 2N≥12C−12B. These conditions constrain the number of all genuine short pairs, not simply how many two-step walks occur. A single cube with just its eight corners has B=8,C=12,N=24,E16=12 in this model: its four body diagonals are long. The example describes the local count if such a cube exists, not a graph construction.

## A physical square admits at most one extension

At a source v, build J(v) on its d(v) distinct cheap directions, with adjacency when their actual supports are disjoint. Every triple of mutually disjoint switches extends in the **full** positive fiber to an actual cube: all sums of subsets retain binary entries away from the fixed roots. Such a triangle must consist of three eight-switches. Two different Fano lines cannot be disjoint; and if a Fano and two disjoint eights all commuted, the Fano could be used on both sides of a width-sixteen edge, contrary to the [physical Fano rectangle-width bound of thirteen](../2026-12-21-337-fano-rectangle-width.md). The [complete Sidon/square argument](https://github.com/mxym/math/commit/68c894405e364862f64083233f6c5e1167f6a1a1) gives the same conclusion for arbitrary colors.

If the edge f,g of J(v) could be in two triangles, let h,k be the other axes, both eights and distinct. Orient all four from v. The actual fields v+h and v+f+g+k in the two complete cubes have half squared distance **32−h·k**: f,g are disjoint from each other and both h,k, so the only cross term is the displayed one. The distinct true 016s h,k have ordinary product at most six: seven and all greater than eight are already forbidden by [the rank-free 016 overlap theorem](../../unpublished-neighbor-sieve/norm16-packing.md#a-bound-on-the-overlap-of-two-norm-sixteen-vectors), and [product eight is excluded](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89). Thus the two genuine sources would be at radius at least 26, impossible: for every pair x,y at radius r with the fixed physical positive pair P, the charge-four field x+y−(3I−A)1_P has square 94−2r, at least its absolute integer coordinate sum 44. This proves each edge of J(v) is in at most one triangle, and equivalently that each actual cheap square is in at most one 3-cube. All needed extra cube corners exist in the full fiber even if the selected family omits them. No claim is made that cubes cannot meet along one edge or vertex.

## Sharp elementary edge bound and actual payments

For a d-vertex graph with each edge in at most one triangle, e≤floor(d²/4), with just the exception that a full triangle at d=3 has three instead of two edges. Without triangles use Mantel: for every edge the endpoint degrees sum to at most d; summing edges and applying Cauchy gives 4e²/d≤de. If a triangle is present, each outside vertex sees at most one of its three vertices. Removing the triangle removes at most d edges. For d=3,4,5,6 the resulting maxima are bounded by 3,4,6,9 directly (the empty/one/two/three-site remainders have at most 0/0/1/3 edges). For d≥7 induction uses d+floor((d−3)²/4)≤floor(d²/4). No unproved extremal graph assumption enters.

Let u be the number of vertices v for which d(v)=3 and J(v) is a triangle. Nonreturning cheap two-step walks have noncheap short endpoints; the [physical binary Sidon result](https://github.com/mxym/math/commit/68c894405e364862f64083233f6c5e1167f6a1a1) says at most two middles per real pair, with two possible only on commuting disjoint axes. Consequently even for the selected family
~~~
 2(N−C) ≥ Σ_v [d(v)(d(v)−1)−e(J(v))].
~~~
An upper estimate for e(J(v)) over all links is Σ floor(d²/4)+u. Also **3Σ triangles(J(v))≤2E16**, hence 3u≤2E16. Indeed each triangle costs three different radius-sixteen pairs among its three outer selected neighbors. Each such pair has at most two actual middles, and at each middle the two known switches can be in at most one triangle, by the new square lemma. This counts actual pairs inside the selection, even if its other cube corners are outside. In the complete fiber the equivalent whole-graph statement is 12 times the number of cubes ≤E16 (six faces per cube, two diagonals per face, all faces used at most once). Substitution proves the second displayed inequality.

For the pure estimate bound each e(J(v)) by floor(d²/4)+1[d=3], then use Σd=2C. Thus 2N≥Σψ(d). The sequence has integer values 0,1,3,6,12,19,27,37 at d=0 through 7. It is discretely convex there and everywhere afterwards by its ceiling-quadratic formula, so the minimum at fixed degree sum is the balanced integer histogram, giving the claimed interpolation. If 2C/B≤2 or ≥4, both outer integer values in the corresponding interpolation interval obey ψ(d)≥3d²/4, giving the clean quadratic. Convexity works equally across all fibers directly. To retain the E16 price, the ordinary d²/4 bound for e fails by only 3/4 at each of the u true three-clique links. Hence 2N≥(3/4)Σd²−(3/4)u≥3C²/B−E16/2. For B=0 use zero counts. These are pure necessary conditions, not a proof that any nonempty graph realizes the given stocks or a proof of overall nonexistence.

Run `python3 -IB verify.py` to reproduce the small sharp edge bounds and the integer arithmetic; the scope and geometric arguments are given above.
