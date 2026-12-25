# The four possible shore shapes of a used four-edge 028; at most thirteen edges between its isolates

Zhang, Yongxian

At every rank and with no palette or square-absence restriction, take a true signed-unit neutral 028 along which at least one co-positive pair of true 337s exchanges fourteen negatives. Suppose each shore has four inner edges. The nonisolated part of **each** shore must be one of

    4 K2,      P3 + 2 K2,      2 P3,      P4 + K2,

where Pk is the k-vertex path. In particular it has 6,7 or 8 isolates and cannot be a connected five-point tree; a three-leaf star plus a separate edge is also impossible. Between the two sets of isolates there are at most **thirteen** graph edges. The complete quadratic necessary acceptance table, written as the interval of isolate-to-isolate edge counts not rejected by the tests here, is

|isolates per shore| count |
|---|---|
|6,6|0–12|
|6,7|2–12|
|6,8|5–12|
|7,7|4–13|
|7,8|7–12|
|8,8|8–13|

An interval permits an integer quotient profile in these tests, not the physical realization of that profile or shore pair. Unlike the [square-free edge-count alternative](https://github.com/mxym/math/commit/4cddba8f8f4d796beda5381e7ea28a22475aa8ff), the upper bound thirteen holds **even with square components present**.

## Two short exclusions with no enumeration of graphs

Take the unoriented mother c of the [028 transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5); it has sum 11, cost 35, and values 1−k on both shores, k the local shore degree. At general e its cost is 91−14e. Fix one shore T and let L consist of all its m nonisolates. Then D=3I−A and h=c+D1_L satisfy

    sum h=11(1−m),        h²=91+31m+2m²−56e.

Indeed c(L)=m−2e, ||D1_L||²=21m+2m²−14e, and Dc=7c−2*1. On L, h=4−2k. On T's 14−m isolates h equals one. On the other shore S, h has sum 14−4e−4m since the cross degree of a site in L is 4+k. Its sum on the 71 exterior stations equals −17−10m+8e.

For m=5 and e=4, h²=72. In S its sum is −22 and its square at least 38 by integer balancing. In L its sum is 4 and its square at least four; the nine T isolates cost nine; the exterior sum −35 costs at least 35. Thus h²≥86>72. At m=6, if the shore is K1,3+K2, then h²=125. The four region lower bounds in the same order are 50,24,8,45, totaling 127. The inner degree-three site and its five degree-one companions account for the 24. Shores are forests as in the cited square note (a monochromatic triangle or square violates the charged field mass floor). A simple four-edge forest after these two exclusions has exactly the four shapes displayed above.

## Integer five-region prices

Use the five fixed regions I_S,I_T,S minus I_S,T minus I_T,V, where V is exterior. Write a,b for the isolate counts, a≤b, E for their mutual edges, n=(a,b,14−a,14−b,71), and M for the symmetric matrix of total adjacencies between cells (diagonal counts twice). One has M12=E, M14=4a−E, M23=4b−E, M34=64−4a−4b+E, M33=M44=8 (indices start at one). The other entries among the first four groups vanish. All row sums equal 14n_j, determining the last row and column. Nonnegative entries are necessary.

The exterior record x=b337+1_S (where b337 is negative on S) has square 23, vanishes on both shores, and has sum −19 on V. Also (A x)_z=k_z−2 at every shore station. For any three integers l1,l2,l3 put u=l1*1_(I_S)+l2*1_(I_T)+l3*1_S. For an actual family of m records on the fixed physical line put X=sum x_i. At any integer t≥1 evaluate the integral vector Y=tX+A u. Its sums on the five groups are t*m*(0,0,0,0,−19)+M*u_values. The squared norm of Au is uᵀ(12 diag(n)−M+2nnᵀ)u, and X·Au=m(−2a*l1−2b*l2−20*l3). Since sum of pairwise half squared distances r satisfies ||X||²=23m²−2 sum r, this proves

    2t² sum_(i<j) r_ij <= 23(tm)²+2tm(−2a*l1−2b*l2−20*l3)
                             +||Au||²−sum_j minsquare(n_j, sum_j Y).

Here minsquare is attained by balanced *integer* entries for the given total, valid also for negative totals. In particular with m=1 a negative right side contradicts existence. The included JSON provides one concrete four-integer price for every excluded otherwise nonnegative quotient table. The checker does not need any optimizer or approximate PSD test. Its retained entries need not lift; the finite domain is every unordered a,b=6..8 and 0≤E≤4min(a,b). Run `python3 -B verify.py`.
