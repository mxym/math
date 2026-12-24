# A non-Fano collision floor for the 337 slot graph

Zhang, Yongxian

This is a refinement of the physical double-135 inverse (fcb4caa3). Let n=N026/2 count actual unoriented signed-unit norm-26 lines. For an oriented u let k(u) count actual one-common-positive distance-seven (ordinary half-distance) 337 pairs with blind common positive p whose double lift gives u=z−d_p. By the preceding proof there is at most one per root, and at p the field u is negative and isolated in its own shore. Distinct roots supply distinct Fanos; their blind sets I contain precisely seven positive, one negative (p) and seven zero stations of u. Each Fano support has two u-positive stations, one on each shore, and twelve u-zero stations. In particular all the Fano directions used are orthogonal to u.

Fix the direction of u. For each Fano pair its blind intersection is nonempty, since any two 7-subsets of the 13 positives meet. The exact intersection table in [the Fano support theorem](./2026-12-20-norm14-all-intersect-orthogonal-ten.md) and the orthogonal-endpoints refinement in [the no026 argument](./2026-12-21-fano-endpoint-injections/no026-fano-small.md) leave precisely the types with (blind overlap,absolute dot)=(2,2),(3,1),(5,4). In particular blind-overlap 3 at product two is not possible: the two actual supports there have size-two overlap. Write E3,E5 for the latter two unordered pair counts. Old [endpoint injections](./2026-12-21-fano-endpoint-injections/README.md) assign one distinct true 026 line (three edges per shore) to each E3 via a signed Fano difference, and two distinct true 026 lines (independent shores) to each E5 via aligned Hoffman endpoint differences. Each resulting line uniquely determines the unordered pair of source Fanos. The former outputs are orthogonal to u by bilinearity; both latter ones are orthogonal to u by the common endpoint evaluation +7 calculated previously. Thus the number of other actual perpendicular lines needed is at least E3+2E5. The sources for −u use an entirely different set of Fanos (their support meets only the negative shore of u), so their receipts do not reuse those for u.

**Extra true intersections on the zero shore.** Let e≤4 be the number of edges on either shore of u and k=k(u). For the 73 zero sites t write h(t)=|N(t)∩positive(u)|. Direct pair counting gives m=Σh=130−4e and Σh²≤b=286−22e: the positives see 2e same-shore incidences, and negative stations have 4+d_own positive neighbors each. The total common-neighbor count for positive pairs is 156−e. Subtracting the sign-shore contributions gives Σ_binom(h,2)=78−9e−Σ_signed binom(d_own,2). For any source, the I-set is independent and its neighbor count is three at each active outsider and zero on I and both Fano shores. Exactly four positives of u are active outsiders, since seven are blind and two on the support. Thus Σ_{v∈I}|N(v)∩positive(u)|=12. The negative root alone uses four, so the seven zero sites of I have total h≤8.

Let g(t) be the number of sources for which t is one of those seven blind zeros. Then Σg=7k and Σhg≤8k. Orthogonally projecting g onto the constant function and the centered h gives
```
Σg² ≥ k² [49/73 + (7m−8·73)²/(73(73b−m²))].
```
Here 7m>8·73 and the denominator is positive in all five cases. Hence the sum of mutual blind intersections on the zero shore is at least Q0(k), the ceiling of (this lower bound minus 7k)/2 maximized with zero, minimizing first over possible e. Since k negative vertices are isolated, one needs e≤binom(13−k,2). On the positive shore the corresponding sum is at least J(k), obtained by distributing 7k incidences as equally as possible among thirteen sites. The k roots are distinct, so the complete blind-intersection count is at least J(k)+Q0(k), and at most 2 binom(k,2)+E3+3E5. It follows that at least
```
P(k)=max(0,ceil(2(J(k)+Q0(k)−2 binom(k,2))/3))
```
other perpendicular 026 lines are required. Write k+,k− for both signs of one actual axis. By the disjointness of their receipts,
```
P(k+)+P(k−) ≤ n−1.
```
This is a physical perpendicularity constraint; using n−1 is just a scalar relaxation. It does not add separately paid receipts across unrelated axes.

**Connecting to the actual collision demand.** In each of the 55,440 slots (p,Q) retain only the true 337 records; build any spanning tree on the fields present at each nonempty slot. The [four-family count](./2026-12-23-rank38-four-family-overlap-2986/README.md) gives ≥2B−D records, where D≤4N026 is the number of lost 337 root records via the bad-triangle transport (one may instead keep the smaller actual D). There are ≥2B−D−55440 marked tree edges. A distance-seven edge with identical positive pair cannot occur in a slot: its true-121 midpoint has both Hoffman endpoints avoiding both positives by the [common-pair theorem](./2026-12-20-conway-337-common-pair-midpoint/README.md), so each positive is active and sees nonzero difference entries; equal slots would force the difference to vanish on its whole neighborhood. Any other distance-seven edge has one common positive, and equal slots force it blind. Thus it is one of the double-lift pairs just bounded. Its only possible root is this shared positive, and that root determines its slot, so it is charged at most once across all trees. Define C(n)=max{i+j: 0≤i,j≤13, P(i)+P(j)≤n−1}, with C(0)=0. The number of actual non-seven half-distance edges in these slot trees (marked by their common slot) obeys
```
E_other ≥ max(0,2B−D−55440−n C(n)).
```
For fixed B=50000, N026=8 (conditional values), this forces ≥44508 distinct slot-marked edges of other lengths, compared to 44424 from the same tree count with the former raw 13N026 payment. If N026=2 the bounds are 44548 versus 44526. In pure rank 38, B≥89608, D=0 and n=0 leave ≥123776 non-seven marked edges with no negative-triangle restriction (the vanishing of blind r7 there was available previously). This is a lower bound on the *complement* of the Fano payments in actual 337 repeats, not on a new disjoint family of all-palette excess, and not an upper bound on R−B. A physical pair may be marked twice at its two common positives. No graph or full rank is eliminated here.

**Exact arithmetic replay.**
```python
from fractions import Fraction as F
from math import comb,ceil
P=[]
for k in range(14):
    q,r=divmod(7*k,13); J=(13-r)*comb(q,2)+r*comb(q+1,2)
    coeff=[]
    for e in range(5):
        if e>comb(13-k,2): continue
        m=130-4*e; b=286-22*e
        coeff.append(F(49,73)+F((7*m-8*73)**2,73*(73*b-m*m)))
    Q=max(0,ceil((k*k*min(coeff)-7*k)/2))
    P.append(max(0,ceil(F(2,3)*(J+Q-2*comb(k,2)))))
assert P==[0,0,0,2,4,8,12,19,29,41,55,70,88,107]
def C(n):
    return max((i+j for i in range(14) for j in range(14) if P[i]+P[j]<=n-1),default=0)
assert [C(n) for n in [0,1,2,3,4,5,10,20,40,50,108,160,215]]==[0,4,4,5,5,6,8,10,14,15,19,23,26]
for n,new,old in [(1,44548,44526),(4,44508,44424)]:
    assert 100000-8*n-55440-n*C(n)==new
    assert 100000-8*n-55440-26*n==old
assert 2*89608-55440==123776
print('PASS',P)
```
