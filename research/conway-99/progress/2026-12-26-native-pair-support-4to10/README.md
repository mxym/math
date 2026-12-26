# When a real −4 subspace contains a native station difference, its support grows faster

Zhang, Yongxian

In **any** hypothetical SRG(99,14,1,2), if a real k-dimensional family of −4 fields contains some d_i−d_j, i≠j, d_i=(3I−A)e_i, then for k=4,…,10 its support has at least

| k | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| sites required | 32 | 34 | 36 | 38 | 40 | 42 | 44 |

These are lower bounds, not assertions of equality. No symmetry, modular rank, native label palette, price or volume assumptions are made. In particular a real seven-dimensional defect on the selected E212 face **cannot have two copies of s**: the native difference of their stations lies in the defect, whose true support is at most 37. A six-dimensional defect with such a repetition needs at least 36 sites.

### Two compulsory modes on the same 26 physical sites

Work on any n-site superset S of the family's support. Put w=e_i−e_j, a=A_ij. The difference (3I−A)w contains i,j and the two sets P,Q of respectively exclusive neighbors of i,j **other than the endpoints**. Each has 12 sites, using the exact common-neighbor parameters. Hence all 26 lie in S. Moreover (A+4I)w is nonzero (its i-entry is 4−a), lives on the same 26 sites, and is a true +3 field by A²+A−12I=2J. Thus in addition to the k genuine −4 modes there is at least one true +3 mode on S. The complement consequently carries at least max(0,45−n) genuine −4 and max(0,54−n+k) genuine +3 modes, by taking dimensions of restrictions of the full eigenspaces and using perpendicularity.

The two marked sites have the same neighbors outside S, all common to the two. With ℓ their number, 0≤ℓ≤2−a and b=14−ℓ is their common degree in S. Its link is seven matched pairs, so there are at least 2(7−ℓ)−[ℓ=0] internal triangles at the two sites. The only shared triangle would use i,j adjacent; when ℓ=1 its third point is outside, when ℓ=2 the pair is nonadjacent. The degree-square sum M is at least 2b² plus the balanced-integer bound on n−2 degrees totaling 2e−2b. In addition there are at least 2 max(0,binom(b+1,2)−n+1−floor(b/2)) **distinct** nonadjacent pairs with a unique common S-neighbor: at each centre at most floor(b/2) of its neighbor pairs are adjacent and at most n−b−1 can get another common neighbor in S, as no third member of the matched link sees both. A pair counted at one centre cannot be counted also at the other.

### At ℓ=2 the remaining sites have their own wedge cost

Both common neighbors are now outside S, i and j are nonadjacent. Inside P (and Q) are exactly five edges, since i's two common neighbors are not adjacent (otherwise that edge has both i and j as common neighbors). Each is matched in i's link to a different P member. For each p∈P, its two common neighbors with j are its Q neighbors and these possible common vertices. Thus there are exactly 24−2=22 P–Q edges. The 26 forced sites induce exactly 24+10+22=56 edges and exactly ten triangles, all at the anchors: any other triangle uses an edge inside P or Q whose unique common neighbor is already i or j.

Write R=S minus those 26, r=|R|. For a point of R, its common neighbors with i consist of its neighbors in P plus the common anchor neighbors which it sees; the same holds with Q and j. If the r points send J incidences to the two common anchor neighbors, their total edges to the 26 sites are f=4r−2J, all into P∪Q. The internal R edges are v=e−56−f. Let T(d,s) be the minimum of Σ binom(d_x,2) for d nonnegative integer degrees summing to s. The sum of common S-neighbors over unordered pairs in R is at least T(r,2v)+T(24,f). Nonadjacent pairs contribute at most two each; on R edges the total is at most 3(t−10), since each contributing triangle is different from the ten compulsory ones and is counted at most three times. Hence

    T(r,2v) + T(24,f) <= r(r−1) − 2v + 3(t−10).

Only this necessary condition is used, scanning all J=0,…,2r.

### Complete endpoint tests

Pad a putative smaller support to n=31,33,35,37,39,41,43, respectively. Use the published [integer two-shore moment and Perron bounds](https://github.com/mxym/math/commit/d3c153b6cfb74ad68fc2e8114bb1b3a7ec4b213f) and [coupled compressed four-walk bounds](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055), retaining the additional +3 mode and complementary −4 mode. All moment bins (1,8,64,128) round *outward*, and singular moment denominators are safely relaxed. The preliminary [weighted/Hankel filter](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651) uses the lower bound on the number of unique-neighbor nonedges above. Counts below are (# coarse (e,M), # labelled high and triangle prefix rows, # through simultaneous true-shore moments including c, # after the remaining-site wedge, # after coupled walks). The second-stage increases in some columns result from expanding the new four-cycle variable.

    n=31, k=4:   2873, 3238, 5082, 33, 0
    n=33, k=5:   2212, 1217, 1714,  0, 0
    n=35, k=6:   1728,  456,  388,  0, 0
    n=37, k=7:   1387,  166,   29,  0, 0
    n=39, k=8:   1182,  100,    8,  0, 0
    n=41, k=9:   1056,   95,   46,  0, 0
    n=43,k=10:   1008,   99,  174, 71, 0

Replay with standard-library `python3 -I -B verify.py`.
Independent cold replay: all seven exact endpoint counts match, every final survivor count zero, exit status 0.
