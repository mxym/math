# Endpoint incidences in actual unit 026s, and the centered four-matching case

Zhang, Yongxian

Work on the selected rank-42 determinant-49, no-Fano, unique-extra-123 endpoint, with G333=412 and the native short-shell absences in the [two-axis proof](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). Let z be a genuine signed unit 026 on shores P,Q of thirteen. Assume both induced shores are matchings with m edges, each mono-sign edge capped in the other shore; this is automatic for the differences q−w of angle-nine true 022s considered here. Take R,S to be the respective sets of 2m matching endpoints and put α=E(R,S), the true **cross** incidence count. This is neither an exclusion of all such 026s nor a proof of the 412 endpoint.

| m | necessary values of α |
|---|---|
|0|0|
|1|0–2|
|2|3–8|
|3|10–18|
|4, with an actual blank center|**21–27**|

Every 2×2 block between one matched pair on each shore has at most two edges: any three would give one edge with two different common neighbors. Thus α≤2m². The total P–Q edge count is 52+2m, of which 10m touch R and 10m touch S (each endpoint has five cross neighbors). Hence E(P∖R,Q∖S)=52−18m+α≥0. Put D_R=Σd_i over R, and similarly for S. Then D_R²=D_S²=8m²+28m, D_R·D_S=8m²−7α, and (D_R−D_S)·z=28m. The genuine neutral field

    W=D_R−D_S−m z,      W²=14α+56m−30m²

cannot have positive norm below 22 or equal to 24. This proves the lower bounds, including α≥21 for m=4. At m=4 the actual charge-two field U=−D_R−D_S−2 has square 428−14α, forcing α≤28. At a blank center x it has value −2. If α=28 then U+d_x has charge three and square 39. Its value at x is +1; the sum of its values on the ten isolates I=(P∖R)∪(Q∖S) is (80−2α)−20=4. But all 339s have positive mass at most three, by ∑g_i(g_i+1)=6 (even without the full 339 classification). The sum on the eleven specified locations alone would be five. This excludes α=28. No claim that every integer in the displayed intervals is realizable is made.

## The real exterior partition when m=4 and x is blank

For the 73 exterior vertices define k(v)=|N(v)∩P|=|N(v)∩Q|. Counting distances to P gives Σk=130−4m, Σ binom(k,2)=78−9m and Σ(k−1)(k−2)/2=21−5m. In the four-matching case x alone uses the whole budget one, so all other exterior vertices have height 1 or 2: **30 low and 42 high**. A² at x gives 26 as the sum of the fourteen neighboring heights, so its neighborhood has two low and twelve high vertices. Identifying remote vertices with the nonpartner pairs of the fourteen labels N(x), P and Q are each simple graphs of maximum degree two, with the same two degree-one vertices and twelve degree-two vertices. Consequently each is **one path between those same endpoints plus vertex-disjoint cycles**, without assuming either path length.

Let t(v)=|N(v)∩(R∪S)|. At a low or high vertex of height k, the count of its high neighbors is 12−3k−t(v)+[v∼x]. This follows from the P two-walk equation: its shore neighbors contribute 4k+t(v), its outside neighbors contribute (14−2k)+#high−[v∼x], and their sum must be 26−k. For a matching endpoint with d opposite endpoints adjacent, the eight exterior neighbors split into d low and 8−d high. For an isolate with d opposite endpoints adjacent, its ten exterior neighbors split into d−2 low and 12−d high, so d≥2. Indeed at an endpoint the P two-walk total (using its own sign shore) is 37, whose shore contribution is 1+20+d; at an isolate it is 38, with shore contribution 16+d. Hence low sites have 2α adjacent matching endpoints counted with multiplicity. The three exterior edge counts are determined, not estimates:

    E(low,low)=43+α,   E(low,high)=272−2α,   E(high,high)=68+α,

where the first and last are undirected. These are equations on actual sites, not statements that the three parts form an equitable partition.

## Natural prices for the surviving 4/5 angle-nine interface

Let distinct true e=2 022s q,w of product 9 share the blank x. By [the 3/6 exclusion](https://github.com/mxym/math/commit/1485f1a36ae6ace5215da1d5b07dc749c137879c) orient so A=P_q∩P_w has size four and B=Q_q∩Q_w five. Write X,U and Y,V for the positive and negative exclusive sets in q,w order. Thus z=q−w has P=X∪V and Q=U∪Y. Suppose m=4. Set r=|R∩X|, s=|S∩Y|, b=r+s, d=r−s. These are the **actual endpoint subsets**, not just α. Then

    α ≥ max(21,20+|b−8|),
    5α+|1+6d| ≤149,      5α+|2+12d| ≤169,       α≤27.

Indeed W·q=7b−52 and W·w=7b−60, so the neutral fields W−q and W+w cost 14(α−b)−130 and 14(α+b)−354. Each is 10 modulo 14, so each has square at least 38 (the smaller candidates are negative, 10, or the absent 024). Also U·q=U·w=−7d. The sum of either q or w on the ten isolates I is 1−d. At x both vanish. For either sign ε, U+εq+d_x has charge three, square 453−14(α+εd), and sum on I∪{x} equal to 61−2α+ε(1−d). Every charge-three field J satisfies 2Σ_i max(J_i,0)≤J²−33 by integrality. Apply this to each sign. Replacing εq by ε(q+w) changes the square to 493−14(α+2εd) and the sum to 61−2α+2ε(1−d), giving the other inequality. In particular α=27 forces −2≤d≤2; α=21 forces 7≤b≤9. The [edge-layer result](https://github.com/mxym/math/commit/ef5920fdc01ff1e0300caca96a7765bbc1404dfe) concerns a separate 35-site edge parameter, not α here.

Run `python3 -I -B verify.py` for the elementary complete arithmetic. The counting and genuine-field arguments are proved above; no true graph is assumed to have been found.
