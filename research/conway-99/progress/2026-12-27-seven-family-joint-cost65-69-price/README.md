# Joint actual-marker prices for all cost 65, 67 and 69 reuses

Zhang, Yongxian

Write D_c=R_c−H_c for the excess issuing roots of *distinct actual neutral tickets* at cost c in the seven-family ledger. With the same physically marked 337 stock B1 as the [cost-69 bound](https://github.com/mxym/math/commit/65ea898329962709a7d6c0172b65d222cfe86e68), at every rank,

    D_69 ≤ 4B1,     D_67+D_69 ≤ 12 B1,     D_65+D_67+D_69 ≤ 54 B1.

The first is recalled. The other two are simultaneous, not per-cost budgets to add. Each is meaningful if B1 is smaller than other available stocks; none pays first uses or nonneutral 337 contributions. In rank 38, B1=2,860,704·atom2813.

## Two fixed wings

Each field counted by any of these D_c has exactly two adjacent issuing roots p,q, and pays once at each ordered end. At p, let f be the unique path-centered 026 at q, g its companion. As in the linked proof b recovers f,q, and a bucket is given by p and the negative q-wing tip z of g. Its two slots and both designated founders are fixed; if f is not the designated founder at p its unique partner already fixes W. Otherwise write W=d_p−f−g=d_q−H−k and let P,V be the twelve exclusive tips at p,q. Their six internal edges and cross perfect matching are as in the cost-69 proof, independent of saturation. Write u=f−g, v=H−k, with colors b=u on V and a=v on P, fixed in each bucket, each six plus and six minus. Let m_b,m_a be the numbers of sign-changing edges out of the six internal matched edges on V,P respectively. Each is even (the other edges contain all remaining tips in monochromatic pairs). If u has positive mass M, the six positive tips in V need at least 24+(6−m_b) negative mass incidences (every same-sign mate adds one to demand). The matched edges supply m_b, exterior negative mass supplies at most 2(M−6) because of μ=2. Thus M≥21−m_b and ||u||²≥42−2m_b. Similarly for v. The basic identity ||u||²≤99−c forces both m's to be 6 at c=67,69 and at least 4 at c=65.

Fix the physical path leaves to labels 0,2 and their f-positive mates to 1,3, in a link with mate i xor 1. There are C(10,4)=210 possibilities for the other four f-positives. For each possible positive p mated to an f-zero h, z is a different f-zero. Discard roots for which {p,z,0,2} is not independent. On the twelve remaining tips u=+1 exactly at f-positive sites and z. The resulting possibilities for counts of (m_b=6,m_b=4) buckets for one b are (8,12), (0,8), (0,0) with frequencies 80,120,10. This is an exhaustive necessary link check, not a claim all such buckets issue tickets. Each fixed bucket contains fields *across* different costs with the same p,q, founders and colors.

Put S=N[p] union N[q], O its complement, X=d_p−f+H, Y=d_p−g+H. On O, 2X=v−u and 2Y=v+u, X is fixed, Y determines W. As in the linked proof, both X and Y have fixed near signs, squared norm 15 and sum −11 on S; the near fixedness does not use saturation, only both slots' signed-unit sources. Each is a real charge-one integer field. Their total sum is −11, so each O-cost is even and, by the rank-free [minimum charge-one cost 21](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e), at least 6. Write r0=||X_O||² and r=||Y_O||². Since ||u_S||²=||v_S||²=12, the parallelogram identity gives

    r0+r=(||u||²+||v||²)/2−12 ≤ 87−c.

Differences of Y for distinct W in a bucket are nonzero integral neutral fields vanishing on S, so their squared distances are even and at least 16: a genuine norm-14 Fano cannot have the *adjacent* blind roots p,q. At 16 they are genuine 016 fields; two distinct such directed differences from one point have inner product at most 4 by the [all-rank 016 angle bounds](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) and the [angle-five theorem](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513). Opposite axes cause no exception, since their product is −16. Two distinct 16-neighbors of one point are therefore at squared distance at least 24 from each other.

## Fixed projection bound

Extend b,a by zero off V,P and set α=−(A b)_O/2, β=−(A a)_O/2. Each absolute entry is at most one by μ=2. Let M_cross=Σ_{x~y across P,V}a_x b_y, abbreviated M below. For both one-color families,
    <u_O,α>=30−2m_b,   <v_O,β>=30−2m_a.
Indeed b·Au=−48; near, b's contribution is b·A_V b=12−4m_b; the remainder gives the formula. Also <u_O,β>=<v_O,α>=M/2 since a·Au=b·Av=0 and the near cross contribution is M. Write D=60−2(m_a+m_b). The two fixed projection values are

    <Y_O,α+β>=(D+M)/2 = D+<X_O,α−β>,
    <X_O,β−α>=(D−M)/2.

The first is fixed within the bucket, and ≥D−2r0 since X_O is integral. Norms satisfy ||α||²=27+m_b, ||β||²=27+m_a: use A²=12I−A+2J on the whole graph, and near subtract 12 mate contributions and 12 cross contributions before dividing by four. For I_x the indicator that x and its mate have the same color, this same identity across the disjoint supports gives
    4<α,β>=Σ_{x~y across}a_x b_y(1−2 I_x−2 I_y).
Indeed (Aa)·(Ab)=−M, while the P and V terms are Σ a_x b_y(−2+2I_x+2I_y). Therefore |4<α,β>|≤12+2min(12−2m_a,12−2m_b), as only the both-indicators case has coefficient of absolute value three. In particular ||α+β||²≤72−|m_a−m_b|≤72.

Whenever r0+r≤K, the common projection onto α+β places all Y_O for those candidates in a ball of squared radius at most
    K−r0−(D−2r0)²/72
provided D−2r0 is nonnegative, as holds in all uses below. The center is the vector of their *actual fixed* projection; it is common across costs satisfying the bound.

If c≥67 use K=20, D=36; if c≥65 and at least one m is four use K=22, D≥40. Maximizing the preceding bound over even 6≤r0≤K−6 gives ≤58/9 in both cases. In such a ball there cannot be four fields: if their norm-16 distance graph has a wedge, the six distances have sum ≥6·16+8=104. Otherwise its edges form a matching, with at most two length-16 and the remaining at least 18, also total ≥104. But for n points in a ball of squared radius s the sum of unordered squared distances is at most n²s, and 16·58/9<104. Hence each such selected union in a bucket has size ≤3.

## Perfectly alternating buckets, including cost 65

Now m_a=m_b=6. The cross product M lies in {−12,−8,−4,0,4,8,12} by perfect matching between two balanced ± colors. The exact norms above give ||α+β||²=66+M/2. Also 2 r0≥<X_O,β−α>=(36−M)/2, so let rmin be the least even integer ≥max(6,(36−M)/4). The exact common projection gives the uniform bound
    s ≤ 22−rmin−(36+M)²/(264+2M) ≤ 138/17.
In increasing order of M the respective bounds are 38/5,212/31,8,78/11,138/17,248/35,8. This costs all three shells together.

For a set of n such fields let E be the graph of squared distance 16, e its edge count, and F the number of distinct pairs at graph-distance two in E. The wedge result ensures such pairs are nonedges and have squared distance ≥24. If d_i>0, the number of distance-two vertices from i is at least the average of d_j−1 over j adjacent to i. Thus 2F≥Σ_{ij∈E}(d_j/d_i+d_i/d_j)−n≥2e−n. The graph of squared distances 18 is K4-free: a 4-clique's three differences from one vertex would be genuine 018s with mutual products 9, the [forbidden actual 018-A3](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-no-actual-018-A3). Its edge count is at most floor(n²/3) by Turán. Starting from default squared distance 20, subtracting 4 per 16 and 2 per 18, adding 4 per wedge pair, gives
    Σ_{i<j} ||Y_i−Y_j||² ≥ 20 C(n,2)−4e−2floor(n²/3)+4F.
Ten points would give ≥814 while 100·138/17<814. Every ten-point subset being impossible, there are at most nine W in this bucket type over all three costs. All preceding metric arguments are valid for any subset, regardless of its individual norms.

Across c=67,69 only the at most eight m_b=6 buckets are possible, each of capacity three. Across c=65,67,69, the at most eight m_b=6 buckets have capacity at most nine (also when m_a=4), and the twelve m_b=4 buckets at most three; the other link tables only decrease the total. The per-b ordered counts ≤24 and ≤108 must each be divided by two (exactly two ordered adjacent ends per reused field). This proves ≤12B1 and ≤54B1. Do not add the cost-69 cap to either one. No proof of a whole rank exclusion is asserted.