# Three Fano pair inventories: finite monochromatic capacity, and disjoint physical payments with 016

Zhang, Yongxian

Let n be the number of genuine unoriented Fano (014) lines. Let L20,L24,T be the unoriented **signed-unit** 020,024,026 stocks, and b3,b4 the numbers of actual unordered 016-line pairs at the indicated absolute product. Define
```
A=L20,     B=L24−b4,     C=T−b3.
```
In rank 38 take h=8; in rank 40 take h=5. Then
```
A+B+C >= binom(n,2);
A+B, A+C, B+C >= h*binom(floor(n/h),2)+(n mod h)*floor(n/h).
```
No support assumption is made. In particular absence of any two stocks 020,024,026 implies at most h Fano lines. If 020 and 024 are absent, the result still permits Fano lines and 026 axes. These constraints are not graph exclusions.

**1. The three injections.** The [all-rank Fano contact table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) together with [no orthogonal Fano, including its Witt-extension corollary](../2026-12-24-no-orthogonal-fano/README.md) gives precisely the possibilities j=1,2,4 for the absolute product of two distinct lines, whose supports intersect in *exactly j* sites. Orient the product positive. Its difference has cost 28−2j and is signed-unit because all common signs agree. Thus the three colors pay T,L24,L20 respectively; no orientation factor occurs. No actual neutral axis is the sum/difference of two different unordered Fano pairs: orient it q and write the two splits q/2±u, q/2±v. The companion axes u±v are sums or differences of distinct Fanos, so each of the three axes has cost at least 20. But their costs sum to 4*14=56. Distinct pairs with a shared line would have to use its opposite orientations; the equations give q·x=14±(1,2,4)>0 for its endpoint, so its two signs cannot occur in splits of the same oriented q. This proves injectivity.

A cost-s axis shared by a Fano-pair split and an 016-pair split analogously has companions u±v of total cost 2(14+16)−s. They are sums or differences of a Fano and an 016. The [all-rank mixed terminal exclusion](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7) forbids their absolute product six, and any larger product would give neutral cost ≤16: product seven would give another true 016 whose product with the Fano is seven (cost16 signed-unit and the earlier physical bound |Fano.016|≤6 applies already), and larger products violate the same earlier bound. Thus each companion has cost at least 14+16−10=20. For s=24 or 26 the required total is <40, impossible. All 016 pairs counted by b4 and b3 generate distinct axes by the [016 Sidon theorem](../2026-12-24-all-016-sidon). Cost 24 is automatically signed-unit; at angle three the [physical 016-pair theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) makes the cost-26 difference signed-unit as well. This proves the three advertised capacities without double charging the two species.

**2. Monochromatic families.** Rank 38 (resp. 40) means the nondegenerate original residue space of the neutral lattice over F7 has dimension 6 (resp. 4); actual mod-seven scalar products factor through this space. All Fanos are isotropic there. On a family with the same absolute ordinary product j in {1,2,4}, divide its entire Gram matrix by j mod 7. The diagonal is zero and the off-diagonal is ±1. Its rank r is at most the dimension given above. No determinant, real positivity, or realizability assumption is needed in the following finite bound.

For a symmetric Gram matrix over F7 choose a nonsingular principal submatrix B of order equal to its rank r: the coordinate vectors span the quotient by its radical, so choose a basis from them. Change signs to make the first off-diagonal row positive. The (r−1 choose 2) entries remaining in B are independently tested at both signs (discard singular B). Orient each additional row to be positive against the first basis line. Its vector of products v with the basis lies in {1}×{±1}^(r−1), and necessarily vᵀB⁻¹v=0. Distinct additional rows require vᵀB⁻¹w=±1; in particular equal signatures cannot be repeated. The full set of extra rows must form a clique in this finite graph. This argument does not assume that the whole family's actual residue span is nondegenerate: the rank-r quotient is sufficient. For n>=2 we have r>=2 by the 2×2 principal minor.

The exact maximum total family across the basis tests at r=2,3,4,5,6 is respectively 2,3,5,6,8. The counts of labeled nonsingular first-row-normalized bases grouped by their largest total are:
```
r2: 2:1                    r3: 3:2
r4: 4:2,5:6                r5: 5:2,6:50
r6: 6:32,7:362,8:540
```
Run `python3 -IB verify.py` (standard library) to enumerate every basis and find its full graph clique maximum. The final bound uses every nonsingular tag, including determinant types not realizable in a particular ambient space. The entries above are finite necessary bounds, not existence assertions about real Fano families.

**3. Combining the colors.** Every color-specific graph on the n lines has clique number at most h. Turán's theorem applied to its complement count gives the stated lower bound for the sum of the *other two* color costs. For all Fano pairs each pair pays once.

**Mixed extension with 018.** A cost-26 Fano-pair axis also admitting a genuine 018-pair split has companions of total cost 2(14+18)−26=38. The all-rank upper bound for a Fano with an 018 is seven (eight was eliminated by the same mixed terminal, larger products give a neutral cost ≤14; at nine another Fano would have forbidden product five). Each companion therefore costs at least 18 and has even cost. They must have costs 18 and 20, forcing a genuine 020. Hence when there is no 020, a cost-26 Fano payment is also disjoint from every actual 018-split axis; this does not assert those 018 axes are all unit. Similarly cost 24 shared between a Fano pair and an 018 pair requires companions (18,22) or (20,20), and is forbidden when both 020 and 022 are absent. All costs 18,20,22 here are true signed-unit by the [charge-one short-shell bound](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e).
