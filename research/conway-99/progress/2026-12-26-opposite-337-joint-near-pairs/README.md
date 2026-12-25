# Joint physical stock, induced matchings, and all actual opposite-square near pairs

Zhang, Yongxian

Use actual good 337s (both opposite hats negative), positive on opposite diagonals of a square T. At every rank their near **edges** have common negative count K=23,24,25. Let E_k count unordered actual edges with K=k. These are not the numbers Z_k of nonempty physical translation fibers; the latter were bounded by [the near-endpoint inverse theorem](https://github.com/mxym/math/commit/8fb64c8d6b59d7862d1806d3aa24ff9e006b2403). Write B for the number of good 337s, and N_a for the number of unordered same-positive-diagonal good pairs of half-distance ≤a in the whole graph. Then

    E23+E24+E25 ≤ B/2 + N_16,
        E24+E25 ≤ B/2 + N_14,
            E25 ≤ B/2.

In the first two inequalities B can be reduced to the good vertices incident with the near edges being counted, and the same-positive pairs to just pairs among these participating vertices. A sharper separate bound for a square is E(T)² ≤ (v_P+2n_P)(v_H+2n_H) with counts explained below. The final line is the existing pure-25 matching bound.

**Neighborhoods.** Let h=25−K. Fix one source b; each near neighbor c has exactly the same edge-mate set as b, A-side negative set inside b's of size 8−e (against 16−e), B-side negative set containing b's of size 8−e (against 16−e), and its (9+e)-element dark set differs from b's by exactly h sites in each direction. This is the signed-unit near theorem. For any two such opposite neighbors the directional switch in the A block is at most 8−e, and that in B is at most min(8,4+e). The dark switch is at most h+h', by the triangle inequality, with no switch on the four edge mates or square corners. Thus their genuine same-positive distance is at most **12+h+h'**. In particular in the full near graph each neighborhood forms a clique of actual pairs of radius ≤16. If h≤1 it is a clique at radius ≤14.

For a physical square, use only incident vertices, v_P on its P side and v_H on its H side. Let n_P,n_H count same-side short pairs among them, at the appropriate threshold 16 or 14. Write d(x)>0 for near degree. Every neighbor y of x has a neighborhood containing x and d(y)−1 short neighbors of x. Consequently v_P+2n_P bounds the sum over near edges xy (x on P) of d(y)/d(x). On the H side reverse the ratio. Cauchy's inequality gives the squared square-wise bound, or adding the two sides and using a+1/a≥2 gives 2E(T)≤v_P+v_H+2(n_P+n_H). Summing costs **no duplicate same-side pairs**: the positive nonedge determines its unique square. This counts actual near edges, not just physical axes.

**Induced matching and joint degree price.** Color every near edge by its actual translation on the square, consistently oriented from P to H. Within one color all edges have the same K. For two different edges (b,c),(b',c') with common translation d=b−c=b'−c', their same-side radius is r≥7. Since b·d=b'·d=d²/2 by equal endpoint norms, both crossed common-negative counts are exactly K−r≤18. Hence every color forms an induced matching in the **entire three-color-range near graph**. In particular all four edges of a near K2,2 have different translations. For any edge xy, its two incident color sets can meet only in its own color; otherwise the crossed endpoints would be near in contradiction to the induced matching. If z_T is the number of realized colors,

    d(x)+d(y)≤z_T+1;   sum_(v in T-fiber graph) d(v)²≤(z_T+1) E(T);
    4E(T)≤(z_T+1)(v_P+v_H)   when E(T)>0.

Here the vertex summation is over the two incident 337 populations, never over the four graph corners. The global sum of z_T is at most G230+floor(G228/2)+floor(G226/2), but a T-dependent upper bound on a product may not be obtained by inserting an average without justification.

**Actual parallel rectangle stock.** On one T fix an unoriented physical neutral difference line f and temporarily orient it. Count n_P(f) genuine switch pairs at P, writing each uniquely as (b,b+f); similarly on H. Every choice of one pair on each side gives a unique parallel rectangle with the two matched edges (b,c),(b+f,c+f) of one translation and one K. Reversing f changes neither rectangle nor K. Thus for each r one has the full exact receipt sum_T sum_(f²=2r) n_P(f)n_H(f), counting *all* K, and restricting to near K only reduces it. In the converse direction each pair of distinct matched edges in one near fiber spends exactly one of these physical rectangles indexed by its actual near K, never by two K values. This does not treat a single switch as funding all those rectangles once.

**A true 230 pair cannot pay both extreme-five and K23 stock.** For each square admitting an [extreme all-nineteen five](https://github.com/mxym/math/commit/4a2081c73578ea81c1c27d293061edcfe3b351a0), choose one witnessing charged pair V_P,V_H. Their sum has +2 at the two common extra positives, whereas a K23 receipt pair u,v sums to D_T with maximum +1. No unordered pair can be counted for both purposes. The pair V_P,V_H determines its positive diagonals from the two differences of their four-site positive supports; as before the K23 pair determines D_T and both endpoints. If J5 counts the five-admitting squares then

    Z23+J5 ≤ choose(G230,2),                  Z23+J5 ≤ 3G230.

For the second bound allocate the chosen positive pairs to each charged field: each possible positive pair determines its square, and a near K23 incidence requires *zero* opposite hats there while a five incidence requires *negative* opposite hats. There are at most six such slots on each true 230 and every receipt uses two fields.

At rank 38, both sorts of receipt pairs have opposite nonzero centered residues: for K23 this follows from u+v=D_T; for the five pair from the vanishing sum of the five residuals, proved in the cited paper. The centered norm of a true 230 is 30−44/9≡1 (mod 7), hence nonzero. If g_ρ counts actual true 230s of oriented residue ρ, this gives the stronger joint physical price

    Z23+J5 ≤ sum_{unordered {ρ,−ρ}} g_ρ g_(−ρ) ≤ floor(G230²/4).

In particular if G230≤2, a square admitting a long five and an active K23 fiber cannot both occur anywhere in the hypothetical rank-38 graph.

Run `python -I verify.py` to check each wing/edge threshold and all bipartite graphs with sides at most three against the edge-degree and short-neighborhood inequalities; the proofs apply at arbitrary size.
