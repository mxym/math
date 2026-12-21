# Physical 339 inventory from intersection-one edges and triangles at a lone Fano line

Zhang, Yongxian

Fix one admissible determinant-49 extension \(H\) with exactly one eligible Fano line. Its endpoint cocliques are \(A=W\cup F_A\) and \(B=W\cup F_B\), where \(W\) is the 15-point blank set and the signed shores \(F_A,F_B\) have seven sites each. The other 70 sites form \(R\). Each eligible nonendpoint Hoffman coclique omits \(W\) and selects exactly one site from each shore. These two chosen sites form a Fano flag: they are nonadjacent in the original graph, and a fixed \(H\) admits at most four cocliques on a flag. Distinct nonendpoint cocliques meet in one or eight. Write \(A_1\) for the adjacency of the nonendpoint cocliques by overlap one.

## The two types of triangle

Three cocliques pairwise meeting only in the same \(x\) are three members of a spread through \(x\). Their disjoint tails use 63 of the 84 nonneighbors of \(x\). Each of the other 21 points has four neighbors in each tail and two in \(N(x)\), exhausting its degree; adjoining \(x\) gives the fourth coclique. The four indicators sum to \(\mathbf1+D_x\), where \(D_x=(3I-A_G)e_x\), so the fourth is eligible in the same extension.

If \(x\in R\), that sum takes total 12 on the Fano support (each R site has one Fano parent per shore). The three nonendpoints contribute six, requiring the fourth to use six Fano sites; an eligible coclique uses either two or seven. Thus a common root is a Fano site, and the fourth must be its endpoint, since the Fano-support sum is now \(14+3-4=13\). For any other nonendpoint \(C\) the intersection sum with the spread is 25 if \(x\in C\), 18 otherwise. Its endpoint intersection is one. The three other terms are therefore \((8,8,8)\) or \((8,8,1)\). In particular an A1 edge whose overlap is a Fano site can appear only in its unique spread triangle, and the triangles through that root are disjoint.

Every other A1 triangle thus has three different intersections in \(R\). Its three cocliques give the true charge-three cost-39 field
\[
g=\mathbf1_{C_1}+\mathbf1_{C_2}+\mathbf1_{C_3}-\mathbf1.
\]
Its three positives are those intersections, independent because each pair lies in one of the cocliques. Both endpoint angles against their negative indicators are 19. Each fixed \(g\) comes from at most eight triangles: every row of the cross-intersection matrix of two proposed triples sums to 24, because the queried coclique contains two of the three double-occupied sites. If they share one coclique, an unshared row has sum at most \(1+8+8\), so different triples share none, and all their cross-intersections are eight. The six Fano zero sites of \(g\) determine the three used labels on each shore. In their \(3\times3\) incidence window at most six flags occur (two distinct rows share only one incident column), each supporting at most four cocliques. Hence at most 24 cocliques, or eight disjoint triples. In every preimage the four zero-neighbors of each positive go in the unique coclique omitting that positive; the three such zero-neighbor sets are therefore independent and pairwise disjoint. Its positive pairs share two negative neighbors.

The graph \(A_1\) is \(K_4\)-free. A four-clique cannot contain a Fano-rooted spread triangle. Its six pairwise intersections would all be different sites in \(R\), so the four coclique indicators minus \(\mathbf1\) would give a genuine 123 of angle 18 against \(A\). The difference with the negative endpoint indicator is then charge one of cost \(22+23-36=9<11\).

## Each R-marked overlap-one edge pays a distinct true 339

For an A1 edge \(C,D\) with sole overlap \(x\in R\), set \(g_A=\mathbf1_C+\mathbf1_D+\mathbf1_A-\mathbf1\). Its three positives are \(x\) and the two different selected \(F_A\) sites, and are independent. The field is true 339, zero throughout \(W\), with endpoint angles \((-2,5)\). It has five negatives and two zeros in \(F_B\). Its two \(F_A\) positives share exactly two negative neighbors, both in \(F_B\): no R site has two parents on the same Fano shore, and the two \(F_B\) zeros each miss at least one of those positives. The analogous \(g_B\) has angles \((5,-2)\). This is a rank-independent, unmarked injection for fixed endpoint \(A\): \(g_A\) determines the sum of the two nonendpoint indicators and its unique double site \(x\). Different decompositions cannot share one member, and would then have cross-intersections only 1 or 8, whose sum in a row is at most 16 rather than the required 23.

