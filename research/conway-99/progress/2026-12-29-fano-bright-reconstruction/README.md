# The graph on the seventy bright sites recovers the entire Fano-marked 99-graph

Zhang, Yongxian. Fix *any* true Fano axis in an SRG(99,14,1,2), and discard its two seven-point shores and its fifteen blind sites. The remaining unlabeled 70-vertex induced graph uniquely determines the omitted 29 sites and every missing adjacency, up to isomorphism and exchange of the Fano shores. The reconstruction uses only counts of walks of length two and four in the 70-vertex graph and two clique extractions. It needs no ranks or missing markers. It is not a claim that a compatible bright graph exists or that it does not exist.

## The integral projector

Use the [actual Fano bright-site notation](../2026-12-29-fano-bright-critical/README.md): B is the 9-regular bright graph's adjacency, P,Q each record its unique root on the two shores, R is the 7×7 cross-shore adjacency, N records its three blind neighbors. Thus P,Q,N have 7,7,15 rows. Let
~~~
 U=PᵀP+QᵀQ,   V=Pᵀ R Q+Qᵀ Rᵀ P,   E=U+NᵀN,
 M=B⁴−8B²−4B+3I−84J.
~~~
Then
~~~
 M=63I−21B−7NᵀN−9U−3V+12J.
~~~
M is 147 times a rank-16 orthogonal projection. The individual diagonal entries are 30 and 36 on a single and double cell respectively. These formulae give a real semidefinite test on *all* bright columns, not only on zero-margin cycles. In particular on an independent bright subset the term B vanishes in its principal submatrix.

Here is a direct integral derivation. Write Z for P,Q,N stacked vertically and C for adjacency on the two shores and blind sites. The block equations for the actual SRG give
~~~
 B²=12I−B+2J−E,    B Zᵀ=2J−Zᵀ−ZᵀC,
 ZZᵀ=12I−C+2J−C².
~~~
Z has column sum five, E has row sum 62, and Zᵀ C Z=V, Zᵀ C² Z=2U+4J, by RRᵀ=RᵀR=2I+2J. Squaring the first identity yields
~~~
 B⁴=156I−25B+112J−15NᵀN−17U−3V.
~~~
This proves the displayed expression for M.

For the spectrum, the fourteen root-incidence rows P,Q span dimension thirteen because all 49 cells occur. Their constants give eigenvalue nine. Centering within each of the two root families leaves twelve coordinates on which the mixed block equation gives −I minus the Fano cross matrix; its eigenvalues are −1+√2 and −1−√2, each six times. The blind rows centered by subtracting the constant 1/5 are orthogonal to all root rows, since each blind site sees two brights at each root. Their inner products are 12I−(4/5)J by NNᵀ=12I+2J, so they span a further fourteen dimensions, all of eigenvalue −1 by the mixed block equation. The 43-dimensional remaining space is the kernel of Z. It is invariant under B by the mixed block equation, and B²+B=12I there. Its eigenvalues are 3 and −4, respectively 27 and 16 times by trace zero on the 70 sites. The polynomial x⁴−8x²−4x+3=(x−3)(x+1)(x²+2x−1) is 147 at −4 and 5880=84·70 at 9. This proves the projector identity.

## Recover the 14 roots and 15 blind points

For distinct i,j of the bright graph, the integer nᵢⱼ=(NᵀN)ᵢⱼ lies in {0,1,2} by the original common-neighbor limit, so it is uniquely recovered as the representative 0,1,2 of −Mᵢⱼ (mod 3). On the diagonal nᵢᵢ=3. For i≠j their number of shared Fano roots is then exactly
~~~
 uᵢⱼ=2−Bᵢⱼ−(B²)ᵢⱼ−nᵢⱼ.
~~~
The pairs with uᵢⱼ=2 are the 21 double cells; the remaining 28 vertices represent single cells. Collapse each double pair. Two distinct resulting cells are adjacent in the 7×7 rook graph exactly when uᵢⱼ=1 for representatives. Its fourteen maximal 7-cliques are the rows and columns: three distinct mutually neighboring cells already lie on one line. Each cross pair indexes one cell, with single meaning adjacent roots and double meaning nonadjacent roots; same-shore roots do not neighbor. Root-bright edges are recovered from the two containing lines.

Now view each bright site as its three-element subset of the 15 blind sites. These are distinct triples (a repeated triple would supply three common neighbors), and every pair of blind sites occurs in exactly two triples. Join two bright sites when nᵢⱼ≥1. The 14-cliques of this new graph are **exactly the fifteen complete pencils** of triples through one blind site. Indeed any non-pencil intersecting family has maximum point degree at most six: to cover the triples through a point x by a triple avoiding x, each of its three points can share with x at most two triples. If the maximum degree is at most five, choose any member; the family has size at most 1+3(5−1)=13. If the maximum degree is six at x, delete x from its six triples. The six resulting distinct pairs form a simple graph of maximum degree two. Each triple avoiding x is an independent vertex cover of its six edges consisting of exactly three degree-two vertices: the degree-sum six is necessary and sufficient, and adjacent selected vertices would waste an incidence. The nontrivial components must be even paths (endpoints are not selected, forcing the unique alternating cover), or even cycles (two alternating covers per cycle). With only six edges and simple cycles of length at least four, at most one cycle can occur. There are at most two avoiding triples, hence at most eight triples in the whole family in this last case. Thus every 14-clique is a pencil, and conversely each blind point has fourteen bright neighbors. Blind-bright incidence is now known. All blind-blind and blind-root edges are absent, completing the recovery.

Conversely, this gives a finite recognition procedure for a proposed bright graph: perform the reconstruction, rejecting inconsistent numbers, cell/line incidences, or pencils; then test the reconstructed 99-site adjacency for degree 14 and the exact identity A²=12I−A+2J, and check the two reconstructed seven-shores form the signed Fano field. No arbitrary spectral candidate is asserted realizable merely because it passes some of the necessary tests.

## Two modular ranks of M

Over F7 stack the 70 columns d_ab=e_b−2Rᵀe_a for their cells. Modulo seven, M=−2(dᵢᵀdⱼ). These columns span the full six-dimensional sum-zero hyperplane (take fixed-a differences), which in characteristic seven contains its own one-dimensional radical span(1). Therefore rank₇ M=5. This is distinct from the rank r−32 of the 65-dimensional form in the preceding Fano paper.

Over F3, M=−NᵀN and rank₃ M=13. For a vector in the left kernel of N its 15 entries color the blind points by 0,1,2; all triples are monochromatic or trichromatic. If two colors occur, the twofold pair property forces all three. Each cross-color pair occurs twice in trichromatic triples, giving equal products of the three pairs of color-class sizes. The classes must be 5/5/5. But each pair within a five-point color class must occur in a monochromatic triple twice, impossible since 3 does not divide 2·binom(5,2). The only left-kernel vectors are constants. The image of N is therefore the fourteen-dimensional sum-zero hyperplane, whose radical is the constants since 15=0 mod 3. The Gram rank drops to thirteen.

Run `python3 -IB verify.py` (standard library). It checks the known core algebra and eigenvalue polynomial, the two modular Gram ranks with a simple twofold triple-system test, the rooted rook extraction, and the complete six-edge cover lemma. It does not supply an SRG or assume one for the finite checks.

