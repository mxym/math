# A two-edge 026 paying a single-dark receipt has a path on exactly one shore

Zhang, Yongxian

Consider a physical ordinary 016 f through the edge of a centered 121 direction w at absolute product one, with precisely one occupied dark. As in the [unrestricted single-dark edge theorem](../2026-12-29-single121-one-dark-026-edge-price), normalize f(p)=1, f(q)=−1, w·f=1 and let the sole occupied dark x have f(x)=w(x)=−1. Write a=(d_p−d_q)/2. The neutral partner F=a+w−f is genuine 026 and the charged partner D=a−w−f−d_x is genuine 125. Suppose F has two internal edges on each of its two 13-site shores.

**Then the F-positive shore induces a p-centered three-vertex path and isolates; the F-negative shore induces two disjoint edges and isolates.** The two negative edges are (i) from q to a negative-sign q-wing tip in the original ordinary nucleus and (ii) from a generic site of that nucleus to one of the two newly named negative darks other than x. Thus any actual two-edge 026 whose *both* shores contain a path pays **zero** such single-dark receipts. There is no rank, absence, or second-center assumption.

This sharpens the two-edge, two-wedge row of the [all-center joint tariffs](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705) to (I₀,I₁,I₂)≤(2,0,0). A one-wedge e=2 axis still has the upper options (0,2,0) or (2,1,0); the necessary test here does not assert existence of either.

## Exhaustive local argument

Begin with all eight ordinary nuclei / centered assignments normalized as above. The source and mask enumeration of the cited single-dark theorem names the two additional positive-sign p-tips missing x and the positive dark opposite x. The whole seven-point minority of D is now in this 19-point table. For a receipt at a two-edge F the preceding edge theorem already gives exactly one D-minority edge incident to q. Keep only tables meeting this condition and with at most two *already observed* edges in either F shore. There are 29: 8,13,4,4 on charts 0,2,5,7 respectively. This calculation is not restricted to a list of previously unresolved candidates.

Next adjoin the four remaining darks as in the [published 23-site generator](../2026-12-29-single121-one-dark-026-edge-price/classify23.py). They complete the actual alternating C6; every assignment consistent with the ordinary 113 possible outside masks, the actual centered-role degree counts, the charged field and physical codegrees is retained. Again discard only tables with more than two *known* edges on a shore. There are 91,504,103,103 surviving tables in the same four charts: 801 in all. The two observed positive edges in each are precisely from p to its two occupied positive-sign p-tips. The two observed negative edges have the four different endpoint types stated above. Both shores have used their entire two-edge budget; no later station can join either induced shore graph by an additional own-shore edge.

As a secondary physical consequence, the two positive leaves have their two actual common neighbors already in the original ordinary nucleus: p and an F-negative ordinary-positive station. In particular different single-dark receipts at the same normalized F-positive center p agree on this ordinary square. This observation is not a claim of receipt uniqueness at p.

Run `python3 -IB check.py` from this directory in a checkout containing the three linked sibling packages (Python standard library, temporary directory, no LP solver). Optional `--base`, `--cores` and `--native` select their files if moved. It regenerates all initial data, replays every accepted labeling, explicitly checks all four negative endpoints and both positive edges, and verifies the per-chart census.
