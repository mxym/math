# A six-mate frame forces two distinct original 446s, and seven integer boundaries disappear

**Zhang, Yongxian.** Suppose the 7-rank is 38, and no ordinary 016 or genuine 026, 121 or 230 exists. Let F count the unoriented Fano axes, N the unoriented genuine 018 axes. In this whole four-absence domain the necessary lower bounds for N are
```
F        0    1    2    3    4    5    6    7    8
old    705  703  700  698  696  693  691  688  686
new    706  704  701  698  697  694  692  689  686
```
In particular L+226 has **N≥704** (F≤1). No individual six-mate isomorphism type from the published seven-board catalogue is required to have been excluded. No global nonexistence conclusion follows.

## Two different pivots in every full frame

Work first with T=H=0, i.e. no original genuine 123 or original Hoffman 22-set. All field counts here are original, not sums across the other 344 extensions. In a fully matched pair counted by B₆ use the [seven-frame theorem](../2027-01-02-native339-seven-frames/README.md): cyclic rim roots 0,...,5; oriented 339s G,G′ with G positive on the evens and G′ on the odds. Each root i with its two exceptional tips is an actual triangle Tᵢ. Put D=3I−A, Sᵢ=D1_{Tᵢ}. The two partial adjacent tip blocks are normalized to 01 and 23; 12,34,45,50 are full. The three opposite blocks have exactly two tip edges. Same-color triangles are anticomplete and no tip sees any other rim root.

Let x and y be the exterior double contacts to {2,4} and {1,5} respectively. Each class has size one: the distance-two roots have a single common neighbor on the rim and one exterior, with no exterior triple contact. At both sites G=G′=−1. Neither site sees any of the twelve tips. Indeed a tip in group i, in the field in which it is negative, has exactly two negative neighbors. One is its mate; the other must share the opposite rim root i+3. The other common neighbor with that opposite root is already the matched opposite tip; all zero neighbors of that positive root are its two rim neighbors and its two tips, so no other zero neighbor can supply the second common neighbor. Thus x could see tips only at 1 and 5, y only at 2 and 4. But any tip at 1 already has root 1 and a matched tip at 2 as common neighbors with root 2; analogously use the full 45 block for tips at 5 versus root 4. For y interchange 1/2 and 4/5. An extra common neighbor is impossible.

The actual original charge-three fields
```
X=−G+2G′−1−S₁−S₃−S₅,   Y=2G−G′−1−S₀−S₂−S₄
```
have costs 39 and product 11. Indeed G²=G′²=39, G·G′=18, all eight charge-three masses are −33, and for the even/odd triangles G·Sᵢ=25/4, G′·Sᵢ=4/25. For i≠j, Sᵢ·Sⱼ=18−7e(Tᵢ,Tⱼ), and Sᵢ²=39. This Gram matrix or direct expansion gives the claimed products. By the blindness just proved, X(x)=Y(y)=−2 and X(y)=Y(x)=0. Adding the respective station column gives two original, genuine 446s X+dₓ and Y+dᵧ: for a charge-three cost-39 field at −2 this move has cost 39+23+2(−14+6)=46, and mass −44 with one positive at the pivot. The two units of excess over 44 are used by that positive, so every coordinate is a unit or zero and the positive is unique. Since x≠y the fields are different. Their product is 25−7[x~y], using dₓ·dᵧ=2−7[x~y]. We do not claim that different frames give different 446 pairs. For graph-wide Q=#original genuine 446s the safe consequence is **B₆>0 implies Q≥2**. The [five-mate fork](../2027-01-02-native339-five-matched-fork/README.md) gets the same payment in its four-prism alternative, not on *all* five-mate frames. Do not add the two sources as if their receipts were distinct.

## Six original prices and the integer boundary

Use the [previous 702 stock census](../2027-01-02-native339-702-stock-exclusion/README.md) with its definitions: U genuine unoriented original 028, Δ original 137 surplus, I original genuine 339s with independent positive triple, K original genuine 236. Each old row admits an integer B₆=b and interval for I. If b>0 and Q<2 discard that row. Four rational supports bound K,−K,Q,−Q, and two further supports lower-bound N in terms of F,U,Δ,I,Q,K; exact anchored coefficients are in `affine.py`. The nonzero multiplier on the extra discovery equation U024=0 in the last support is **positive** (+46916612/5325047). Retaining its term times the nonnegative genuine 024 stock strengthens the lower bound, so dropping the term is valid even if 024 is present. Similarly the discovery restriction F≤1, when used, is restored as its signed affine F-term. No K parity, no upper threshold on F in an affine support, and no floating-point gate enter the calculation.

For the moment rows the original 137 positive-single histograms hᵢ are those in the 702 theorem. In addition to the zero-th moment, the full-domain three-point rows here use
```
Σ binom(i,3) hᵢ = 98406 a1490 +49896 a1746 +8316 a2676 +231 a3638 .
```
These are the four induced shapes of an unordered positive-single triple (empty, single edge, path, triangle), with the graph-wide multiplicities: there are 231 triangles since λ=1; 8316 three-point paths by rooted wedges minus triangles; 49896 single-edge triples by the residual edge incidences; the remaining 98406 are independent. The original coefficients aᵢ denote the respective normalized marks of a 137. Together with its published exact h₈,...,h₁₃ and T=H=0 this is an equality, not a slack numerical constraint. The verifier checks all 221 affine coefficients against six signed price supports, 403 multipliers total.

At F=1,N=703 the old 180 b-marked bins give 205 integer I instances, of which 118 survive the two-pivot test. Only 15 integer K instances survive the four range bounds. The first N price leaves 5; the second leaves none. The other six newly excluded endpoints use exactly the same logic. The T>0 lower bounds already proved by the [positive-path theorem](../2027-01-02-native123-path-surplus/README.md) exceed each excluded endpoint. A single H costs 1764172 in the original budget 21700N−14992136−25064(2−2F), higher than any tested budget. Hence the table is unconditional within the stated four-absence domain. Nonzero residuals at the next integers are only allowed by these filters, not graph constructions.

**Replay (Python standard library only):**
```
python3 -IB pivots.py
python3 -IB verify.py /path/to/rank38-four-families.zip ../2027-01-01-native236-odd-stock/rows.py
python3 -IB census.py
```
The archive is the hash-checked original source of the 702 bound. The census reads the adjacent published 702, 446 cap-deficit, no-three-leaf-prisms, and Gram-interval census scripts; if renamed, give the four full script paths in that order. All comparisons use unbounded integers or exact fractions. The geometric checker includes all 2,048 labeled boards with the two specified partial block locations even before codegree or price pruning.
