# One shared ordinary site: all edge cases close, and an independent shore forces two positive anchor neighbors

Zhang, Yongxian

On the selected no-Fano determinant-49 rank-42 face N333=412, (M,S)=(0,1), E=C=212, (u,m,n,r)=(35,1,36,7), assume t=4, p neutral, and exactly one shared site of C=N(p)∩O and F=f(C). Put X=36 native sites, U=N_X(p), Y=X∪C∪F (43 sites), W=V−Y. Let δ=e(C)=e(F) and B be the actual number of positive neighbors of p. Of six exhaustive possibilities (δ=0,1; B=0,1,2), all three with δ=1 and both with δ=0, B=0,1 are impossible. Thus δ=0 and B=2 are necessary. This does not rule out the final case, or the disjoint and higher-t alternatives.

## Exact open-birth budget on a class
Use the general edge-flow identity (92d16c92). On any induced S, write h(v)=d_S(v), b(v) for the count of open pairs centered at v, a(v) for the number with endpoint v. For v∈S it gives
`2b(v)−a(v) = h(v)² − Σ_{j~v,j∈S}h(j) = h(v)²+h(v)−12−2|S| + Σ_{w~v,w∉S}h(w)`.
The last equality is A²=12I−A+2J. Known open endpoints give lower bounds a(v)≥A(v). For the full star Y, each neighbor i of p has at least 14−d_Y(i) open pairs centered at p; p centers exactly 56. On X, p centers exactly the number of exterior vertices having two U neighbors. A neighbor i∈U has at least max(0,10−d_X(i)) open endpoints by the edge-flow difference on pi; a nonneighbor i of p in X having one U neighbor contributes an endpoint as well. Denote by B_p the corresponding exact center count at p, and put g_i=h(i)²+h(i)−12−2|S|+A(i), D_i=g_i+Σ_{w outside S adjacent i}h(w).

Partition S−{p} into classes K with known indicators and neighbor counts d_K. Use three U signs, three remote X signs, and (on Y) C−F, C∩F, F−C. Classes of size zero may be retained. Then Σ_K Σ_{i∈K}(D_i)_+ ≤ 2(R(S)−B_p). Here x_+=max(0,x).

For any chosen integer threshold q and each class K, put N_i=14−h(i). Two valid lower bounds for its contribution are
```
 Σ_{i∈K}(g_i+q N_i)_+ − Σ_{w∉S}(q−h(w))_+ d_K(w),
 Σ_{i∈K}g_i + Σ_{w∉S}h(w)d_K(w)
     + Σ_{i∈K}(−g_i−q N_i)_+ − Σ_{w∉S}(h(w)−q)_+ d_K(w).
```
The first follows by replacing each outside degree by q and paying its entire possible deficit, even at sites that were not positive. The second applies the same argument to the negative parts and uses (D)_+=D+(−D)_+. The total Σ D_i of a whole K is exactly observable. Impose both rows for q=0,…,11; one nonnegative auxiliary per class majorizes all its lower receipts. Their sums obey the two true budgets. A real graph can choose the actual class sums, whose combined size is <4000 since at most 2[binom(36,2)+binom(43,2)] is needed. These are two simultaneous necessary budgets, not an assumption that open pairs of X stay open in Y.

## Table domain and certificate
The station and named Gram rows are those of the [neutral two-overlap computation](https://github.com/mxym/math/commit/bcb8595c8da99b6041d353ad2900f56a72f8683c), with shared size 1 instead of 2 and all sign-sector sizes carried explicitly. In particular U has B positives and B+1 negatives. The independent-shore upper triangle price remains valid when δ=1 on this one-shared-site problem **only if there are no triangles entirely within Z=C∪F**, or when the price accounts for them. For any triangle in Z, one of its edges lies within C or within F since Z is a union of two shores. Every such internal edge of C, or of F, already has a common neighbor in X: p for C, and a physical common neighbor for F by orthogonal preservation of physical common counts. Hence no third ordinary vertex can complete that edge, using λ=1. This proves the no-triple property including an edge with the shared ordinary site. Each edge of Z lies in at most one two-ordinary triangle, and physical pairs at a Z vertex cannot have two positive endpoints. The lower transfer T_Y≥T_X+7−2δ is the general named-shore triangle count.

The original 468 physical X spectra and the full-star 43-site moment conditions are used. The paired ordinary difference supplies at least eight independent −4 modes and one +3 mode; the complementary affine offset is one. R_Y+e_Y≥236 is the |C−F|=3 receipt at [named open transfer](https://github.com/mxym/math/commit/cd5542ef5b012549496763a1fbffc50bcf8a1f43). We generate a generous 17,596 candidate triples/allowances with the greater positive-anchor edge cap, then limit the neutral case to e≤154. No optional compressed-walk fourth-moment exclusion is used on this table.

For speed, interval arithmetic is exactly outward. In each Perron bin [u,u+1] at denominator S and with r remaining roots, the original allowed() test has lower/upper moment bounds l1,h1,l2,h2,l3,h3. Its variance V and absolute covariance lower bound g require h4≥ceil((l2²+ceil(g²/V))/r) when V>0; V=0 requires g=0, still h4≥ceil(l2²/r). The localizing determinant g0*g2≥g1² gives l4≤12 S² h2−S l3−ceil(g1²/g0) (zero pivot requires g1=0). Inverting h4=(Z−256k−81j)S⁴−u⁴ and l4=max(0,(Z−256k−81j)S⁴−(u+1)⁴) gives outward integer endpoints of the admissible trace-fourth-moment Z. Take the hull over all surviving u (relaxing gaps), then intersect necessary intervals for inside and complement at grid 1,8,64,32. The edges in this application have average ≥4 on both sides, so the public Perron lower endpoint 4 is valid. The maximal open allowance at each (edges,triangles,degree-square sum) suffices. At fixed edges/triangles, replace degree-square sum vs open allowance by its exact upper convex envelope: all columns in the price system depend affinely on these two numbers and a larger open allowance only relaxes the two upper budgets. Thus no physical possibility is lost.

The five sparse integer certificates check all true-station, spectrum and auxiliary columns with no numerical optimizer. The certificate permits an explicitly priced correction from the exact station/spectra total 101 and the proven upper bound 4000 on auxiliary mass. Strict positive RHS after both corrections proves infeasibility.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py PATH_TO_2026-12-26-all-minus4-six-at-least33 PATH_TO_2026-12-27-fullstar-open-ladder` with NumPy/SciPy sparse arithmetic. No claim about any other selected face follows.
