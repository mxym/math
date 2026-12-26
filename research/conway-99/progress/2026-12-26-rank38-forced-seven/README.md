# True ordinary angle seven on the high-native123 end of the fourth face

Zhang, Yongxian

Both rank-38 fourth-branch supports without true 125 are in scope. This is a necessary geometric coupling, not an exclusion. Unlike a separate unmarked inventory bound, it gives **actual nonorthogonal pairs of physical axes** with specified ordinary product. Write D for the number of unoriented true 016 lines, g for the oriented 121 count, U for the number of genuine unoriented native 028s, and N for the genuine native 123 count (at most nine). Clean means zero extreme native 123 partners, as before.

**At N=9 at least 14 different clean genuine native 028 directions have ordinary absolute product 7 with some true 016. At least three such directions have at most two edges per shore** (a two-edge shore need not be a matching). If D>=429 in the same case, **at least 56 different clean directions with both shores independent** have such a product. None of these counts is a claim of 14 different 016s. At N=9 we also need D>=422 and g>=2728, so at least 55 vertices have all 14 principal 121 edges double-full.

## 016 span from physical norm-24 differences

Take one oriented representative f for each true 016 line and set M=sum f f^T on the 44-dimensional real eigenvalue −4 space. Its trace t=16D. In this face only absolute products 0,1,2,4 occur; in particular [even a nonunit raw 026 does not permit angle three](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md). With b_i the number of distinct unordered pairs with absolute product i, Q=tr(M²)=256D+2b1+8b2+32b4. A pair at angle four produces a unique genuine 024 difference and no other oriented pair up to sign can produce it by the all-016 Sidon theorem (see [actual difference price](../2026-12-26-rank38-230-2070/README.md)). Thus b4<=L24=G024/2, and

    Q <= 256D+8 binom(D,2)+24L24 = 4D²+252D+24L24.

For q=33,34 and a,m as below, put c=256/q−4>0. The tangent cD²>=c(2aD−a²) shows

    t²/q−Q >= [c(2aD−a²)−252D−24L24−m(D−a)] + m(D−a).

Unconditional exact 221-coordinate prices (using no N=9 rows) for the bracket are (q,a,m)=(33,418,3500): 1008880/363; and (34,429,3250): 314982/2057. Positivity gives rank(M)>=34 when D>=418, and >=35 when D>=429. Both dimensional conclusions concern real span and are distinct from the original rank-38 modular classification.

## Fields with no ordinary angle seven

All native 028 vs true 016 products are multiples of 7, and absolute value <=14 (21 is too large by Cauchy-Schwarz). If a genuine native direction w has no absolute product seven, it is either orthogonal to the whole 016 span or has an f with w.f=14. In that event h=w−f is neutral norm 16, necessarily genuine unit, h.w=14, and w=f+h is the only unordered pair decomposition, by 016 Sidon. Hence precisely these two oriented representatives up to the choice of signs are nonorthogonal to w; M w=14 w. Let k=ker dimension of M inside the 44-dimensional ambient, h=dim of its eigenvalue-14 subspace. On the latter the map w↦(f.w/14)_f is injective because ||map(w)||²=||w||²/14. Every such w becomes a signed edge in a simple graph on the 016 indices: distinct lines cannot use the same pair since ||f+g||²=28 and ||f−g||²=28 cannot both hold for norm-16 endpoints. In a connected component on v vertices signed edges of a spanning tree have rank v−1, regardless of signs. Therefore these exceptional nonorthogonal no-seven directions number at most binom(h+1,2), summed over disjoint components.

For the orthogonal pool, two different unoriented native 028 directions have normalized absolute inner product 0,1/4,1/2: multiples of 7 are forced, and 21 would yield a forbidden norm-14 original Fano difference; 28 would give the same line. The polynomial F(x)=x²(x²−1/16)(x²−1/4) vanishes on these three inner products. In each dimension n=7,8,9,10 it has nonnegative coefficients in normalized Gegenbauer kernels P_j(1)=1. Their positive semidefiniteness and the constant term p0 imply Nlines*F(1)>=Nlines²*p0. The checker obtains upper bounds 78,120,179,262, respectively (use embedding in seven dimensions for smaller collections; one dimension allows a single line). In particular in dimension ten the four even coefficients are 3/1120,333/4480,275/896,143/448. This part uses only the genuine original-shell conditions.

Finally, by Cauchy–Schwarz on the nonzero remaining eigenvalues, Q>=196h+(t−14h)²/(44−k−h); if no dimensions remain, t must equal 14h. Since D<=432, checking the integer pairs (k,h) against the two explicit quadratic gaps is finite exact arithmetic. The number of all native genuine directions having no ordinary product seven is at most 263 at D=418, 262 at D=419..428, 180 at D=429,430 and 179 at D=431,432. This also proves at least 40 (or 41) actual ordinary-seven partners on the whole high-D corner since U>=303, without any assumption on N.

## Apply to actual N=9 directions

Five further original prices at N=9 give D>=502585/1192, g>=752713/276, U>=6845655/21952, 6U−XA−ZA>=16089975/8918, 2U−XA−ZA>=4845219/8918. Here XA+ZA covers all real same-shore edge flags of native 028s by the [whole-face count](../2026-12-26-rank38-fourth-Hzero-inventories/README.md) and [low-edge receipt](https://github.com/mxym/math/commit/d248be7dbd0306cb2e57b7a76a648d500af5b9b5). At most binom(9,2)=36 directions are dirty. Thus at least 312−36=276 are clean; at least ceil((6U−XA−ZA)/6)−36>=265 are clean with e<=2, and at least ceil((2U−XA−ZA)/2)−36>=236 are clean with e=0. Subtracting the no-seven capacities gives the stated 14,3 and 56. These test actual ordinary angles, not just repeated residue classes.

## Reproduce

Same four raw inputs and pinned H0 files as the [N<=9 proof](https://github.com/mxym/math/commit/d248be7dbd0306cb2e57b7a76a648d500af5b9b5): `python -IB verify.py SOURCE.zip BASE.py REPLAY.tar.gz JOINT.b64 H0-directory`. The two trace prices are replayed without using N=9, which is whitelisted only for the last five. All 221 coordinates are checked by exact rational arithmetic, as are the Gegenbauer expansions and eigenvalue multiplicity budgets.

Independent cold replay: all four H0, two span and five N9 exact original-221 prices PASS, as do all exact no-seven capacity bounds for D418–432 (263,262,180,179 as displayed). Exit status 0.
