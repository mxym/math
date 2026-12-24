# Three disjoint physical sumsets; a two-family frame improves the unrestricted rank-38 surplus

Zhang, Yongxian

Let a field be a physical integral field of a hypothetical SRG(99,14,1,2), not just a chart atom. Write F for either sign of a cost-14 Fano field and D for either sign of a true cost-16 neutral field. A line identifies the two signs. Put h=N014/2 and a=N016/2. In the physical Fano census let z=(z00,z02,z1,z2,z40,z42) count **ordered pairs of different lines** (first subscript absolute product, second subscript the published invisible-intersection type). Thus sum(z)=h(h−1). N018,N020,... count both signs of unit fields; G026,G028 are **raw** oriented inventories including nonunit fields.

## Every nonzero pair sum has a unique color multiset (rank free)

The three nonzero vector sets F+F, F+D and D+D are pairwise disjoint, signs unrestricted. F+F versus D+D is precisely the [mixed Sidon theorem](https://github.com/mxym/math/commit/03461eee1906c420099e0c999d6abc4d91810ca6), applied after rearrangement. For F+D versus D+D, rearrange to F=d1+d2+d3. The integers ti=F·di belong to ±{0,1,2,3,4,6} by the [signed mass theorem](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c), and sum to 14. The only possibilities, even allowing repeated terms, are (6,6,2),(6,4,4) up to order. Solving the three scalar equations gives di·dj=ti+tj−15, so in both cases some pair has product −7. Different D-lines have no such product and a single line gives only ±16. For F+D versus F+F the relation is D=f1+f2+f3. Now sum ti=D²=16 forces (6,6,4), where ti=D·fi. Again fi·fj=ti+tj−15. This would give −3 between two Fanos, impossible also for repeated lines by the [Fano table](../2026-12-21-fano-endpoint-injections/README.md). This is an identity of real fields, not a modular heuristic.

In any set V of true 337s, form the graph of all edges with half squared distance 7 or 8; their differences are F or D respectively. For two endpoints whose half squared distance r is at least 13 the number of common intermediate vertices is at most one, except at r=14,15,16 where it is at most two. Indeed the color multiset of the path is determined by the difference; F+F decompositions are unique up to order by the support table, F+D by mixed uniqueness, and D+D for cost 2r>24 by [the 016 capacity theorem](2026-12-24-rank38-016-joint-axis-and-frame.md). Once its two oriented summands are known, there are only the two orders. Both can have the intermediate of the same cost 37 only if the two steps are perpendicular (subtract the four equal squared norms). The exceptional half distances are exactly the three sums of the step half norms. This counts the whole two-color graph in the same V, not two independently optimized lists. In particular any simple four-cycle involving an F edge is an actual rectangle and must either use four F edges or alternate F,D (even when a diagonal has r<13: choose across the diagonal an F+F or mixed path; those decompositions alone are unique at every cost). No such statement is required for all-D four-cycles.

## Lost 016-axis capacity, on the actual axes

Use the [original 016 frame](2026-12-24-rank38-mixed-neutral-slope-and-47606.md): for an oriented choice d of each line let m(d) count its unordered 016 decompositions, with Tj the number of unordered distinct 016 line pairs at absolute product j. The baseline-one frame upper bound for tr(M_D²), M_D=Σddᵀ over one representative per D-line, is
```
a²+381a +3G028+8G026+15N024+84N022+413N020−158E20−4E22−83L28−4L27 =: U.
```
E20,E22 are the oriented same-shore edge sums. L28,L27 are only selected real unit high-root tickets, with at most two per paying line. For reference the proof prices 6T2+16T3 at raw 028 and 026, one decomposition per line; it prices 70T6+48T5+30T4 using the exact extra zero 16[Σ20 binom(m,2)−Σ22 binom(m,2)/2−2Σ24 binom(m,2)]. Resulting upper capacity per unoriented line is 826−316e at 020, 168−8e at 022, and 30 at 024, before paying selected long keys. Only e=0 lines can pay L28,L27, at most 166/8 per paying line respectively. For a foreign line m=0, its entire residual capacity is unused.

Let B_j count unordered physical Fano/016 line pairs of absolute angle j. For each positive j they have one unoriented near sum axis of norm 30−2j; different mixed pairs produce different axes, even after flipping signs. For j=3,4,6 the axis is unit by the charge-one cost-21 floor: a double shifted by its signed station would give cost ≤19. Thus 2B6≤N018. For j=1,2 the near sums can be nonunit, which is allowed by the two raw inventories. Every 022 has e≤2 (from the published zero-height identity). Its residual capacity is at least 152 even if it could pay L27: if e=0 its total long deduction is ≤8, and if e>0 it pays nothing. The new disjointness therefore subtracts **at least** 6B1+16B2+30B3+152B4 from U. Note these B_j are *unoriented* and are not z_j.

The nonzero Fano pair sums are now a third disjoint source of unused lines. Every nonorthogonal Fano pair gives a near axis; an orthogonal pair gives two distinct unoriented cost-28 axes, both disjoint from every other such input by Fano sum uniqueness. Thus the frame loses another
```
Φ = 6(z00+z02)+8z1+15z2+255z40+413z42 .
```
At cost 20 a Fano angle-4 difference has e=1 (u=0) or e=0 (u=2); it can never pay L28. Outside both supports a zero has at most two neighbors on either difference shore, since each Fano has exterior height at most one. The other zeros are the four canceled square vertices, each of height 4−2=2 (each has two of the four opposite neighbors inside the shared square). Neither reaches the mandatory height four. Thus the correct raw prices are 510 or 826 per physical line, i.e. 255 or 413 per ordered Fano pair. At cost 24 the price is 30 per physical line, at 26 the raw price is 16. At cost 28 the number of physical lines consumed is exactly z00+z02, not half that count. In particular
```
tr(M_D²) ≤ U−Φ−6B1−16B2−30B3−152B4.                 (1)
```
All deductions are disjoint by the preceding color theorem. Independently 2T6+L28+5z40+7z42≤7N020−2E20, 2T4+5z2≤5N024 and 2T3+z1≤G026 (the corresponding pure-axis capacities). A Fano angle-two difference also cannot pay L26: its two canceled vertices are adjacent by the [angle-two theorem](2026-12-21-fano-angle-two-share-edge.md), hence height three; other zeros have height ≤2. It has e=2, so its two oriented occurrences have to be deducted from the appropriate e=2 term in the published directed L26 supply. These are alternative/compatible inequalities, not additive independent stock.

## A true two-family moment; all native-rank-38 candidates

Put M_F=Σffᵀ over one representative of each Fano line. For 0≤λ≤5/3 the rank-44 real eigenspace gives
```
(16a+14λh)²/44 ≤ tr((M_D+λM_F)²)
  = tr(M_D²)+2λΣ_j j²B_j + λ²[196h+z1+4z2+16(z40+z42)].
```
In (1) the costs 6,16,30,152 pay for 2λj² at j=1,2,3,4. Only the angle six contribution remains: 72λB6≤36λN018. Subtracting the a² already in U and completing the square,
```
(16a+14λh)²/44 − a²
  = (53/11)(a+56λh/53)² − (49/53)λ²h².
```
Use the single tangent x²≥2kx−k² on x=a+56λh/53; retaining the negative term here is essential. Replace h² by h+Σz. The original frame tangent at k now gains on its required side
```
J_k(λ) = [112kλ/11−(196+49/53)λ²]h −36λN018
         + Σ_{i} [c_i−(j_i²+49/53)λ²] z_i,
c=(6,6,8,15,255,413),  j=(0,0,1,2,4,4).
```
Use any λ independently as a supporting plane, including λ=0 which gives Φ. At k=775, λ=5/3, the h coefficient is 7348425/583 and the z coefficients in the displayed order are 1637/477,1637/477,422/159,70/53,33070/159,58192/159, all positive. In particular the six z variables may be eliminated by using their sum: J≥(7348425/583)h+(70/53)h(h−1)−60N018. This strengthens the necessary conditions even when the individual angles of the Fano population have not been determined.

In the [unrestricted 138-coordinate surplus proof](2026-12-24-rank38-mixed-neutral-slope-and-47606.md) the frame tangent has rational multiplier 88/87727 and the final scaling is 438635. Thus the precise same proof, same graph, same permitted keys gives for every λ in the interval
```
438635 (R−B)+2254317 N018 ≥ 10662315328 + P + 440 J_775(λ),
```
with the **entire** nonnegative old quantity P retained. The same increment works for the S-plane there. It is simultaneous with any original coverage increment that does not change the slot definition. In the original elimination to the ≤27 short-or-mixed receipt plane, additionally N020≥2ceil(J28/2)+z40+z42 since the Fano 020s pay no selected J28. Its original right-hand side increases by 1760 J_775(λ)+233128(z40+z42) on the same selected comparisons, without assuming a particular joint topology. Reusing a register of unused Fano axes is not spending it twice: one step prices actual DD decompositions, the other lower-bounds total N020 from its disjoint occupied subsets in the separate positive N020 term of the old certificate.

As exact integer examples, if N018=N026=0, the lower bounds on (R−B, E≤27+M), conditional on **at least** h=0,1,5,10,15,20 Fano lines, are respectively (24308,47606), (24321,47630), (24372,47732), (24435,47858), (24498,47985), (24562,48112). They follow even ignoring z40+z42 and all but the smallest z price. These are lower demands for the certified, fixed cross-root selection, not matching supply upper bounds. Fano-free candidates need not pay the new cross-family increment; the graph and rank 38 are not excluded.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cr
from math import ceil
A={0,1,2,3,4,6}; A |= {-x for x in A}
for n,want,forbidden in [(14,{(2,6,6),(4,4,6)},7),(16,{(4,6,6)},3)]:
    pats={u for u in cr(sorted(A),3) if sum(u)==n}
    assert pats==want
    assert all(any(abs(u[i]+u[j]-15)==forbidden
                   for j in range(3) for i in range(j)) for u in pats)
la=F(5,3); k=775; t=F(49,53)
assert all(2*la*j*j<=c for j,c in [(1,6),(2,16),(3,30),(4,152)])
coef=F(112*k,11)*la-(196+t)*la**2
z=[c-(j*j+t)*la**2 for j,c in zip([0,0,1,2,4,4],[6,6,8,15,255,413])]
assert coef==F(7348425,583) and min(z)==F(70,53)
assert F(88,87727)*438635==440
for h,out in zip([0,1,5,10,15,20],[(24308,47606),(24321,47630),(24372,47732),(24435,47858),(24498,47985),(24562,48112)]):
    J=coef*h+min(z)*h*(h-1)
    R=ceil((10662315328+440*J)/438635)
    B=min(2*ceil((10662315328+440*J+36520*r+58282*2*((r+1)//2))/438635)-r for r in range(1783))
    assert (R,B)==out
print('PASS three true colors; six prices; exact original tangent transfer; all 10698 high-stock cases.')
```