There are also exactly \(m\) raw 339s of positive-double type with \((-2,5)\) and zero throughout \(W\), where \(m\) counts actual nonendpoint cocliques. For each nonendpoint \(C\) take the unique \(p\in C\cap F_A\) and form \(D_p-\mathbf1_C\). Its sole \(+2\) identifies \(p\). Conversely subtracting \(D_p\) at a positive double of a raw 339 gives charge two and cost 22, hence a negative Hoffman indicator with \(p\) in that coclique. The endpoint angles are its overlaps plus \(4-7[p\in A]\) and \(4-7[p\in B]\); the required pair forces overlaps \((1,1)\) and \(p\in F_A\). Thus this inventory is distinct from the genuine unit fields above.

## At least 42 or 46 R-marked edges when \(m=48\) or 49

The numerical lower bounds now use \(m=48,49\), as in the separate lone-Fano rank-42 three-type palette. Let \(e\) count all A1 edges, \(t\) count Fano-rooted triangles, and \(E_R=e-3t\) count R-marked edges. The nonendpoint Gram, after removing the known station span and Fano vector, divided by seven is \(G=2I-A_1+(2/7)J\succeq0\) of rank at most 28. Put \(P=I-J/m\) and \(L=PGP\). With degrees \(d_i\),
\[
\operatorname{tr}L=2(m-1)+2e/m,\qquad
\operatorname{tr}L^2\le4(m-1)+8e/m+2e-4e^2/m^2.
\]
The second inequality uses \(\sum_i d_i^2\ge4e^2/m\). The rank inequality then gives \(e\ge73\) or 79 respectively (integer replay).

For a root \(x\) let \(B_x\) count nonendpoints using one of its three allowed opposite-shore labels. Each opposite-shore column contains at most 12 cocliques, so \(B_x\le36\) and \(B_x+B_y\le m+12\) for different same-shore roots (the two column sets share exactly one column). A rooted triangle uses all three allowed columns; every coclique outside those columns contributes exactly one R-marked edge to the triangle. Each R edge can count at most four times, once per Fano root of each endpoint, so \(4E_R\ge\sum_x t_x(m-B_x)\). Here \(t_x\le4\), since its disjoint triangles each use all three allowed flags.

On a single shore with \(s\) rooted triangles, writing \(b=\max_x B_x\) bounds \(\sum t_x B_x\) by \(36s\) if \(s\le4\), or by \(\max_{b\in[0,36]}(4b+(s-4)\min(b,m+12-b))\) otherwise. This maximum is \(144+(m-24)(s-4)\) for \(4\le s\le8\), and \((m+12)s/2\) above eight. Combine the two shore maxima at split \(s+(t-s)=t\), together with \(E_R\ge e-3t\) and \(t\le\lfloor2m/3\rfloor\). The exact scan gives \(E_R\ge42\) or 46, respectively. The corresponding raw 339 inventory with \(W\) all zero and angles \((-2,5)\) is at least 90 or 95, respectively. No upper bound contradicting those demands is claimed.

One further local bound: for any nonendpoint \(C\) and \(x\in C\cap R\), at most five other nonendpoints can intersect \(C\) only in \(x\). Six of them would pairwise meet in eight, since a common-R-root triangle is impossible. Their 21-site tails occupy one site in each of two five-site Fano choices and 19 sites among 41 R choices. The six tails' squared occupancies must be at least \(2(2^2+4)+32\cdot3^2+9\cdot2^2=340\), but their intersections give only \(6\cdot21+30\cdot7=336\).

## Replay

Run `python3 verify.py` for the exact incidence-window and count scans. Prior public inputs: the [lone-Fano 19 bound](../2026-12-22-lone-fano-at-most-19-mutual-eight/README.md), [four-per-flag bound](../2026-12-22-fano-flag-at-most-four/README.md), and [rank-42 lone-Fano case](../2026-12-22-rank42-one-fano-rich/README.md).