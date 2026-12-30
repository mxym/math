# A Fano and the native Hoffman anchor: full triangles or 71 actual 228 fields

Zhang, Yongxian

Suppose the [one-native-Hoffman branch](../2026-12-30-first-native-hoffman-dichotomy/) holds: rank 38, genuine 018 present, 016 and genuine 020, 024, 026 and 226 absent, and exactly one native 22-coclique C. Suppose an actual Fano field F is present. If there is no genuine 228, **at least 21 physical triangles meeting C have all three edges occupied by 121s**. Without assuming 228 absent, if no such full triangle meets C, **at least 71 distinct unoriented genuine 018s have absolute product five with F, and at least 71 distinct genuine 228s have an independent positive triple**. This removes the entire simultaneous subcase Fano present / no genuine 228 / no full triangle at C. It does not exclude the whole native-C branch.

**Anchors.** Write F=1_A−1_B. Its two intrinsic Hoffman sets are H₊=A∪W,H₋=B∪W, on the 15 blind sites W and its 7+7 support S. Their neighborhoods obey 1_{H₊}+1_{H₋}=(3I−Adj)1_S+2·1, by the [rank-free Fano pair description](../2026-12-29-hoffman-fano-pair/). In centered finite discriminant classes their sum is zero (the right hand side is a sum of centered station directions). If C equaled an endpoint, their difference F would therefore be original-native, contrary to the rank-38 equation C014=0. For this different native C, its product with F is divisible by seven; the cited intersection table forces C to meet each endpoint in one (the only other possible differences have magnitude 2,3,4). These two sites lie one each in A,B. In particular F is orthogonal to the centered C. All 018s b are orthogonal to C on this branch (native product divisible by seven; the nonzero endpoint would produce a genuine 226).

Put t=b·F, u=sum_S b. The two endpoint sums are (7u±t)/2. We allow precisely the necessary absolute t list 0,1,2,5. Indeed orient so t≥0. For t≥3, b−F has neutral norm 32−2t. Norm 26 would force a genuine 026 by [the Fano/018 short-difference theorem](../2026-12-29-short-pair-026-ledger/); possible neutral norms 16,20,24 are unit, hence excluded; at t=7 the difference is itself an 018 with product 11 with b, forbidden by the [two-018 difference theorem](https://github.com/mxym/math/commit/57fc760e941b324f8fe14cc5aa97a1f606a75ed3); at t=9 a Fano would have product 5 with F, exceeding the universal four bound. Norms below 14 are impossible except zero, inapplicable for distinct norms. Any endpoint sum has absolute value at most 9: after orientation the charge-two translate b−1_H has norm 40−2|b(H)|, at least 22. Even u=±2 for |t|=0 or 2 would give endpoint sum of absolute value 7 or 8, hence a genuine 226 or a member of the empty charge-two norm-24 shell. Odd |u|≥3 would give an endpoint above 9. Parity therefore forces u=0 for even t and |u|=1 for odd t.

At |t|=5 the two absolute endpoint sums are 6 and 1. Orient b uniquely so the former is +6. The translate b−1_H has charge two, norm 28. A negative double could be shifted by its station to charge three norm 31<33 (the marked station product is 7·(−2)+4=−10) (a value below −2 only improves the contradiction); a positive double is impossible even coordinatewise. Thus this is genuine 228. Its three positives are independent, being part of the positive shore of b. For the fixed F this output recovers b: at one endpoint inversion is direct; at opposite endpoints two preimages would differ by ±F, so would be two 018s of product 11. In particular the count m below requires m distinct physical 228s, not merely m marked payments.

**Joint variance.** Work in the 43 real dimensions of the −4 space perpendicular to the centered C. Let U be the centered sum of H₊,H₋, further projected perpendicular to C. From endpoint sizes and intersections, before this projection the squared norms of the sum and C are 490/9 and 154/9, and their product is −70/9. Hence ||U||²=560/11 and F⊥U. Each 018 b has b·U=7u. For the frame M=Σ bbᵀ, one representative per unoriented 018, put N=#018 and m=#{b: |t|=5}. Write c=120/539 and define A=P_F+cP_U for the two orthogonal line projections. Summing the four types yields
~~~
tr(M A) = Σ(t²/14+c·77u²/80) ≤ 2N/7+12m/7.
~~~
Take centered operators on the 43-space. Put k=(1+c)18/43−2/7, d=1+c²−(1+c)²/43. Cauchy gives the actual inventory constraint
~~~
W43=324N+2Σ j²a_j−324N²/43 ≥ max(0,kN−12m/7)²/d .
~~~
This uses only one actual Fano, never an average over hypothetical parents.

**Integer price.** The 129 stored rational multipliers give an exact identity
~~~
g=q + ω(W43−k² N²/d) + nonnegative terms,
q=267608698755236125082535935/239055583347920995525047,   ω>0,
~~~
in every original coordinate. None of those other terms requires 228 absent or constrains m. All raw 026 fields remain in the original cone. If m=0 this gives even g≥1120; the [physical triangle partition](../2026-12-30-hoffman-inner-triangle-frame/) gives at least g/2−539≥21 full triangles meeting C. If m≤70 then k·1959>12m/7. Apply the displayed variance, N≤2078, to obtain g≥q−(ω/d)[2k·2078·12m/7−(12m/7)²]>1078 for all 71 integers m=0,...,70, inconsistent with no full triangle. This is an either/or statement, not an added count of two independently optimized quantities.

Run python3 -IB verify.py from the cited repository checkout. For a detached source copy the argument order is the original first-native-hoffman-dichotomy verify.py (with its sibling helpers), atlas.zip, base verifier, three-stock check.py, station archive and signed 337 flags generator. No optimizer, approximate eigenvalue or saved LP cone is involved.
