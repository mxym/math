# No real 024 can own five orthogonal four-split families

Zhang, Yongxian

Let q be a true signed-unit neutral field of norm 24 in a hypothetical SRG(99,14,1,2). There do not exist five collections of four actual 018 decompositions q/2±t, with orientations of their centers such that the Gram within each collection is 14I−2J and the different collections are mutually orthogonal. **There is no rank or absent-shell hypothesis on this obstruction.** In particular it eliminates the unique maximum in [the rank-38 mixed-box histogram](https://github.com/mxym/math/commit/60325f9ac690710338b2c7cb2ed43960e610add3): on its face a fourfold residue is a real coherent −2 family and two full fibers are orthogonal. We use neither the old bound on the number of original axes nor any assertion of realization of the histogram.

**The residual station Gram.** Write P=(3I−A+J/9)/7 for the projection on the 44-dimensional real −4 space. Subtract its orthogonal projection onto q and the twenty real centers. They all lie in the −4 space, with t·q=0, so the remainder is PSD and annihilates q. Let R denote its matrix times 504. At any station p in supp(q) each t has entry ±1/2 since the split endpoints are unit. Write V_j for the sum of the four centers in collection j, and w(p)=(V_1(p),...,V_5(p)), an integer vector. Inverting the four-by-four block gives I/14+J/42. Thus

    R_pp=23−12||w(p)||².

It follows that w(p) is either zero (balanced) or a signed coordinate vector (unbalanced). For distinct support p,r, let d count the differing signs of their twenty half entries. Put K=w(p)·w(r), σ=q_p q_r and e=[p~r]. The same inverse gives

    R_pr=18d−172−21σ−72e−12K.

On a balanced row each of five groups has two plus signs, total ten. On an unbalanced row one group has one or three plus signs and the others still have two. Therefore d is even if both rows are of the same kind and odd otherwise. The two-point PSD condition R_pr²≤R_pp R_rr now yields the *complete necessary* table below (enumerate both e, all d of that parity). The columns are same and opposite q-shores.

| row pair | same | opposite |
|---|---|---|
| balanced, balanced | −13 or 23 | −7 |
| balanced, unbalanced | 5 | 11 |
| two unbalanced, different groups | impossible | −7 |
| two unbalanced, same signed coordinate | 11 | impossible |
| two unbalanced, opposite signed coordinate | −1 | 5 |

No assumption on adjacency between the stations enters the table.

In each shore all unbalanced stations, if any, consequently use just one group. Across shores they cannot use the same group: every cross pair in that group would have to have opposite signs, forcing one constant sign on the positive shore and the opposite sign on the negative shore, contrary to V_j·q=0. Thus, on either shore, its own unbalanced signs cancel in equal numbers, say m and m on one shore, h and h on the other. This includes zero unbalanced populations.

Represent R as an ordinary real Euclidean Gram. On a given shore its balanced vectors have squared norm 23; two distinct vectors (as opposed to station labels) then always have mutual product −13, since equality 23 identifies the vectors. At most two distinct vectors occur there, since three would have negative squared sum 3·23−6·13<0.

For an unbalanced station on the first shore, its sum of R entries on that shore, diagonal included, is 5(12−2m)+11m−m=60. Its sum against the other shore is 11(12−2h)−14h. The two must agree by Rq=0, so **m>0 implies h=2**. For a balanced station in a class of size a, the same row-sum identity reads

    23a−13(12−2m−a)+10m=−7(12−2h)+22h,

hence a=2−m+h. If either shore has an unbalanced station, the mutual implication forces m=h=2: that leaves eight balanced stations on each shore but at most two classes of size two. If neither shore does, all twelve are balanced and still at most two classes of size two. This rules out every possibility and proves the obstruction.

**Scoped consequence.** At rank 38 with raw 016, raw 026 and 337 absent, the preceding published exact histogram had ceiling 30u uniquely at these five full mutually orthogonal fibers; the ceiling outside that histogram was 21418957/720077. Substitution in the same original global price, using E8≥1772, now gives **L024≥402** unoriented physical axes. This still does not exclude the whole face and no comparable bound is inferred in other ranks from the local obstruction alone.

Replay: `python3 -I verify.py` (standard library).
