# An exact cost kernel for repeated mixed tickets from multiple ordinary 018 anchors

Zhang, Yongxian

Use the physical conventions from 71770d904bb61e224864799b6bdd4c6402670f47, with its original cross-root basis, its true rooted charge-two key (K,p), and the full untrimmed four-family ledger. This gives a stronger price depending on the actual number of 018 anchors, with a separate inequality at every cost. No new independence, rank or shell-absence assumption enters the geometric statements. An ordinary slot s=(p,Q) has m≥1 *actual distinct 018* anchors f (rank 38 gives m≤12). If it also has a 026, we may ignore this for this price; it cannot remove any key already in the 018 union. Choose the original anchor to be an 018 when present, otherwise any allowed member of the older baseline anchor pool. At one such slot fix any X of n actual 337s, e.g. those using the given endpoint in the fixed C. Different slots have disjoint rooted keys, as p and the four positive neighbors Q can be read from (K,p).

For any f,b at this slot write d_f=8+f·b and
```
K(f,b)=f−b+d_p+D_Q,         T=||K||²=54−2d_f.
```
The near coordinates contribute +1 to f·b. The eight far positives of f can contribute at worst −8 and the single far positive of b at worst −1; hence d_f≥0. All K are charge two with four positive singles. From ΣK=−22, Σ K_i(K_i+1)=T−22≥8. In particular **0≤d_f≤12**, retaining the possibility that K is nonunit. Common-slot distinct 018s have products 7,8,10 by the true dot-nine exclusion and angular classification (5a2730121d022222ec26fb07c5ef24ee497b7b47). Write r_fg=18−f·g∈{8,10,11}.

**Inverse cost kernel.** At a fixed occurrence (f,b), each alternative anchor g admits at most one other source c that yields the same rooted K: c=b−f+g. It has the requisite norm 37 exactly when (f−g)·b=r_fg, that is
```
 d_g(b)=d_f(b)−r_fg.
```
Here both costs on the right and left of the last equation are evaluated at the *same original b*. Whenever this holds, c is genuinely integral of charge three and norm 37. It is unit, not just a candidate for a longer shell. The station field d_i=(3I−A)e_i has value 3 at i, −1 on its fourteen neighbors, zero elsewhere, cost 23 and charge one. Here Σc=−33 and d_i·c=7c_i+6. If any c_i≥2, subtracting d_i gives charge two cost ≤20<22; c_i≤−3 similarly yields via addition charge four cost ≤30<44. For c_i=−2, the field c+d_i has charge four, cost 37+23+2(−8)=44 and value +1 at i; this contradicts Σ=−44, because equality in the coordinate-wise inequality x²≥−x requires every coordinate to be 0 or −1. It has the original correct near star because f−g vanishes on the closed star; it is therefore a genuine 337 in the same slot. This proves an **exact inverse test for all such 337s**, with no multiplicity beyond the physical alternative g. For a selected subset X it is exact on additionally testing c∈X; simply omitting that test gives the safe global denominator
```
q(f,b)=1 + #{g≠f : d_g(b)=d_f(b)−r_fg}.
```
Count each real reached key once by summing 1/(its actual multiplicity) over its occurrences. For any nonnegative weights w(T), the selected key union obeys
```
 Σ_selected (K,p) w(||K||²)
   ≥ Σ_s Σ_{b∈X_s} Σ_{f∈018(s)} w(54−2d_f(b))/q(f,b).
```
This is an exact equality if the selected unions and X both consist of *all* 337s and all 018 anchors at these slots. A 026-produced or otherwise independently priced key is not added again. The RHS can be inserted for physical costs using any nonnegative weights, including an indicator for one cost T or T≤46. Without actual product labels one may replace q by 1+h_{d−8}+h_{d−10}+h_{d−11} where h_j counts the given b's 018 anchors at d=j and is zero outside [0,12].

