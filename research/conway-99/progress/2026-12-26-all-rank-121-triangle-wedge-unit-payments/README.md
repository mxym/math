# Triangle wedges of 121 directions must pay for real unit fields

Zhang, Yongxian

At each physical graph triangle i,j,k count a pair of actual projective centered 121 directions on ij,ik (different edges). Let Q_r be the whole-graph count of these pairs over all shared roots and triangles with absolute ordinary product r. The [physical triangle-frame and marked inverse theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-121-triangle-dark-nine/README.md) proves 0≤r≤5. Write U_t for the population of genuine signed-unit fields of type t, and L_t for genuine unoriented neutral lines. Then at all ranks:

* 2Q₅ ≤ 3U₁₂₃, and 2Q₄ ≤ 3U₁₂₅, without any absence assumption. In particular, without a true 125 there are **no angle-four wedges**.
* In the absence of actual 018 **or** actual 226, 2Q₃ ≤ 4U₁₂₇.
* In the absence of actual 020 **or** actual 228, 2Q₂ ≤ 4U₁₂₉.
* In the absence of actual 022 **or** actual 230, 2Q₁ ≤ 5U₁₃₁.

These are separate actual inventory prices, not a proof that every triangle lacks several directions. In particular on a rank-38 no-018/no-026 eight-colour support also missing 125 and 228, the angle-four comparison is impossible and the true-127 and true-129 prices both apply.

## Real wing matching and absence of a double entry

Let W,Z be orientations of the two directions, chosen with W·Z=r (r>0). On the root triangle the centered directions vanish. Each has half-unit entries on its two exclusive twelve-site wings and full signed-unit values on six dark sites outside all three wings; for each direction the six darks comprise two signed triples, inducing a six-cycle. All of this is the cited triangle-frame theorem. The only common wing is the i-wing with six mate pairs. Each mate pair has one positive and one negative half-entry. Label the positive W tips 0,…,5 with their negative mates 6,…,11. Relabel the six axes so Z flips the first d pairs. The shared-wing contribution to W·Z is 3−d.

For each direction, its three positive darks partition the six negative tips into three two-sets; its three negative darks likewise pair up the six positive tips. Every such tip-pair already has i as a common neighbor, so it has a **unique other common neighbor**, its dark. Thus the shared darks of the two rays correspond exactly to edges common to the two signed matchings on the twelve tips. Write a,b for the numbers with respectively agreeing and opposite dark signs. Then r=3−d+a−b. The checker enumerates all 15² possible signed matching choices for each of W,Z for each d=0,…,6, an overcover of physical data. For r=5 the possible (d,a,b) are (0,2,0),(1,3,0). For r=4 they are (0,1,0),(1,2,0),(2,3,0). In both cases **there is no opposite-sign shared dark**.

The genuine integral charge-one fields supplied on the third edge are

    h₊=(d_j+d_k)/2+Z−W,     h₋=(d_j+d_k)/2−Z+W.

They are different, have square 33−2r and ordinary sum −11. Both take +1 at j,k and −1 at i. On the j- or k-exclusive wings their values are 0 or −1 and on the i-wing they are 0 or ±1. Thus jk is an **isolated edge on their positive sites**, and a double is possible only on an opposite-sign shared dark. In particular both fields are actual units for r=4,5.

## Other angles and the cost of a double

Any double in one low output has the opposite double in the other at the same dark site x. For a charge-one field h of square t=33−2r and value +2, the integral field h−d_x has charge zero and cost t−9. For the other low output with value −2, translating by +d_x gives a charge-two field of cost t−1. This uses h·d_x=7h_x+2 and d_x²=23. At r=3,2,1 the two results are, respectively, genuine (018,226), (020,228), (022,230). Indeed a nonzero neutral field of the displayed small squares cannot have a double: by station translation it would give a charge-one field of cost below 21. A charge-two field of cost q=26,28 or 30 cannot have a positive double (subtraction would give a charge-one field of cost ≤q+23−36<21), nor a negative double (addition would give a charge-three field of cost ≤q+23−20≤33 and ordinary sum −33; equality requires all entries 0 or −1 whereas the translated pivot is +1). At magnitude ≥3 in the latter case the upper bound is already strictly below 33. Hence these prices use true fields, not raw shell counts. The standard absolute floor 21 in charge one is an input as in the physical triangle-frame theorem. This proves the conditional signed-unit conclusions.

Finally each unoriented pair of rays gives two low outputs at its marked edge. For a fixed output and marked edge, its triangle cap fixes the third vertex and the cited physical inverse theorem gives at most one choice. In a signed-unit cost-(33−2r) charge-one field the positive shore has 11−r sites. Its isolated edges form a matching and there can be at most floor((11−r)/2). This proves the bounds without counting the same edge in several triangles. Even without an absence assumption that ensures true units, the weaker versions replacing U by the entire corresponding shell hold: the number of +1 sites is at most (t−11)/2 because ∑h_x(h_x+1)=t−11; use the same isolated-edge argument. We do not identify the low-field inventory with independent receipts from other constructions.

Run `python3 -B verify.py` (Python standard library). The complete matching enumeration checks 354,375 pairs.
