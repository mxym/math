# Both positive roots and a common remote triangle
Zhang, Yongxian

Let B count actual true charge-three 337 fields with two nonadjacent positives P={p,q}. Write t_b,a_b,I_b,f_b as in 357ad011: in particular f_b≥7−t_b+a_b+4I_b is the number of zero triangles S remote from both roots. No rank or shell absence is needed here. Choose a host triangle S. Its sixty blind stations have two private-wing neighbors for each of its three vertices, since μ=2, and none in S. They thus have degree 14−6=8 within the blind set. There are C(60,2)−60·8/2=1530 nonadjacent pairs of blind stations, so exactly 231·1530=353430 candidate bins (P,S) across the host.

Each b contributes its true root pair once for each f_b. Joining distinct fields with a common bin and deleting the 2M endpoints of any maximal matching leaves at most one field per bin. The resulting survivor set R satisfies
    14M ≥ 7B−T_R+A_R+4B1_R−353430.
In particular at B=100000,T=0 at least 24,755 vertex-disjoint actual pairs share both positives and a remote zero triangle. The undiscarded flag repetition Σ_(P,S)(n_(P,S)−1)_+ is at least 7B−T+A+4B1−353430 (so 346570 at that control); these are not distinct field pairs. Do not add this matching to the single-root, same-P, or native matching bounds.

The difference of two fields sharing both positives is necessarily a true signed unit neutral field. Its half-distance r is 35 minus the number of common negatives. At each root both fields have ten negatives among fourteen, so at least six common; there are just two shared neighbors of p,q. This gives ≥10 common negatives and r≤25. Alternatively the charge-four field h=b+c−d_p−d_q has norm 94−2r and sum −44, proving r≤25. Equality gives a true 444 with precisely 44 values −1, including p,q, and zero on any common far-zero triangle.

**Exact endpoint geometry.** If r=25, h≤0 at both common neighbors, forcing both fields negative there, since d_p+d_q=−2. On the twelve other neighbors of p (and separately of q) the two four-element zero sets must be disjoint, since d_p+d_q=−1. On the 71 sites blind to both closed root stars, the two negative subsets are disjoint, since h≥−1 and the station shifts vanish. Each field has 17 far negatives: it has 20−2=18 near negatives. If three distinct b_i with the same P have all pair distances 25, the three four-subsets partition both twelve-sets, and the three far 17-subsets are pairwise disjoint. Hence
    V=1+b_1+b_2+b_3−d_p−d_q
is the indicator of P and the remaining 71−51=20 common far-zero sites, zero everywhere else. It has charge −2, norm 22; its support is a real independent 22-set (the field identity A V =4−4V gives no internal neighbors). In particular a common remote zero triangle S for all three is impossible. Any four pairwise r25 fields at P are already impossible by the twelve-set partition.

For a matching restricted to common (P,S) and r≤24, surviving bins have at most two fields, since any triple would have three distance-25 pairs. Thus 14M24≥7B−T_R+A_R+4B1_R−706860. There is a refinement: any I_b=1 field in the survivors is the *only* receipt at each of its (P,S) bins, since a 25-pair forces both root caps negative. Hence Σ_R f_b + Σ_(R:I_b=1) f_b ≤706860. These inequalities are necessary demands, not exclusions; at B=100000,T=0 the unconditional 7B alone does not reach this second threshold.

If one instead takes the different matching of all actual common-P r≤24 pairs without requiring S, the surviving multiplicity is ≤2 at a P outside every genuine 222 independent set and ≤3 at any P. In the whole graph there are 4158 eligible nonadjacent P and each such 22-set contains C(22,2)=231 possible P, so 2M≥B−8316−min(4158,231V222), with V222 the actual number of 22-sets. This is another matching, never an additive supply.


**Price the doubled (P,S) bins by actual charge-four cost 44, with its marked triangle.** Take the SAME maximal matching M24 of pairs with identical (P,S) and r≤24, and the remaining set R. A doubled bin has exactly two remaining fields from the preceding triple theorem. Their half-distance is exactly 25. Thus it pays the definite actual 444 field −1_H=b+c−D_P, not an undefined shell direction. Both roots belong to H; each of their two common neighbors is negative in both fields, hence is outside H because D_P=−2 there. And S is a triangle outside H, blind to both roots.

For any actual −1_H the set H has 44 members and is 4-regular internally, with every exterior point seeing eight members of H (the charge-four eigen-equation). It has 88 edges, and its points are incident to 308 triangles with multiplicity. If τ=e_3 is the number of triangles with three H points and e_i the number with precisely i, then e_2=88−3τ, e_1=308−2e_2−3τ=132+3τ, e_0=231−e_1−e_2−τ=11−τ. In particular 0≤τ≤11.

Given any such exterior triangle S, 24 distinct H points touch S (eight per vertex, a point outside sees at most one). Let J be the remaining twenty blind H points. Put e=e(J). A candidate P is a nonadjacent pair of J and cannot have any shared H neighbor as proved above. Count the wedges W=Σ_(x in H) C(|N(x)∩J|,2). Convex balanced summation in the two pools J,H minus J gives
    W ≥ w(e)=β(2e,20)+β(80−2e,24)
since J contributes 2e incidences and all H contribute 4·20. The contribution from adjacent J pairs is ≤min(e,3τ) (at most one H common neighbor per edge, and every such wedge is in an H triangle). A nonedge contributes at most two. Therefore
    #P(S,H) ≤ 190−e−ceil(max(0,w(e)−min(e,3τ))/2).
Maximizing over 0≤e≤40 gives, for τ=0,...,11, respectively
    156,157,159,160,162,163,164,164,164,164,164,164.
After multiplying by 11−τ these are
    1716,1570,1431,1280,1134,978,820,656,492,328,164,0.
The constant is an exact maximum of this necessary upper-bound computation, not an assertion of existence. For a direct integer replay:
    def beta(n,k):
        q,r=divmod(n,k)
        return k*q*(q-1)//2+r*q
    values=[]
    for t in range(12):
        values.append(max(190-e-(max(0,beta(2*e,20)+beta(80-2*e,24)-min(e,3*t))+1)//2 for e in range(41)))
    assert values==[156,157,159,160,162,163,164,164,164,164,164,164]
There is no per-bin external multiplicity: at most one doubled pair at its actual (P,S), with this one H. Thus the number of doubled bins is at most 1716 G444, or the sum of the individual τ-dependent prices, where G444 counts actual positive-charge 444s, not their native subset. Comparing flag totals gives a genuinely common-matching inequality
    14M24+1716 G444 ≥ 7B−T_R+A_R+4B1_R−353430.
In particular at B=100000,T=0, if that matching has size zero then G444≥202. This threshold does not prove G444 is that small. The separate I=1 singleton improvement remains available without adding matchings.

For fixed H and P, every candidate cost-25 pair splits about (D_P−1_H)/2 with squared deviation 25/2. All such pairs share *every* exterior triangle that is blind to P: on the far complement of H the sum b+c is zero and neither field can be positive there. Thus if there is at least one such triangle, two distinct returned pairs of this kind give a common-(P,S) cross pair at r≤12 (complementary half-distances sum to 25). This also proves uniqueness of this inverse in any residual lacking such marked r≤12 pairs. It is not a global uniqueness assertion before deletion.
