# A clean ordinary 50 direction pays at most three true-129 pairs

Zhang, Yongxian

On the last seven-family face, fix an **unoriented** neutral line {h,−h} of squared norm 50. It pays at most **three** unordered clean pairs in the preceding typed-star theorem. Here clean means that f,g share a complete isolated-positive star of type k=2 at p, their only common positive is p, and their common negatives are exactly the six R prescribed on the link. If the line pays twice, it also gives two pairs of original 129 fields with the same actual **unit** difference u, perpendicular to h, with ||u||²≤36. At least one such pair has two independent common positives. If the line pays three times, the indicated configuration exists with ||u||²≤32. In particular, among the 2,243 source-disjoint edges certified in the typed theorem, let A count the ordinary same-star differences ≤46 and let D count the different unoriented clean-50 lines in the graph. Then
\[
 A+3D\ge2243.
\]
If there is no first alternative, D≥748; this does not assert this separate hypothesis is true. If the special true-unit ≤36 repeated-direction configurations below are absent, the factor 3 can be replaced by 1; excluding their ≤32 subfamily gives factor 2. These are physical direction stocks, not just a count of flags.

### Given h and p, the whole unordered pair is unique

Orient h arbitrarily. All compatible pairs then have a unique ordering f−g=h; neither endpoint is allowed to switch the convention later. As in the preceding theorem j=f+g+1+d_p+D_R is a true 016. On all 99 sites,
\[
 1_{\operatorname{supp}j}\equiv h+1+d_p+D_R\pmod 2.
\]
In particular for fixed R this reads back its exact support, and its signs are uniquely recovered from the connected bipartite 016 support and the two positive seats of its known link pattern. The C8 deck proves connectivity (each two positive sites share a negative; all negatives have four positive neighbors). Then f+g and f−g determine the ordered fields.

Suppose two choices use R and S. Write a=|R△S|, even and at most 12, and s for the number of link matching axes with exactly one end in R△S. On the exterior vertices indexed by unordered pairs of distinct-axis parents the difference of the two support parity words is 1 precisely when exactly one parent belongs to R△S: this gives a(14−a)−s distinct sites. On the link itself the parity difference is 1 at both seats of each of the s single-change axes: a station's diagonal 3 and its mate's coefficient −1 are both odd. At p the difference is even. Thus the support symmetric difference has exactly a(14−a)+s sites, at most 32. If nonzero this forces a=2 or 12. Choose a seat on the smaller side of the resulting partition of the 14 seats (a side of size two). Its twelve exterior neighbors correspond to the twelve possible second parents outside its matching axis. At most one of these second parents is on its own side, so at least eleven of the exterior neighbors have different 016 support parity. Yet *any* host vertex has at most four support neighbors in a true 016: a support site sees four opposite sites; a zero site has height ≤2. Two such supports can supply at most eight of those eleven sites. This contradiction gives R=S. The uniqueness just proved at a given root does not rely on cleanliness.

### Any realized clean h has at most three blind closed stars

Say q is blind if h vanishes on its closed neighborhood. Since f,g agree throughout that neighborhood, the only nonzero entries they can have there are the common p positive and the common R negatives. A q in R cannot be blind: at a −1 in a charge-one field the neighbor sum must be +2, whereas the common entries provide at most the one positive. Nor can a zero link seat q be blind: inside the link it sees only its mate, hence at most one common negative, and it sees the common positive p. The required neighbor sum at a zero is −2.

For a blind q exterior to N[p] both fields are zero there. It misses p, so its charge-one neighbor sum forces exactly two neighbors in R. The exterior identity (f+g)(q)=j(q)−1+d_R(q) then gives j(q)=−1. More generally every external neighbor x of a blind q has h(x)=0. In particular q cannot see an exterior j-positive with d_R(x)=1: there f+g=1, so h is odd.

Retain A,B (the two j-positive/negative seats in the p-link) and the special y+,y− of the typed proof. Each of the four selected seats of the two whole negative matching edges in R is j-zero and hence has j-height zero or one: the eight height-two zeros form an independent set, so no such neighbor of the height-two root p is height two. The all-rank edgeless-height-two statement is part of the actual C8 support theorem; one public restatement is ../2026-12-23-product12-balanced-common-e16-exclusion.md, paragraph “The enumerated cores”. The rank-free eleven/64/eight exterior height populations alone do **not** imply independence. All signed neighbors of these four blank seats are exterior since no signed site can be their mate in p's link. Let t be the number of these four with height one. Each spends one positive and one negative exterior contact. The t positive contacts have **distinct** endpoints: only y+ could see two selected blank parents, which would make it a forbidden second common positive. Thus t distinct exterior positive sites have d_R=1 and cannot be neighbors of any blind q. If t≥3, at most 5 of the 8 positive sites remain. Two different blind negatives in the exterior would each need four positive neighbors there, sharing at least three, violating the host bound 2.

