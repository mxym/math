# Literal r8 receipts at a fixed physical Hoffman coclique

Zhang, Yongxian

This strengthens the literal adjacent-pivot case of the [r8 physical inventory ledger](2026-12-22-Hoffman-r8-physical-inventory-ledger.md). It is independent of an ambient no-014 hypothesis. Fix a physical Hoffman coclique C. For an unordered r8 receipt {C,D} with adjacent exterior +2 pivots p,q in its raw236, write P={p,q}, z for their triangle cap, B_v=C∩N(v), and S=C∩D. The literal raw236 is D_{p,q}; S=B_p⊔B_q, both blocks have size four, z is outside both cocliques and misses S, and
    2(1_C+1_D−1)=D_{S∪P}.
In particular, C and P determine D. We call P the pivot edge of the receipt. All vertices of P and its cap z lie outside C.

For two receipts with P,Q and S,S′ the difference is
    2(1_D−1_{D′})=D_ζ, where ζ=1_{S}+1_P−1_{S′}−1_Q.
On its nonempty support the binary relation (I+A)1_{supp ζ}=0 holds, so the internal degrees are odd and the support has size at least eight, as established in the main ledger. Each changed C-site sees only same-sign changed pivots and, in the cases below, exactly one such pivot. There is no edge between changed C-sites (they all belong to C).

## Pivot edges are a matching

If two edges p–q and p–r shared p, then S=B_p⊔B_q, S′=B_p⊔B_r. Let a=|B_q\B_r| and ε=[q∼r]. The signed support has two induced stars on a leaves with at most one bridge q–r, so a≥3, a≤4, and
    44−2|D∩D′|=||D_ζ||²/4=(7/2)(a+3+ε).
Since this is even, a=4, ε=1 and |D∩D′|=8. Now q is the cap of p–r, hence lies outside D′ as well as D. Its four D-neighbors are precisely B_q, and these miss D′ because B_q∩S′=∅. So q misses D∩D′, and similarly r lies outside D,D′ and misses D∩D′. The raw236 built for {D,D′} would have adjacent negative doubles q,r, which the charge-four norm floor forbids.

## A cap cannot also be a pivot

Suppose z caps p–q and is an endpoint of another realized z–r. The matching already proved makes all four pivots distinct. The matching in N(z) ensures r misses p,q. The only cross-pivot edges are pz,qz. Also B_z∩(B_p∪B_q)=∅. Let a=|B_p∩B_r|, b=|B_q∩B_r|. The internal support degrees at p,q are 6−a and 6−b; oddness and codegree ≤2 force a=b=1. Then S∩S′ has size two, and k=|S\S′|=6. The same-sign edge count on the support is 2k+2, the opposite-sign edge count is two, hence
    ||D_ζ||²/4=(7/2)(k+6)=42.
It would follow that |D∩D′|=1, in contradiction to their two shared C-sites.

## A cap is used by at most two literal pivot edges

Realized edges capped by z are axes of N(z) disjoint from C. Since the four independent C-neighbors occupy four different axes, at most three axes are possible. If P_i and P_j are distinct such axes, each pair of opposite pivot C-blocks shares at most one site (the pivots already share z), so a=|S_i\S_j|≥4. No edge joins the two pivot axes. With 2a+2 same-sign edges the norm is
    44−2|D_i∩D_j|=(7/2)(a+4),
so a=4 or 8. If a=8, evaluating D_ζ at either pivot of P_j gives +2: its own four C-leaves and its mate are the only same-sign neighbors in the support. Both endpoints of that adjacent P_j would then be in D_i, impossible. Hence a=4, all four cross C-block cells have size one, and the pivot evaluations are zero. In particular the partner D_i misses all endpoints of every other realized axis, and D_i,D_j share eight points.

If three axes were realized, all six of their pivots would be absent from every D_i (own pivots by definition, others by the preceding calculation). The four C-neighbors of the cap z are also absent from D_i because they miss S_i. Its four D_i-neighbors must therefore be all four non-C mates A_z of those C-neighbors. Thus for any i≠j the common eight D_i∩D_j are exactly A_z⊔(S_i∩S_j), four plus four. A vertex x in S_i∩S_j already sees one pivot from each of P_i,P_j and is nonadjacent to z; those are all its two neighbors shared with z. So it sees neither pivot of the third P_k. Those third pivots also miss A_z (different z-link axes). They are therefore adjacent exterior blind vertices for {D_i,D_j}, producing forbidden adjacent negative doubles in its raw236. The cap is used at most twice.

For e literal receipts incident to C, there are 2e distinct pivot vertices and at least ceil(e/2) distinct cap vertices disjoint from them. All are among the 77 outside vertices, so e≤30 and the graph-wide unordered literal stock is at most 15 N222. Independently the main ledger gives three realized cores per physical pivot edge, up to six pairs if the r7/Fano decomposition is allowed. Either bound may be used without claiming all intersection-eight pairs literal.
