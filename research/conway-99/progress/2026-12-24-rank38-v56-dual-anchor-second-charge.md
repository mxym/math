# A second charge on the distinct five / fourteen mate outputs when either polarity has a neutral anchor

Zhang, Yongxian

Use **exactly** the V5 and V6 representatives of 5c9fd2e, including their eight or four cross triples and their designated five-source choices; this is not the family of all arbitrary five-tuples. At source slot s=(p,Q), Y_s is the corresponding set of 5 distinct (V5) or 14 distinct (V6) actual integral charge-three W. All have the actual mate boundary at t=s*=(p,M), and 35≤τ=W²≤49. The transversals have τ≤41; a designated five whose two intact radii total ≥24 also has τ≤41. Thus y_s(41)=#{W∈Y_s:τ≤41} is ≥4 or 8 respectively plus the individual eligible designated fives from the fixed representative choice. Distinct fields at these cutoffs are the very same outputs whose native I_t stock was already charged, not new I_t.

For any true neutral anchor f of norm 2v (v=8,9,13) at **either** s or t, map each W to a rooted charge-two ticket *of polarity t*. For f at s set G=f+W−d_p (a274de60). For f at t set K'=f−W+d_p+D_M. Each has p=-1, positive neighbor quartet M, corresponding negative neighbors Q and six near zero neighbors, so its (field,p) recovers t. For fixed f the map is injective in W; for multiple anchors in a selected nonempty pool F and nonempty subset Y of outputs, the full set of sums/differences has at least |F|+|Y|−1 elements by the additive staircase, independently for either input side.

**Two cost cutoffs, not one.** The two charges satisfy
```
||G||²  = 2v+τ−17+2 f·W ≤ 4v+2τ−50  (opposite f at s),
||K'||² = 2v+τ−17−2 f·W ≤ 4v+2τ−56  (aligned f at t).
```
For the second identity use (d_p+D_M)²=99, W·(d_p+D_M)=37, f·(d_p+D_M)=−21. For G the near dot is 5; for K' it is 1. Even at τ>41 W need not be unit. Its remote positive mass plus its excess remote negative mass beyond one unit per negative site is at most (τ−35)/2, by the signed sum −33, the positive root and Σ|W|( |W|−1). Therefore the far dot is at most v−4+(τ−35)/2 or at least −(v−1)−(τ−35)/2, respectively, proving both cost bounds. The new orientation t thus gives a member of the very same genuine j_T shelf already used for K at t.
```
                opposite f at s      aligned f at t
   v=8, τ≤41          64                  58
   v=9, τ≤41          68                  62
   v=13,τ≤41          84                  78
   v=8, τ≤49          80                  74
   v=9, τ≤49          84                  78
   v=13,τ≤49         100                  94
```
For example one aligned 018 at t with V6 at s forces ≥14 distinct rooted j at t of cost ≤78, of which ≥8 plus the appropriate designated fives have cost ≤62. A second eligible aligned anchor raises the two guaranteed counts by one; an opposite anchor supplies a competing (not automatically disjoint) lower bound. For actual Y and known grades the costs can of course be filtered exactly before invoking the restricted rectangle or collision estimates where applicable. In particular the Hamming estimates of a274de60 are only for their actual transversal family, not between arbitrary designated fives and transversals.

**One total physical shelf.** At each threshold L and in each polarity t, maximize the previously proved direct K_t(L), the old transversal return from t*, the new bound from Y_(t*) and anchors in t, and its bound from Y_(t*) and anchors in t*. For the last two terms maximize over any u with y_s(u)>0 and over the actual eligible anchor subpool obeying the appropriate displayed cost cutoff. Use |F|+y_s(u)−1 if both are nonempty, zero otherwise. Summing these pointwise maxima over t gives a lower bound on Σ_(even T≤L) j_T. This procedure counts each polarity once; do **not** sum the two anchor-side estimates, or count an I_t output as if disjoint from a j_T ticket. In particular a charge-two field obtained in this step may already have paid an earlier mixed slot of that same polarity. If using the original C-basis in M, compare the resulting maxima with its same-polarity n_t^0; this is a difference of a new lower bound and the original cost, not an additional independent stock.

**Projected numerical effect and its limitation.** Match the 55,440 possible slots in 27,720 unordered mate pairs, which have no fixed points. Let U be the number of ordered slots s for which neither s nor s* has any retained neutral anchor. If O_N is the union of occupied neutral slots then U≤55,440−2ceil(O_N/2). Thus with the all-graph bound of e70c169f one may use U* = 55,440−2ceil((8N016+O018*)/2) instead. A retained 026 is enough even where no 016 or 018 occurs. Let V_j^A count actual Vj slots with at least one anchor on either polarity. At threshold L=100 at least 5V5^A+14V6^A rooted j tickets are forced by this rule alone across their different mate polarities. In particular the coarser rigorous lower bound is
```
  Σ_(even T≤100) j_T ≥ 5(V5+V6−U)_+ + 9(V6−U)_+ .
```
The input for the first term is the unavoidable count of covered V5/V6 slots, and V6 alone needs nine further tickets beyond the common five. Likewise at 84 one gets 4(V5+V6−U)_+ + 4(V6−U)_+, and can retain all counted J24 in covered slots for stronger prices. Thresholds fall to ≤84 / ≤68 (for τ≤49 / ≤41 respectively) on the subcollection with a small neutral anchor on at least one polarity. One can partition the actual slot family by its cheaper anchor type or orientation and apply the appropriate rows; do not replace the worst-case v=13 by 9 on an all-026 pair.

This global projection can be **zero** even with a nonzero native surcharge and many distinct short-or-mixed baseline receipts. For example take the explicitly illustrative counts N018=2200, L016=500 of e70c169f: O018* =1872, N016=1000, and the aggregate anchor bound is 9872, so U* =45,568. Without a separately forced V5+V6 above 45,568 (or physical evidence of actual overlaps) no positive uniform number follows from this aggregate-only substitution. This does not assert an actual graph realizing these counts or any such V-distribution. By contrast an individual anchored V6 has the pointwise 14/8 prices above whatever U* is. Even if all such slots were covered, a positive *increment over an unrelated same-polarity j-demand* requires the pointwise maximum to exceed the old bound somewhere. The 47,606 baseline is a distinct-receipt count, not a count of V5 and V6 slots, and cannot be inserted as V5+V6. These rows, the 335 transfer counts and the V6 neutral R reserve use the same actual designated forest / native stocks and do not claim a full rank-38 contradiction.

```python
def tariff(v,t,aligned): return 4*v+2*t-(56 if aligned else 50)
assert [(tariff(v,t,False),tariff(v,t,True)) for t in (41,49) for v in (8,9,13)]==[(64,58),(68,62),(84,78),(80,74),(84,78),(100,94)]
for a in range(13):
 for b in range(13):
  for u in range(30):
   best=min(5*(a-i)+14*(b-j) for i in range(a+1) for j in range(b+1) if i+j<=u)
   assert best==5*max(a+b-u,0)+9*max(b-u,0)
assert 55440-2*((8000+1872+1)//2)==45568
print('PASS mate cutoffs and projected physical costs')
```
