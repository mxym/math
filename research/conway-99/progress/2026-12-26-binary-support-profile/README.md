# A twelve-dimension profile for actual binary supports and a 23-live-site theorem on real seven-mode containers

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). For a k-dimensional even binary subcode of ker(A mod 2), let U be its actual joint support. The following are unconditional lower bounds on n=|U|, and conditional upper bounds on e(U), the number of edges inside U, if n equals the listed lower bound. They do not assert attainability.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| n at least | 8 | 12 | 14 | 17 | 19 | 21 | 22 | 23 | 25 | 26 | 28 | 29 |
| edges at that n at most | 0 | 0 | 0 | 0 | 0 | 29 | 22 | 19 | 36 | 13 | 93 | 71 |

**New real-container consequence.** In *every* 35-site set S supporting seven independent real whole-graph minus-four fields, the saturated mod-two reduction of any seven-dimensional rational subspace so supported has at least **23 live vertices**. This is a lower bound even in the presence of internal triangles; it improves the previous 22-site statement for one triangle-free sector. It does not resolve any whole graph rank.

### Packing actual dual footprints

For every vertex x, let F_x=N(x)∩U. This set represents a word in the dual of the code punctured to U; let B_j count its weight-j dual words and b_j count its actual neighborhoods of size j. At size two, a given footprint can be repeated by at most two vertices, since the two points have at most two common neighbors. At **every size j≥3 it can occur only once**: two distinct centers with that same footprint would themselves have at least three common neighbors. There is no singleton footprint, since all coordinates in U are live. Thus
```
b_2 ≤ 2B_2,    b_j ≤ B_j for 3≤j≤14.
Σ b_j=99,    Σ j b_j=14n,    Σ binom(j,2)b_j=n(n−1)−e(U).
```
The last equation counts unordered pairs of U-sites in actual neighborhoods: an edge has one center and a nonedge has two. Also Σ binom(j,3)b_j≤binom(n,3); no unordered triple can have two centers. The centered indicator of U at the least adjacency eigenvalue −4 gives e(U)≥ceil[n(n−22)/11]. These are necessary conditions for the actual graph, not random or independent footprint assumptions.

The distance is ≥8: each of the fourteen neighbors of a marked site of a nonzero codeword must see another marked site, and each other site can supply at most two of these neighbors. Writing a_w for nonzero primal word counts (even w≥8), we have Σa_w=2^k−1, Σw a_w=2^{k−1}n. From the usual character sum, 2^k B_j=binom(n,j)+Σ K_j(w)a_w with K_j(w) the x^j coefficient in (1−x)^w(1+x)^{n−w}. This proves all the rational linear rows of the checker. At an endpoint where n−2 is smaller than the established bound in dimension k−1, impose B_2=0: equal nonzero coordinate evaluations would leave their common codimension-one kernel confined to n−2 sites.

The code distance gives the Griesmer starting length Σ_{i<k}ceil(8/2^i): puncture on a minimum word, replace any other word by the lighter translate on that support and induct; the residual distance is ≥ceil(d/2). Shortening on one live evaluation also gives the preceding support bound plus one. The exact verifier traverses every length not already excluded by those two facts. It checks 18 sparse rational inequalities (six infeasibility certificates and twelve endpoint edge caps), **directly coefficient by coefficient**, using only the standard library. If e(U)≤2 then e(U)=0 since induced degrees cannot equal one and any nonempty simple graph of positive minimum degree at least two away from its isolates has at least three edges.

### Transferring the profile to seven real modes

For a rational real-field subspace, intersect with the integer lattice. Its saturation implies that reduction modulo two preserves dimension: if all coefficients of a vector are even, its half is again in the same lattice. Every column still lies in ker(A mod 2) and is even since the real fields have coordinate sum zero. If only a real dimension is specified, the complete supported eigenspace is the kernel of rational equations, so a rational seven-subspace exists.

For any R⊆S, let e(S),T(S) be the induced edge/triangle counts and d_v the induced degrees. The full neighbors of any v form seven disjoint edges, whence d_v≤7+t_v where t_v counts the induced triangles through v. Removing R loses Σ_R d_v−e(R) edges. Each triangle of S contributes j incidences at R if it meets R in j points, and consumes binom(j,2) distinct edges inside R; the latter edges do not overlap across triangles by common-neighbor uniqueness on edges. Since j−binom(j,2)≤1,
```
e(S)−e(S\R) ≤ 7|R|+T(S).
```
Now for a 35-site, seven-mode S use the [rank-free bound e(S)−T(S)≥115](https://github.com/mxym/math/commit/8b002e6ea2d499358979eba7392131ccd96969b4). The profile already gives n≥22. If n=22, its cap is e(U)≤22, whereas removing the other 13 vertices gives e(U)≥115−7·13=24, a contradiction.

Run `python3 -I -B verify.py`. The larger endpoint bounds are included for reproducibility, not claimed optimal.