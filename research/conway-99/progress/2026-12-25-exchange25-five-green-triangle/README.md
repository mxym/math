# A five-pair exchange-25 support has a pentagon of 016 links at every rank

Zhang, Yongxian

On any occupied unsigned 50-site exchange-25 support U, assume five distinct positive pairs occur. At every rank, whether or not genuine 026 fields occur, their true-016 difference graph is a five-cycle. The complementary five links are genuine 018. Thus both sets of five different physical receipts are unavoidable on the chosen signing, even when some endpoint 337 is dirty. This is not an exclusion of the pentagon. If later one filters away selected 337s, the bound applies to the actual positive pairs retained on each fixed signing separately.

The [unrestricted six-pair exclusion](https://github.com/mxym/math/commit/8cb473f9d903db6552bee2bcf71eb5982504981a) and [Ramsey/Cartesian-product theorem](https://github.com/mxym/math/commit/b75034cf507e2a372fe411aca49d301b9ad67a56) give the starting point. All roots of the five positive pairs are disjoint and anticomplete; all nongreen differences are 018; the green graph is diamond-free, and there is no independent triple. Consequently, if A0,A1,A2 form a green triangle, the two other pairs D,E must be green to each other (otherwise their two nonneighbors and a common missed Ai would be independent), and each of D,E sees at most one of the triangle vertices in the green graph. The ten choices (j,k), -1<=j<=k<=2, encode their green neighbors in the triangle, with -1 meaning none. Equal choices for distinct root pairs are allowed. We exclude all ten without assuming that a green triangle is clean.

## A single exact height equality on an actual 016 edge

Let P,Q denote any anticomplete green pair of positive pairs on U, with stationary negative sets C_P,C_Q and F=C_P intersect C_Q of size four, as in the [physical station formula](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md). For v in C_P symmetric-difference C_Q let d denote the number of its neighbors among the four roots. Then

    |N(v) intersect F| = 2 + d − n_U(v)/2.

For instance take v in C_Q minus C_P. For the two 337 endpoints at P, the sum equation (A+4I)(b+b')=-12j at v gives n_U=12-2 deg_(C_P)(v), since v misses P and is stationary zero. In the signed 016 difference, v is a positive nonroot, with exactly four opposite-shore neighbors. The opposite shore is Q together with C_P minus F, so it has 4−d neighbors in C_P minus F and the displayed formula follows. The interchanged case is identical. This uses the genuine bipartite 016 geometry, not an estimate on generic charge-zero fields.

## Exhaustive physical covering test

Regenerate the **589** possible 26-site cores for the actual A triangle by the standard-library generator from the [three-cube certificate](https://github.com/mxym/math/commit/c46c2f98e5a165fd5e0aabcdfefc5efb8068610c), with its [rank-free local scope](https://github.com/mxym/math/commit/3732b0d0a9d39e817c2461ea78ab00ca00763ccc). No old equality prices or rooted-cleanliness exclusions are used. All four D,E roots must be outside this core and U. Use the exterior root-trace enumeration and pairwise physical requirements of the [unrestricted overlap test](https://github.com/mxym/math/commit/8cb473f9d903db6552bee2bcf71eb5982504981a): same signed hit-height on the three cubes, at most one hit on each sign of a cube, exactly two hits into every C_i, both directions of the 016/018 hat test, and ordinary degree and codegree capacities. For the two new roots of D let V_D be the union of their two traces, exactly C_D inside the A core. Define V_E similarly. D,E are green, so their known common set F0=V_D intersect V_E has at most four points; it contains no known D or E hat. Try all possible traces, including equal traces for distinct exterior roots, and retain all four-root selections satisfying the residual degree/codegree capacities of the A core. The numbers are 2,586,995 if neither D nor E has a green link to A; 407,100 for exactly one; 527 for both linked to the same Ai; and 2,473 for both linked to different Ai.

At each v in V_D symmetric-difference V_E its n_U is fixed by the A core, its d is fixed by the four actual traces, and it has a known f0=|N_A(v) intersect F0|. The displayed physical equality therefore requires

    f0 <= 2+d−n_U(v)/2 <= f0 + 4−|F0|.

**All 2,997,095 remaining selections violate this inequality at at least one site.** For an independent positive control, on each of the 589 cores and each of its three internally present green edges the checker recovers the exact number of neighbors in its fully known F at each of twelve nonroot signed sites: 21,204 exact equalities.

It follows that no five-pair family has a green triangle. Three pairwise 018 differences are also impossible by the usual actual angle-nine theorem. Each vertex has degree at most two in both colored graphs, so both are five-cycles. Distinct differences at this support are distinct unoriented lines, since the four nonzero roots of a difference identify the two pairs. In the [same-survivor-set global price](https://github.com/mxym/math/commit/36755d6a3dd4b381ba9e309b3aede118e56c480a) one may now use T+2n5<=κN016, T+2n5<=9N018+4D026, and 5n5<=9N018 at every rank, with n6=0. These are joint necessary prices, not evidence that T>0. Run `python3 -B verify.py` with a C++17 compiler; no external solver, precomputed accepted graph, or network connection is used.