**A closed per-source factor.** Let ℓ be the number of the m actual anchors with d≤7 at b. Each of their keys is unique among all these 018 occurrences. Every higher-d occurrence can only have other representatives from anchors at this same b with d≤4 (because d_f≤12), so its denominator is at most 1+ℓ. In fact d=5,6,7 entries are unique and never serve as alternatives. At d=4 an anchor can serve as an alternative only to a d=12 occurrence with a true product-ten neighbor. Thus every b contributes at least
```
φ_m(ℓ) = ℓ+(m−ℓ)/(ℓ+1)=(ℓ²+m)/(ℓ+1)
```
to the total real key population (fractional contributions are to be summed before rounding). Taking the exact minimum over integers 0≤ℓ≤m gives, for m=1 through 12 respectively,
```
1, 3/2, 2, 5/2, 3, 10/3, 11/3, 4, 13/3, 14/3, 5, 21/4.
```
This does not assert that these factors can be attained on actual slots. It strengthens the earlier two-/three-anchor coefficient for m≥4 without requiring four affinely independent anchors. It applies separately on each short component if desired. One should use the maximum with the independent finite-n sphere/staircase lower price of 71770d90, not add both.

**Low-price inventory.** On the 018 component, cost T≤46 means d≥4, *not* d≤7. Let e=#d≤3 at b. The e expensive occurrences are necessarily unique; middle d=4..7 are unique too. Without the individual h_d we still get for that b a lower contribution to cheap tickets
```
min_{e≤x≤m, x integer} φ_m(x)−e .
```
Indeed put x=ℓ in the previous estimate and delete exactly e unique occurrences. If only e≤h is known, use the minimum with e=h (the minimum is nonincreasing in its allowed e, as is immediate by checking x=e or x>e, or by the formula). At e=0 all the reached tickets are cheap and every collision necessarily has d=12, cost 30, since an alternate would have d≥4 and r≥8. Such a collision can only use an actual dot-ten 018 pair against the same-slot actual r8 pair of 337s. In particular all non-30 costs are uniquely counted on this subfamily. The older unconditional global root caps for charge-two costs 30,32,...,46 in 2026-12-23-rank38-unrestricted-complementary-mixed-slot-prices/README.md are 1,1,3,5,8,12,15,18,22 per physical field. Thus the cost-resolved RHS has a genuine global shelf to compare against, and not only an abstract token count.

**Same-basis impact.** Let P_s be the maximum of (i) the sum of geometric P(a_s,n_{si}) of 71770d90 and (ii) the above unrestricted weight-one price, summing over the 018 anchors and actual basis endpoints X_s. Define Δ′=Σ_s(P_s−n_s) over the anchored slots, using (i) alone if no 018 is present. The actual many-anchor physical union M+ (including the original baseline's mixed keys) has cardinality at least M + Δ′, where M=Σ_s n_s is the original one-anchor cost. Different costs can instead be compared to their actual rooted charge-two stocks as indicated; do not count them a second time. Therefore the published full-domain bound using the very same original E≤27, N018,N026 and A strengthens to
```
877270(E≤27+M+) + 23492223 N018 + 1398176 N026 + 1754540 A
  ≥ 41761714828 + 877270 Δ′ .
```
This gives a real geometric surcharge for multiply anchored occupied endpoints, not a global numerical contradiction or a positive lower bound on their number.

Tiny independent constant replay:
```python
from fractions import Fraction as Q
def phi(m,l): return Q(l*l+m,l+1)
def cheap(m,e): return min(phi(m,l) for l in range(e,m+1))-e
assert [min(phi(m,l) for l in range(m+1)) for m in range(1,13)] == list(map(Q,('1','3/2','2','5/2','3','10/3','11/3','4','13/3','14/3','5','21/4')))
for m in range(1,13):
 for e in range(m):
  assert cheap(m,e)>=cheap(m,e+1)>=0
 for d in range(13):
  for r in (8,10,11):
   if d-r>=0:
    assert 0<=d-r<=4 and d>=8
    if d-r==4: assert (d,r)==(12,8)
```
