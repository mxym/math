# Four buckets at a signed square: a seven-source threshold and a global occupancy charge

Zhang, Yongxian

Take n distinct genuine 125 fields using one signed square of a possible SRG(99,14,1,2). No common clean gate is required. Write L for the sum of their unordered pairwise squared distances and s for the sum of their **signed** entries at the four ordinary triangle caps. Let e∈{0,1,2} count the edges induced by those four caps; only opposite caps can be adjacent.

**All-rank distance bound.** In the row corresponding to the actual e,
```
              A      B     C    D
e=0          7864   840   455  460
e=1          5532   840   455  330
e=2           640   168    91   40
          D L ≤ A n² − B n s − C s² .
```
Thus any seven mutually far sources (all distances ≥40) have s≤−1,−2,−3 respectively. If e=2, even a mutually far six requires s≤−2. For two clean negative gates all caps are zero, so seven double-clean sources have L≤836,820,784 respectively after taking account of even distances. **At least one pair is at distance ≤38 in every case.** For e=2, even six double-clean sources must have a short pair (L≤576<600). Only the net sum s=0 is needed for these numerical budgets.

**Physical four-bucket proof.** Use P, the two nonadjacent positive roots; M, the two nonadjacent negative gates; C, the four caps on the edges P×M; and R, the twenty remaining neighbors of M outside P∪C. The two M-neighborhoods meet exactly in P. Within a gate neighborhood, the two caps are matched to their respective positive roots, and the ten regular tips form five matched pairs. Between the two sets of twelve non-P tips, a cap has exactly one neighbor and a regular tip exactly two: count common neighbors with the opposite gate. A cap sees its own positive root among P; a regular tip sees neither. These facts give the directed adjacency sums on the disjoint buckets:
```
       P    M    C       R
P      0    4    4       0
M      4    0    4      20
C      4    4    2e      4−2e
R      0   20    4−2e   56+2e .
```
The last entry includes both five-pair matchings. Each individual field sums to two on the fourteen neighbors of either negative gate, already accounted for by P. Thus over all n fields the sums on P,M,C,R are 2n,−2n,s,−s.

Let k=(2,2,4,20)ᵀ, t=(2n,−2n,s,−s)ᵀ, u=t+nk/9 and E be the displayed adjacency matrix. For the −4 eigenspace the orthogonal projector is (27I−9A_graph+J)/63. The centered sum X=ΣY+n·1/9 belongs to this eigenspace. On the bucket indicators the numerator of the projector has Gram
```
G=27 diag(k)−9E+kkᵀ .
```
The omitted linear relation is genuine (a particular 4-by-4 model's rank is three), not an inverse assumption. Explicit rational columns v with Gv=u and fourth coordinate zero are:
```
e0  (16n/345+7s/414,  2n/1035+7s/414, n/69+13s/828, 0)
e1  (26n/495+7s/297,  4n/495+7s/297,  2n/99+13s/594,0)
e2  (n/15+7s/180,     n/45+7s/180,     n/30+13s/360, 0).
```
Projection using these linear combinations gives ||ΣY||²≥11n²/9+63 uᵀv. Subtract this from 25n² using the sum-of-distances identity to obtain the table. When s=0 the remaining squared radius per source is 1966/115, 922/55 or 16. These are rigorous relaxed radii; no existence or sharpness in the whole graph is asserted. Testing n=7 and, for e=2, n=6 against L≥20n(n−1) proves the thresholds (and with n=8 the net thresholds are at least 3,3,4 negative units).

**Cap entries versus distinct caps.** Let ρ_Q be the total number of actual negative entries at the four caps among all sources being counted at key Q (multiplicity across sources is allowed). Let κ_Q be the number of distinct caps having at least one such negative entry. A lower bound −s≥j requires at least j actual negative entries in the subset; it need not mean j *distinct* caps. By contrast, the earlier [rank-38 far-octet theorem](https://github.com/mxym/math/commit/8a8824b1820272763313c596d77970264c7cdb62) does force all four distinct caps if a far eight is present. At any rank no far nine is possible by that paper's separate nine-source argument.

Let H_Q join pairs of squared distance ≤38 in the complete family at Q. Write τ_Q for the minimum number of vertices whose removal meets every edge; the remaining n_Q−τ_Q vertices form a largest mutually far family. The same upper bounds on the available caps apply after deleting vertices. In rank 38 this proves
```
 n_Q−τ_Q ≤ 6 + [ρ_Q≥1+e_Q] + [κ_Q=4] − [e_Q=2 and ρ_Q<2].
```
For example if ρ_Q=0 the bound on that far family is six (five when e_Q=2), rather than seven. This is **not** an upper bound on n_Q alone when short pairs remain. The [all-rank cap theorem](https://github.com/mxym/math/commit/c2e808f2a672d0b5b9587addf348e638580d0cc2) gives a safe all-rank variant using [κ_Q≥3] in place of [κ_Q=4]; the seven-source and six-source tests themselves are already rank free.

**Combine with the actual 952 demand.** In the two no-230, positive-125 supports of the fourth rank-38 branch the earlier independent stock and two-key bounds give Σ_Q n_Q≥30,058 on the 4,158 signed keys. Write P_old=C_{≤28}+(C_{30}+C_{32}+C_{34}+C_{36}+C_{38})/2+κ_Q/4 for the previous [weighted-eight price](https://github.com/mxym/math/commit/559d131fd8dc0d2c3e3c271ba69559a28315a671), with C counting actual unordered pairs at this key. The displayed far-family bound gives a genuinely different price,
```
 P_new=τ_Q + [κ_Q=4] − [ρ_Q≤e_Q] − [e_Q=2 and ρ_Q<2].
 Σ_Q min(P_old,P_new) ≥ 30,058−7·4,158 = 952.
```
The minimum is taken **per key**. The price may be negative on a low-occupancy key; the summed inequality is still valid. Every cap-free key now contributes an additional unit of required short-pair/other-key payment (two when e=2). A full contradiction still needs a strict global upper bound for the joint ledger.

Finally, for whole-graph counting, Σ_Q e_Q equals **six times the number of actual unordered pairs of disjoint triangles with a perfect matching across them**. Off-diagonal edges between two disjoint triangles form a matching (else an internal edge has a second common neighbor). For a sign-key and an opposite-cap edge take the two corresponding disjoint cap triangles; their three crossing edges are exactly such a matching. Conversely select two of the three matching edges and the resulting quadrilateral has two opposite-diagonal labelings, giving 3·2 inverses per physical prism. No bound on the number of such prisms is assumed.

Run `python3 -IB verify.py` (standard library): it checks the physical incidence budgets, exact Gram columns and quadratic coefficients, all integer far thresholds and the piecewise cover accounting.