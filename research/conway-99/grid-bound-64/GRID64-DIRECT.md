# Replay guide: at most 64 induced rook grids

Use [the two-family count](pairs.md) after the earlier [66-grid bound](grid-66.md). This is an incremental proof, not a replay of the entire preceding work.

## Pinned public prerequisites

In `mxym/math`, paths relative to `research/conway-99/`:

* At `f3c75aaec08c6c1f43c3d064af69a3bad85809c6`, use [the local clean four-clique exclusion](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/unpublished-neighbor-sieve/grid-bound-12.md) under `unpublished-neighbor-sieve/`. The [ten-fiber exclusion](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/rook-array-exclusion/partial-k6-10.md) and [rectangle facts](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/rook-array-exclusion/bad-prisms.md#rectangles-of-good-prism-mates) use the sibling directory `rook-array-exclusion/`.
* [Base archive](https://github.com/mxym/math/tree/4be45914022af7ec9a9ad31e3bc66e0665ae4d09/research/conway-99/grid-bound-90) at `4be45914022af7ec9a9ad31e3bc66e0665ae4d09`: `grid-bound-90/conway99-grid90-plus.tar.gz`, in particular bowtie, disjoint triangles and saturated-axis restrictions.
* [Three additions](https://github.com/mxym/math/tree/90c12b533fd07b10e99a6eed1fcd008b43d963d9/research/conway-99/grid-bound-66) at `90c12b533fd07b10e99a6eed1fcd008b43d963d9`: extract `grid-bound-66/conway99-grid{69,67,66}-extra.tar.gz` in that order over the base to obtain the cited 69, 67, and 66 inputs, including the four-line, diagonal and single-agreement exclusions. Follow the archive's guide for the 66 bound; not all older numerical scores are needed.
* [Isolated rectangles](https://github.com/mxym/math/tree/08aa76b1bf8930a5745eb02af9cf49525ec1d5f9/research/conway-99/grid-isolated-rectangles) at `08aa76b1bf8930a5745eb02af9cf49525ec1d5f9`: `grid-isolated-rectangles/conway99-{rect8plus,tr8}.tar.gz`. Their files are included unchanged here for replay. The cited public guides give the original archive hashes.

## Dependency order and scope

1. [Parallel rectangles](isolated-rectangle.md), then [the stronger isolation](isolated-grid-cycle.md). These are included for replay even though the files are already public.
2. [One or two consecutive hinges](hinge-five.md), then [two separated and three hinges](hinge-rich.md). These give all nonzero cases required in [Section 4](pairs.md#4-different-starts) of the two-family expansion. Zero hinges are handled by the earlier ten-fiber result. There is **no** input on four or five hinges.
3. [Diamond plus disjoint edge](diamond-edge.md), then [the spanning tree](exclude-T.md), both as subgraphs. Their bounded preliminary test keeps unfinished cases. Their final intervals have no cutoff. No exclusion of a clean complete bipartite graph on two plus three vertices, or of a three-vertex path and two other independent edges, is used.
4. [Expansion and certificate](pairs.md) for 66 and 65. Both are necessary contrary cases by the old bound. Neither a separate bound of 65 nor a conclusion about graph existence is assumed.

Each enumeration has source, its own invocation, and exact terminal data. No absence of a positive result in a progress log was used as a zero count.

## What to run

Use a clean scratch directory containing the extracted files, with LF line endings and assertions enabled. Python 3.10 or later suffices for the integer certificate. The full finite tests also use NumPy for the rectangle generator and GNU C++17 supporting unsigned 128-bit integers. Choose one mode:

~~~sh
sh grid64-direct.sh cert   # hashes and both integer checks only
sh grid64-direct.sh bound  # all finite tests in this package and both integer checks
~~~

The latter can take substantial CPU time and writes binaries, generated data, outputs and logs. It stops on error or a different terminal receipt. The solver-free integer checks alone do not rerun the finite exclusions.

## Terminal index

The [first](hinge-five-run.txt) and [second](hinge-rich-run.txt) receipts split supported charts with complete covers from the two distinct reasons that covers fail. The first four mask pairs sum two disjoint half-open intervals each, without doubling the before-guard chart count. The aligned case uses the folded checker. Seven additional mask pairs have zero charts at initialization: $(5,0),(5,1),(5,4),(7,3),(11,1),(11,3),(11,9)$.

| Hinge | Flip | Charts | Supported | With covers | Covers | Cover nodes | No pivot | No star |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1,062 | 1,010 | 680 | 83,720 | 35,458,779 | 72,210 | 11,510 |
| 1 | 1 | 1,065 | 980 | 805 | 2,413,464 | 173,242,102 | 1,886,984 | 526,480 |
| 3 | 1 | 108 | 107 | 102 | 362,954 | 75,272,261 | 298,237 | 64,717 |
| 3 | 3 | 108 | 102 | 99 | 6,314,184 | 890,630,855 | 5,371,368 | 942,816 |
| 5 | 5 | 1,528 | 1,428 | 950 | 694,620 | 111,020,926 | 587,362 | 107,258 |
| 7 | 7 | 48 | 48 | 48 | 1,458,589 | 777,332,476 | 1,276,408 | 182,181 |
| 11 | 11 | 448 | 448 | 423 | 1,342,942 | 653,730,578 | 1,223,707 | 119,235 |
| 11 | 0 (aligned) | 3,456 | 3,456 | 2,744 | 952,376 | 46,616,927 | 545,953 | 406,423 |

For [the tree](exclude-T-run.txt), the two final lines each start with 3,778,992 matching trials, 3,056,261 canonical charts and 3,056,261 charts before the interval guard. The remaining entries are interval-specific:

| One-based interval | Supported | Charts with covers | Covers | Outside calls | Pivot failures | Star failures | Row calls | Max pivot list | Cover nodes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $[1,5001)$ | 1,031 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1,009,086 |
| $[5001,3056262)$ | 307,878 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,666,149,622 |

