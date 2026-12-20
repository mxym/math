# Two separated six-grid roots: both corner coordinates must flip

Research progress, 2026-12-20. Zhang, Yongxian.

Assume the two high triangles R and S are not parallel in a shared grid. Use the [23-site/deep-36 geometry](../2026-12-20-two-separated-roots-deep36.md) and the [four-corner translation restriction](../2026-12-20-two-separated-corner-translations/README.md). The map between the four corners of their two adjacent transverse grids must now flip both coordinates. This rules out an entire unpaired geometric situation for each of the other three labelled translations, but not the separated double-root branch itself. The exceptional double flip passes the nonnegative real edge relaxation; this is not an integer or graph completion.

## The extra equations

Let H be the induced 31-point chart (23 core points plus the eight labelled common wing points); D denotes its adjacency matrix. The remaining 68 vertices each have an exact contact word w in H. The preceding chart lists all permitted words and linear occupancy requirements M x = b. Each word belongs to a role with capacity one. For a single this is its unique center or mate address in its side and prism. A doubly anchored deep vertex is identified by the two common wing points in its word; a singly anchored deep vertex by that anchor and whether it meets an a-tip on slice 1; an anchor-free deep vertex by its corner on slice 0. The previous proof established that each of these roles occurs at most once. Thus the two ends of any edge have distinct words and distinct roles.

Use nonnegative variables e_uv = e_vu for each possible edge between words u,v and nonnegative x_w for each word. Count common neighbors of a physical vertex of word w and each a in H. After summing over vertices of that word the exact equation is

    sum_{v containing a} e_wv = [2 - 1_{a in w} - sum_{j in w} D_ja] x_w .

The bracket, denoted c(w,a), is nonnegative. Even relaxation over the nonnegative reals yields the exclusion after the following zero rules.

* An admissible edge must satisfy |u intersect v| <= 1 and cannot put a common anchor j of v in a row with c(u,j)=0, or the reverse.
* Two single vertices on the same side are adjacent only within the same actual prism and then only on the same face or across the vertical matching. The noncentral mate with tip value r=1,2 is on face 2-r in the convention in which the center with common wing point whose corresponding tip is r is on face r-1.
* A deep vertex whose known anchors already project into prism P cannot be adjacent to another vertex in P: the nine-point grid of its high root and P has exactly one projection from any point outside that grid.
* Opposite single prisms from distinct diagonal families are left unrestricted. Prisms from the same diagonal family meet in one of the known common wing points I. For any potential edge across these two prisms, neither endpoint may already project to that I. This leaves the opposite center in each prism: mates each contact both I, whereas centers contact one.
* A deep–deep edge can have no known common anchor other than one of the 13 shared wing sites or one of the four slice-2 tips. Indeed, a deep–deep edge with a known cap in an R-exclusive or S-exclusive region is among the disjoint perfect-matching edges of the deep36 chart. Of the 31 sites only the corresponding two third-slice tips from each side belong to those classes; the slice-0/1 far corners do not cap any deep–deep edge. Other shared caps were counted explicitly there. In particular, no single-side triangle or deep triangle has been assumed here beyond the already proved contact rules.

## Symmetry is taken on the relaxation, not on the graph

Label nonzero tip coordinates by bits. For translation pi(i,j)=(i xor a,j xor b), independently flip the two axes on all slices, and independently exchange the two s-bits of I_{uv,s} in either diagonal family u xor v. These 16 label permutations preserve the chart, contact/role lists and equations; the generator also checks all images of its admissible edge pairs. Any actual solution has a nonnegative real average under the 16 labels. Thus it is necessary, though not claimed sufficient for integer extension, that the linear equations have a solution constant on word and unordered edge orbits. In the global rows add one coefficient per actual word. In a row (w,a) keep w a chosen representative and add one coefficient per permitted actual v; do not divide by orbit size. Number rows by (0,j) for the j-th sorted M,b row and (1,w,a) for the display above.

## Integer replay

Run the sibling two-separated-double-flip.py with Python 3, standard library only. Its two fixed integer linear combinations have all column coefficients nonnegative but negative right side:

| translation on the corners | raw candidate word-pair edges | orbit variables (words and edges) | integer right side |
|---|---:|---:|---:|
| identity | 34,656 | 2,936 | -32 |
| one-axis flip | 41,840 | 3,553 | -12 |

Axis transposition with exchange of high roots covers the other one-axis flip. The earlier elementary/parity certificates already excluded all nontranslations. The only remaining labelled matching is thus i -> i xor 3 in lexicographic two-bit coordinates. It is unchanged by the allowed coordinate changes. Both integers in the table are from the independent, reduced equation generator in the accompanying script; the discovery run also had a valid alternate identity witness with right side -48. No solver, stored primal matrix, or identity with a floating tolerance is used for this contradiction.