If t≤2, the six exterior negatives comprise one with both parents in A, four with one parent in A (and one blank), and y− with both parents blank. Cleanliness requires that y− see at least one selected blank parent (otherwise it is a seventh common negative). If y− consumes one of the t contacts, it itself has d_R=1 and is not blind. Apart from the single two-A site, at most t−1 of the four one-A sites can use one of the leftover contacts and reach d_R=2. If y− consumes two, then it is itself a candidate, but at most t−2 one-A sites can reach d_R=2, giving at most 1+1+(t−2)=t. Thus in both cases there are at most t≤2 exterior candidates. The case t=0 is impossible. Together with p itself there are at most three blind sites of this fixed ordinary h. Every other realization of the same unoriented h requires one of these sites as root. At each such site the first argument gives at most one unordered original 129 pair, without an extra factor two.

### Reuse produces two genuine, shorter unit differences

Take two distinct decompositions with the same oriented h. Their roots p,q are distinct, nonadjacent, and the proof above shows their two common neighbors are in both R_p,R_q. Since each R is contained in its root's neighborhood, this implies |R_p∩R_q|=2. Write each source as m_i±h/2. The three |h|=2 sites give m_i=0. At h-zero sites m_i=1 at its root and −1 on its six R_i, and is zero elsewhere. The remaining 38 sites have |h|=1 and m_i=±1/2: exactly thirteen have the plus sign, since the two true fields provide sixteen private positive occurrences after removing the common root, and three occur at the opposite-sign positions. Call this 13-set L_i. Then u=m_p−m_q is a genuine integral neutral signed-unit field, is orthogonal to h, and
\[
 d=\|u\|^2=2+|R_p\triangle R_q|+|L_p\triangle L_q|
   =10+|L_p\triangle L_q|\le36 .
\]
Both f_p−f_q and g_p−g_q equal u. At least two of the three double pivots of h have the same sign; they are shared positives for the two f endpoints or the two g endpoints, and are nonadjacent by the clean-50 lemma. On the true unit u, the two roots are opposite nonadjacent signs, its two common-neighbor seats are zero, and each root has exactly four opposite-signed and no like-signed neighbors. This is a restriction on the physical stock of unit fields ≤36. No claim is made that the positive-star masks of the f_p,f_q pair are identical.

If three decompositions use h then their three 13-subsets of the same 38 sites cannot be pairwise disjoint. Some pair therefore has d≤34. In fact d≠34 (and d≠20). For each root set S_i={i}∪R_i and write w for the directed number of host incidences from S_p to S_q, counting common sites in the usual adjacency-matrix product. Its size is 7, its number of edges is 8, and
\[
 D_{S_i}^2=133,\quad
 D_{S_p}\cdot D_{S_q}=98+42-7w,\quad
 u(S_p)=-3,\ u(S_q)=3 .
\]
Consequently j_p−j_q=2u+D_{S_p}−D_{S_q} gives
\[
 32-2\delta=4d+14w-182,\qquad
  \delta=j_p\cdot j_q\equiv 2-2d\pmod7.
\]
The two 016 fields are not proportional, since at q the first is negative and the second zero. The neutral norm floor 14 applied to both signs gives |δ|≤9. On this face the absolute product 3 is impossible by the physical true026 angle-three theorem, and product 4 would give raw024, necessarily unit (a double shifts to charge-one cost ≤19), also absent. For d=20 or 34 the congruence allows only δ=−3 or 4, impossible. For d=36 it forces δ=0: otherwise |δ|=7 would give a raw018, necessarily unit by the same pivot test. Thus the three-use conclusion is d≤32; at d=36 the two actual companion 016s are orthogonal. All statements are ordinary and make no assumption of independent residues or a fixed maximal extension.

To combine with the first matching theorem, take its 2,243 pairwise vertex-disjoint source edges; count an edge in A if it has a first witness, and otherwise choose one clean witness. The ordinary difference direction is then fixed up to sign, so the inverse estimate applies to the second group without multiplicity from witnesses. If a repeated direction is selected twice, the two replacement short pairs above still do not reuse an original field; different direction groups from that fixed matching are likewise disjoint.


Independent algebraic review: the link parity symmetric difference count, exterior blind-root contact budget, midpoint norm identity and station-product congruence were checked against the previous typed-star theorem. This gives an inverse only for actual clean-50 directions; the short alternatives are kept distinct from their stock counts.
