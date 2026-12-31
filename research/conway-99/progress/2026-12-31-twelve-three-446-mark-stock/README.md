# Positive- and negative-type 446 inventories for the two-I-edge twelve-word mark

Zhang, Yongxian

As in the [companion three-positive theorem](../2026-12-31-twelve-three-two-I-edge-transfer/), a mark is (V,P,L), where V is its actual charge-four norm-46 transfer, P is the unordered three-element positive set of W, and L consists of the four endpoints of the two physical I-edges. Count *distinct marks*: a mark need not specify its full square or odd support.

Write P446,D446 for the numbers of charge-four norm-46 fields with, respectively, a positive singleton or a negative double. Each field has exactly one of these by its total defect ΣV(V+1)=2. Let T(+00) count the actual unordered (+,0,0) triangles summed over positive-type fields, and let T_D sum the numbers of unordered triangles on strictly negative vertices of the **negative-double type alone**. The distinct marks satisfy:

* Positive type: at most 180 P446 − 150 T(+00).
* Negative type: at most 1050 D446 − 15 T_D.

For the positive type restricted to its exceptional positive seeing all four I-ends, the bound is 20 P446 + 10 T(+00). For the negative type restricted to some positive seeing all four ends, the bound is 210 D446 − 3 T_D. In particular both smaller bounds apply to a P with an edge. The positive bills follow from the companion theorem (30 or 20+160): the unique positive of V has precisely two zero neighbors, so these are mates exactly when the field owns a (+,0,0) triangle. These use physical unordered triangle counts; we do not require T_D alone to be represented by a single original-coordinate row. Dropping this debit is safe.

**Complementary fields.** Fix a negative-type field V. Let d be its double, T=N(d), and B its 42 negative singletons. AV(d)=0, so T consists only of zeros. The 84 nonneighbors of d split into B and its 42-point zero complement A. Every remote vertex sees two T, hence twelve remote neighbors. In B it sees exactly four B; in A it sees eight B, by AV=−4V−8. Thus each half induces a four-regular graph with 84 internal edges. Define V*=−1−V−d_d, where d_d is the station field 3e_d−Ae_d. It is again −2 on d and zero on T, and interchanges A and B elsewhere. This fixed-point-free involution pairs the *whole* negative-type shell, not necessarily the fields that already have a square source.

Write τ_A,τ_B for the triangle counts on the two halves. At t in T the d-term −2 uses two units of AV(t)=−8, so t has six B and six A neighbors. They form six mate edges (the remaining one in N(t) joins d with the T-mate of t). The numbers of BB and AA edges in the six are equal. Let K sum the BB numbers over t in T. Since every B-edge has just one cap, the number capped in A is 84−3τ_B−K; exchanging the halves gives 84−3τ_A−K. The entire graph has 231 triangles: seven through d and exactly 14·6=84 others meeting T. Hence there are 140 remote triangles. Comparing the sum of the mixed-cap counts with 140−τ_A−τ_B gives

    K = 14 − τ_A − τ_B;     Σ(k_c : c in A) = 70 − 2τ_B + τ_A,

where k_c counts the complete B mate edges in N(c). In particular τ_A+τ_B≤14. These statements about any negative-double 446 do not use a four-direction source or a rank restriction.

**Mark capacities.** The companion theorem gives P⊂A (d is isolated in O) and all four ends in B (each has V=−1). The multiset of their four P-pair labels has multiplicities (2,2,0) or (2,1,1). With (2,2,0) a unique c in P sees all four ends. Its eight B-neighbors contain k_c≤4 complete B mate edges; the ends form two of these. Pair them by picking one station per edge modulo exchanging the two resulting pairs. Each pair is nonadjacent; its common neighbor other than c recovers one of the other two positives. There are at most 2·binom(k_c,2)≤3k_c possibilities at c.

With (2,1,1) there are exactly **two** c in P seeing three ends. At each, select and orient the unique I-edge (r,s) contained in N(c) in at most 2k_c ways so r carries the repeated P-pair. Choose the other station r′ on that repeated P-pair from the six remaining B-neighbors of c. The common neighbor of r,r′ other than c recovers the second positive a. The mate of r′ in N(a) recovers the fourth end t. The last positive is one of at most two common neighbors of s,t. There are at most 24k_c oriented marks per c; divide their sum by two for the two eligible centers. Together the cases give at most 15Σk_c per V, or 3Σk_c if all four ends share a positive center. On summing over the entire negative-double shell the involution gives Σ_V τ_A=Σ_V τ_B=T_D, proving the two stated bounds.

For the whole-shell triangle inequality and normalization see [the companion calculation](triangle-row.md). Run `python3 -IB verify.py && python3 -IB triangle_row.py` to reproduce the integer checks.
