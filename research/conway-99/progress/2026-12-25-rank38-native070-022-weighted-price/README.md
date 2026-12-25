# A graph-wide degree price for native-070 exchanges, paid by unique true 022s

Zhang, Yongxian

Use the definitions and proved link bijection in [the physical native-070 exchange graph](https://github.com/mxym/math/commit/fecfffa280a0a32b7e3ac12ea28905aa9325df80). In particular M_C counts links in all C graphs, whose vertices are true r9 pairs of unit 026 lines; each vertex belongs to exactly one block (f, ±v), and there are E9 vertices altogether. An r9 vertex with w=x+y, x·y=17 has difference f with square 18. A link going to w'=2h−w has the true 016 label h≡v. Signs in one block are normalized by v. Previously degree≤13 (≤12 without true 022). Here, **without any true 022** we show

    7 M_C ≤ 12 E9,     S ≤ N + floor(E10/2) + floor(12 E9/7) − Q.

This is a single total over all buckets and is not a cap of twelve links at an individual vertex. With arbitrary 022s we give a corrected bound in terms of real, nonduplicated, graph-wide inventories below.

## No parallel negative pair at a vertex

Two different incident labels h,k have product 2 or −5. If −5, u=h+k has square 22 and x·u=y·u=16. Then x−u and y−u both have square 16 and are actual neutral 016 (unit by the station bound). Their difference f has square 18. Distinct genuine 016 cannot have absolute angle seven [by the signed-016 theorem](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e); equivalently no such difference of square 18 exists. Thus **all incident labels at a vertex have mutual product +2, even when true 022s exist elsewhere.**

## Joint capacity on the two sides of each graph link

Take a link of label h0 and remove it from each of its *neighbor lists* but retain its endpoints in the graph. Write a=d−1,b=d'−1 for the two residual list sizes. All labels there have product two with h0, and α=w−h0 is native of square 70 perpendicular to h0. The first list has products +14 with α and the second list −14 (w'=h0−α), so they contain distinct labels even across the lists. Across the two lists let p be the number of negative-five pairs. Project all vectors orthogonally off h0,α. After scaling by 20/7 their residual Gram submatrices on each shore are 40I−3J, with cross block 13J−20A, where A is precisely the incidence matrix of negative pairs. Taking sums in the two shores gives the integer price

    (13ab−20p)² ≤ ab(40−3a)(40−3b).

It holds on **any subgraph obtained by deleting links** using its actual restricted degrees and surviving negative pairs. When p=0 and a,b>0 this is (4d−1)(4d'−1)≤169. If one list is empty the latter follows too from max degree 13. In the resulting integer table every pair has 1/d+1/d'≥7/12; only (3,4),(4,3) attain the minimum. Summing over links counts each nonisolated vertex once. When no true 022 exists, a product −5 in one residue is impossible because the sum would be a signed-unit 022. Thus the result applies to every link in every graph simultaneously.

## Restoring actual 022s without spending a line separately in every block

Make one label graph on all actual **projective** 016s. Join h,k when they are in the same antipodal residue and normalized to the same residue by sign have product −5. This definition is invariant under simultaneous reversal. Each label edge produces a projective unit 022, h+k. The [uniqueness of unordered signed sums of two 016](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e) shows different label edges could never use the same 022, even in different residue bins. Some actual 022s need not occur at all. Delete all exchange links in all r9 blocks whose label is in a chosen vertex cover Z of this single label graph. In the surviving subgraph p=0 at each link. Thus, writing m_h for the total number of original C links of color h,

    M_C ≤ floor(12 E9/7) + min_Z Σ_(h∈Z) m_h.

For use before the actual link multiplicities are known, the following weights use the other, true r8 edge inventory. Fix a global orientation of the 016 field h. Each unordered projective pair of true 026 at r8 with difference axis h has exactly one unordered decomposition x+z=h into signed true 026s. Partition these decompositions by the unordered pair of their **signed** residues (u,res(h)−u). These two residues are different and nonantipodal: equal would give res(h)²=4·5=6 rather than 2, opposite would give zero. In a group choose one of the two residues for x in every split. If t splits occur, the distinct residual vectors ξ=x−h/2 are perpendicular to h, have square 22 and distinct pair products 8,1,−6 or −13: x_i−x_j is a nonzero native difference, hence its square is a multiple of 14, at least 28. The further possible product −20 is excluded because (ξ_i+ξ_j)²=4 would be a nonzero neutral integral norm below 14. Larger distances are excluded by Cauchy. A C link of label h joins exactly two such splits in *one* group and has cross product −13: its four signed points are x,h−x,y,h−y with x·y=17, and the two x-residue selections are x and h−y. Conversely the two splits determine the link uniquely (the other choice of residue reverses both ξ's). Thus distinct such links do not share the same pair of these splits. If e links are represented, positivity of the squared sum of all ξ gives

    0 ≤ 22t+8t(t−1)−42e,  so  e ≤ floor((4t²+7t)/21).

Also e≤binom(t,2) and there is no paid triangle, since 3·22−6·13<0. Define W_h by summing over its true occupied split groups the least of binom(t,2), floor(t²/4), floor((4t²+7t)/21). The sum of all t over all h and groups equals E8, not E8 times the number of 022s or r9 blocks. Then m_h≤W_h. In particular, writing E_bad for the label edges injected into true 022s, the all-rank-38 bound is

    M_C ≤ floor(12 E9/7) + min_Z Σ_(h∈Z) W_h
        ≤ floor(12 E9/7) + Σ_{ {h,k}∈E_bad } min(W_h,W_k).

For the last bound choose the cheaper endpoint of every bad edge and take their union. The minimum vertex cover here means minimum **total weight**, not necessarily a cover of minimum cardinality. The original block cap and the unconditional bound M_C≤floor(13 E9/2) still apply and can be intersected with this inequality. In particular there is no extra assumption that one physical 022 charges a single *occurrence* of the bad labels; its weight removes the offending label in every block at once. No numerical global contradiction follows without additional control of the occupied split groups or compatible stockings.

Reproduce: python3 -I verify.py.

