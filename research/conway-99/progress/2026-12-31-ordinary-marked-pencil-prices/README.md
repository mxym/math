# Fifty-two multiply occupied 121-marked edges, and a nine-mark ordinary line

Zhang, Yongxian

Assume rank 38, a true 018, and no true 020, 024, 026 or 226. Write D for the number of ordinary 016 axes (opposite signs count once), g for the positive-charge 121 population, B for the physical edges marked by a true 121. As in [the baseline incidence account](../2026-12-31-ordinary-121-through/README.md), |B|=g/2. For any edge let r be the number of ordinary axes through that edge with opposite signs. Set M to the sum of r over B, X to the number of nonempty edges in B, and X2 to the number of edges in B with r at least two. Then on the whole stated face:
   
    M >= 684, X >= 232, X2 >= 52,
    M - g/2 >= 138, M - 5D >= 258, M - 7D >= 88, M - 8D >= 1.

In particular **some one actual ordinary line has at least nine different marked support edges**. At least four different ordinary lines each have at least eight marked edges: a line's excess beyond seven is at most 32−7. On the nine-mark line there are at least two wedges of marked edges, since for a chosen edge set of size k on its 16 sites, sum over sites of binom(degree,2) is at least 2k−16. This counts unordered pairs of edges sharing a site, with the ordinary line specified. No two given wedges or distinct marked edges are assumed line-disjoint. These bounds are joint necessary conditions, not a closure of the face.

For the local profiles see [the signed edge-angle graph](../2026-12-31-ordinary-through-edge-angle-graph/README.md); the 34 outer profiles are sufficient. Tag each profile by m=0 or 1 according as the edge is outside or inside B. Write its components (r,e,z,j,k), where e,z,j,k count oriented local ordinary pairs at angles −2,0,1,2. The 68 tagged multiplicities are nonnegative. Their total is 693, their r-weighted total is 32D (each ordinary contributes its actual 32 edges), and their m-weighted total is g/2.

Let Be,Bn be the numbers of exceptional acutely oriented ordinary pairs whose two opposing sites are adjacent, respectively nonadjacent, in the [full physical square account](../2026-12-31-ordinary-squares90/README.md). Each pair counted by Be supplies exactly one opposing edge, hence Be=sum(e). Write b_i for the **unoriented** populations of ordinary pairs of absolute angle i, E for actual positive-edge incidences of true 123s and F for Fano axes. Across all 693 physical edges:
   
    sum(z) <= 2 b0,   sum(j) <= b1,   sum(k) <= b2 + 3(Be+Bn),
    2Be <= E,  Be <= 5D,  Bn <= 3F,  Be+Bn >= 28D−2079.

Indeed at angle zero each oriented agreement has at most one site per sign, giving at most one edge for each of the two alignments of the pair. At one there are at most two agreements and one opposition. At two a nonexceptional pair has at most one agreement edge, and an exceptional pair has the four edges on its agreement square and no further agreement. The last four bounds are the independently proved physical invoices and the count of distinct same-shore nonedges: the triple-square count there vanishes without genuine 226.

The seven tag objectives are obtained by summing mr, m[r>0], mr−(global correction), or m[r≥2]. Each supplied rational certificate removes the 68 auxiliary profile variables using only the three displayed equalities and seven invoices. For an unfavorable rounding residue use their exact total 693 and, for the separate Bn variable, Bn≤3F. The checker recomputes every residue at each profile and then reconstructs the original 221 coordinates from the station archive, checks orientations and signs of all prices and verifies the exact constant. Optional projected rows in profiles.py are the same inventory multiplied by explicit integer weights (their pointwise lower hull is recomputed), not extra realized local arrangements. The seven objectives have separate certificates; simultaneous attainment of their minima is not asserted.

Replay: `python3 -IB verify.py` in a checkout, or pass the six original source paths in the same order as in the baseline. No LP solver is required. SHA256 covers the mathematical source and all certificates.
