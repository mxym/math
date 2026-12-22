# A positive root can miss the negative trace of at most two blocks

Zhang, Yongxian

Let A be the adjacency matrix of a putative srg(99,14,1,2). Let b be any signed unit field with charge 3 and norm 37, with its two positive points nonadjacent: A b = -4 b - 6·1, and b has 35 negative points. Let F be any family of actual 22-cocliques with pairwise intersections at most 8. Every point outside a member C of F has exactly four neighbors in C. No rank assumption enters the local statement.

Fix one positive point p. Call C bad at p when b(C)=-5, p is outside C, and p misses every point of C at which b=-1. Then at most **two** members are bad at this fixed (b,p).

**Forced set.** The p-row gives ten negative and four zero neighbors; the other positive point is not a neighbor. The four C neighbors of p must therefore be exactly all four zero neighbors, a set X. If X is not independent there is no bad C. Otherwise the seven disjoint edges in the link of p pair the four X points with four distinct negative mates. The other six neighbors of p form three further edges, and all six miss X.

Write N(X) for the union of the open neighborhoods of X. Independence of X gives sum d_X=56 and sum binom(d_X,2)=12 by the two-common-neighbor rule. Since p sees all four X, its contribution to binom(d_X,2)-(d_X-1) is 3. Thus |N(X)|≥47. The pool R for C minus X consists of points outside X and N(X) and outside N(p); the six further neighbors just described are blind to X but excluded. Hence |R|≤99-4-47-6=42. Each bad C takes eighteen R points and any pair shares at most four of them.

**Three would force equality.** For three bad cocliques the 54 R-incidences require at least 54-|R|≥12 pair-overlaps (sum binom(j,2)≥sum (j-1) on occupied points). The three pair caps supply at most 12. Hence |R|=42, all R is used, no site belongs to all three, every pair gets four R points, exactly twelve R sites are used twice and thirty once. In particular |N(X)|=47. Of the latter, p accounts for four contacts and the four link mates for one each. The remaining 42 points, denoted O, account for the other 48 X-contacts and all see X. The pair count (12, of which p consumes 6) shows exactly six O points hit two X, and 36 hit one. Equivalently equality in the earlier union bound excludes any further third contact. The whole graph is the disjoint union X, {p}, the ten negatives of N(p), R and O.

**Negative deficit.** Let m be the number of these three cocliques containing the other positive root (it is enough that m≥0); let t and n be the numbers of negative R sites used twice and once. Since the X sites are zero and sum_C b(C)=-15, we have n+2t=15+m. Therefore O contains precisely 35-10-(n+t)=10-m+t negatives. Each zero x in X meets at least one b-positive (p), so the x-row gives at least seven old negative neighbors. Only its link mate among the ten negatives of N(p) is adjacent to x. No point in R sees X. The negatives in O must consequently provide at least 4·6=24 incidences with X. Because O has just six double-contact sites, they can supply at most 10-m+t+6, whence t≥8+m. This contradicts 2t≤15+m. This proves the cap.

**Additional two-source shape, when needed.** The four X points make at least 24 contacts with old negatives outside N(p). Each pair of distinct X already shares p, so all such negative contacts occupy at least 24-6=18 distinct sites; at most seven of the 25 negatives outside N(p) can belong to a bad C. If two bad C both contain the other positive root they would share at least five negatives (six chosen by either), besides X and that root, impossible. If exactly one contains it, the two must share precisely X and four negatives (intersection 8). If neither contains it, they share at least X and three negatives (intersection 7 or 8). The principal cap does not rely on these refinements.

> **Later result:** this application window was [excluded by exact integer trees](2026-12-22-terminal-six-low-tree-99321/README.md). The general local theorem above remains valid.

**Low terminal application.** In the rank-38 terminal H=0,Q=1,T=E=0 band 99,316≤B≤99,320 the published low shell, angle and Mantel results give ≥211 true cocliques, ≤12 unordered intersection-11 pairs, G014=0, and ≥5,371 b(C)=-5 fields for every real C. Delete one endpoint of each of the ≤12 edges; keep exactly 199 remaining C. Any two intersect in at most 8, as verified below. Distinct receipts (b,C) in this family give distinct w=b-1_C, or equivalently h=-w-1: a collision would require intersection 11. There are at least 199·5,371=1,068,829 such actual narrow 458 fields h. Its positives are exactly C cap {b=-1}, and its negative doubles precisely the b-positive points outside C. For such a double p the h-row is (A h)(p)=0. Since the two original positives are nonadjacent, having no h-positive neighbor is equivalent to its entire link being h-zero. By the local cap, at most 2 failures per root of b or 4B≤397,280 distinct receipts can have such a blind negative double. Thus **at least 671,549 distinct actual narrow 458 fields have every negative double adjacent to an actual positive point**. Fields without a negative double satisfy this vacuously. Equivalently for w=b-1_C, each of its positive sites sees at least one negative double. This is not an upper bound on the total raw 458 or 569 shell, and does not exclude B in the stated band.

**The required exchange gap.** If two independent sets of size 22
have exchange shores X and Y of size r, the shores form a 4-regular
bipartite graph, and their common part of size 22−r sees neither
shore. Among the other 77−r vertices the X-degree d has total 10r
and pair moment Σ binom(d,2)=r(r−7). Hence r≥7. For r=8,9,10,
the inequality binom(d,2)≥d−1 gives the respective lower moments
11,22,33, larger than the required 8,18,30. Thus those three
distances are impossible. The indicator difference for distance r
is unit neutral of squared norm 2r. The missing neutral shell 014
rules out r=7; missing 024/026 rule out r=12,13. After discarding
all distance-eleven pairs, what remains has r≥14, or overlap at
most 8.

Dependencies for the application: the
[rank-free Mantel bound](2026-12-22-rank-free-333-intersection-eleven-mantel.md),
[affine angle inequality](https://github.com/mxym/math/commit/3902f5fb129bb25224b323ad716d84fc26f8b792),
[pairwise inverse-collision rule](2026-12-22-favorable569-three-inverses.md),
and [low-band shell certificates](2026-12-22-terminal-six-low-band-569-demand/README.md).
No floating optimization is used in the local proof.
