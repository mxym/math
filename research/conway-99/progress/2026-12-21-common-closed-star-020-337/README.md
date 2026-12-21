# Signed incidence at a common closed star: 020 and 337

Zhang, Yongxian

Work in a hypothetical SRG(99,14,1,2). Fix a vertex p (a positive root for all stated markings) and a four-set O drawn from four distinct edges of the perfect matching on N(p). Write A for the four partners of O and B for the remaining six seats of the star. A 020 of this seed is an oriented true unit020 with independent shores, positive at p, negative on O and zero at the remaining ten neighbors. A 337 of this seed has positive p, zeros O and negatives at the other ten neighbors, and assumes the graph-wide no026 condition or the corresponding no-eligible-026 scope. These hypotheses do not assert one seed occupied in both families.

The 84 far vertices are the edges of $K_{14}$ minus the seven seat pairs: every far vertex has exactly two neighbors among the fourteen seats, and conversely a nonadjacent seat pair has exactly one far common neighbor besides p. A matched pair cannot have a far common neighbor. Let M be the unsigned seat-edge incidence matrix and K the permutation matrix of the seven partner swaps. Then $MM^\top=11I+J-K$.

## Exact shared real projection

Let $v_f,v_b$ be the far coordinates of a 020 and 337 as above. The signed M-incidence in the groups O,A,B is constant by the eigenfield row (at a seat subtract the p value and its partner's value):
```
          M v_f = ( 3, 0,−1),       M v_b = (−6,−3,−2).
```
Thus the far sums are respectively 3 and −24. In the 337 case its second positive root is on an edge not touching O, since its two neighbors in N(p) are both negative. In the 020 case no far negative touches a seat of O because its negative shore is independent. These are the exceptions used in the integer bounds below.

Project onto the row space of M. The projection coefficients per seat in O,A,B are
```
        λ_f=(1/4,0,−1/8),         λ_b=(−3/8,−1/8,0),
        P_f(e)=sum of λ_f on the endpoints of e, and similarly P_b.
```
Indeed multiplication by (11I+J-K) sends these coefficients to the corresponding signed incidence vectors. Consequently
```
    ||P_f||²=15/4,     ||P_b||²=21/2,     P_f·P_b=−9/2.
```
The far projection of b+f is just the constant −1/4; a lower bound for the squared norm of the far sum of m 020s and n 337s in a shared seed is $15m^2/4+21n^2/2-9mn$. It is conditional on such occupancy; this section does not establish simultaneous occupancy.

## The integer three-field bound and equality shape

For m 337s of one seed write x for their far sum, with the original sign. Use x_e²+5x_e≥−6 on the six OO edges, x_e²+3x_e≥−2 on the 36 edges that touch exactly one O, and x_e²+x_e≥0 on all other edges. The summed linear term is the total far sum plus twice the total signed incidence at O seats, hence $-24m+2(-24m)=-72m$. Thus ||x||²≥72m−108. In particular **three same-seed 337s have far squared sum at least 108, and their three physical inner products sum to at least 48**, since the closed star for each pair contributes eleven and the single-field far norm is 26.

At equality the OO, one-O, and no-O edge values of x lie respectively in ({-3,-2},{-2,-1},{-1,0}). The three second positive roots are distinct, since at most one of the other fields can offset a repeated positive and the aggregate has no positive no-O coordinate. Each second positive lies in another field's negative shore. If a counts the OO vertices negative in all three and b counts the one-O vertices negative in two, six OO edges and 36 one-O edges use total O-seat negative incidence (2(12+a)+(36+b)=72), so (b=12-2a). These are necessary equality conditions, not an equality construction in the graph.

## Replayable small-m refinements

For the 337 bound use y=−x, with group signed incidence totals (m(24,12,12)); for the 020 bound use y equal to the original far sum, with group totals (m(12,0,-6)). An edge touching O has $y\ge0$ in either convention; on all edges $y\in[-m,m]$. The six edge multiplicities, in order OO, OA, OB, AA, AB, BB, are 6,12,24,6,24,12.

For any three rational weights $\mu_i$ on O,A,B, each edge value y is subject to $y^2-(\mu_i+\mu_j)y\ge \min_z(z^2-(\mu_i+\mu_j)z)$ over its precise integer interval. Add these inequalities to $m\mu\cdot d$ with the relevant group totals d above. The following listed rational weights certify the numerical lower bounds without running an optimizer.
```
 m    337 bound     337 μ                 020 bound      020 μ
 1      24          1/2,1/2,1/2            9           1/2,0,-1/2
 2      48          1/2,1/2,1/2           30           3/2,-1/2,-1/2
 3     108          5/2,1/2,1/2           51           3/2,-1/2,-1/2
 4     180          5/2,1/2,1/2           72           3/2,-1/2,-1/2
 5     276          7/2,3/2,-1/2         111           5/2,1/2,-3/2
 6     384          9/2,1/2,1/2          150           5/2,1/2,-3/2
 7     528          11/2,3/2,-1/2        189           5/2,1/2,-3/2
 8     672          11/2,3/2,-1/2        240           7/2,1/2,-3/2
```
These are lower bounds from necessary edge-value classes, not assertions of physical attainability. For a 020 triple the lower bound 51 gives $Q_F\ge5\binom32+(51-3\cdot15)/2=18$; for a 337 triple the bound 108 gives $Q_B\ge11\binom32+(108-3\cdot26)/2=48$.

The [standard-library checker](verify.py) verifies all sixteen exact integer-envelope inequalities.


## Physical mixed angles on an occupied common seed

Take f of type 020 and b of type 337 with the stated common seed; write d=f·b. The charge-two field u=b+f−d_p has squared norm 40+2d and vanishes on N(p), with u_p=−1. Consequently d≥−9 by its signed sum. At d=−9 it is −1 on a 22-coclique containing p. At d=−8 its norm 24 is excluded by the established charge-two norm-24 impossibility in [short-shell classification](../../unpublished-neighbor-sieve/short-shell-moments.md). At d=−7,−6,−5 this is respectively a true 226, 228, 230: these three shells are always unit (ibid.).

For the opposite inequality put h=b−f and v=D_O−h+d_p. The vector v has charge two; its closed-star values are −1 at p, +1 on O, −1 on A, zero on B. We have ||D_O+d_p||²=99 and h·(D_O+d_p)=58, so ||v||²=40−2d. Its four positive sites alone force squared norm plus signed sum at least eight, hence d≤5. At d=5 it gives another true230. In particular, with no228 and no230 the only remaining physical mixed inner products are
```
            −9, −7, −4, −3, −2, −1, 0, 1, 2, 3, 4.
```

**Additional rank-38 common-extension restriction.** Assume these two fields are eligible in one maximal extension with anisotropic residual plane (H^\perp/H) over F7 as defined in the marked lattice reduction. The centered 337 has squared norm 26, the neutral 020 has norm 20, and the centered mutual product is still d. Their reduced diagonal entries are 5,6. The pair Gram determinant is (2-d^2) in F7. A nondegenerate Gram of two vectors in the anisotropic plane has square determinant since −1 is nonsquare. For d≡±2 the determinant is 5, a nonzero nonsquare, so these two residues do not occur. The residues ±3 make the determinant zero and are not eliminated by this argument. Thus common eligibility additionally excludes d≡2,5 and in particular the mixed-coclique extreme d=−9. No assertion of coeligibility is made for an arbitrary pair of fields sharing only a physical star.

## Additional equality geometry for three 337s

Suppose the three pairs have inner product sum 48. At a far site incident with at least one O seat, the aggregate has negative occupancy exactly the tiers above; at a far site incident with no O, the only possible repeated negative occupancy is at the second positive of the third field. Let r_ij denote the number of far sites touching O that are negative in both i,j. Then Σ r_ij=18. If q_i denotes the second positive of field i, write ε_ij=1 if q_i is negative in field j, and let t_k=1 if the third root q_k is negative in fields i and j. Then
```
            <b_i,b_j> = 11 + r_ij + t_k − ε_ij − ε_ji .
```
In particular no pair can have inner product 30. Otherwise the difference is a genuine neutral norm14 and its two opposite-sign conflicts both vanish, since the field is unit. The identity then forces r_ij=18 and t_k=1. All six OO seats are negative in the pair i,j only, as are all twelve double-negative one-O sites (the equality relation b=12−2a now has a=0). The third field needs 24 negative incidences to O seats, and uses precisely the remaining 24 single-negative one-O sites. Thus b_i,b_j agree at every far site incident to O. Both p and its four O neighbors then have exterior height zero in the norm14 difference, whereas height-zero sites of a Fano difference are independent (see [Fano fibers](../2026-12-21-337-fano-switch-fibres.md)). This is impossible.

There is a related rank-free norm16 observation: its height-zero induced graph has maximum degree three. Indeed there are eight height-two sites and no larger heights (see [height bound for norm 16](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md)). A height-zero vertex p with a height-zero neighbors has a+2 height-two neighbors, since the heights on N(p) sum to sixteen. If a≥4, each height-zero neighbor x of p needs at least three height-two neighbors and shares at most one with p, so it must see both of the at most two height-two sites outside N(p). Two such x would share those two sites and p, contradicting μ=2. Consequently an equality-triple pair with inner product 29 has r_ij≤17: otherwise its norm16 difference would place p and the four O neighbors all at height zero. In fact it must then have r_ij=17, t_k=1 and neither opposite conflict. The other two pairs have inner products 9 and 10 and are mutually opposite at their respective two second roots. This last conclusion uses only the equality profile and the displayed pair identity.

**Rank-38 common-extension equality refinement.** In one common maximal extension, the three centered Gram entries are 5 on the diagonal and (q_{ij}-11) off it. Their determinant is zero, their two-row principal determinants are squares or zero, and $\sum q_{ij}\equiv48\pmod7$. These three tests on F7 force the residue triples ({1,1,4}) or ({2,2,2}) for the *physical* inner products. On the face lacking 018, 024, 026 and 121, inner products 28,25,24 are forbidden by the neutral differences of norm 18,24,26 respectively (a raw026 with a double produces true121). Using q≥9 from the two-field integer bound and q≤29 above leaves the unordered integer triples
```
        (11,15,22), (15,15,18), (9,16,23), (16,16,16).
```
This final step says nothing about three fields in different extensions or with inner-product sum greater than 48.
