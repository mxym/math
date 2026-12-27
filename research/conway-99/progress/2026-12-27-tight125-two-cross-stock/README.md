# A joint physical two-cross-triangle bank for three double-cap 125 types

Zhang, Yongxian

In either rank-38 fourth support with genuine 125 and without 230 (in particular no genuine 018 or 026), write X0, X9, X18 for the populations of the three tight double-cap a=h=0 native support types #0, #9, #18 of the original tight-source ledger. They count actual 125s, not the number of possible graph supports. Let P be the unoriented prism count. Then

    X0 + 3 X9 + 2 X18 ≤ 16,632 − 12 P.

These are three of the four tight types paying two units in J†. The fourth, X16, has its separate physical-hole/cube inequality 40K+X16≤116424 (816f9ad0940bb8ed53d68b9f81ea971881f531ff). We neither count 202 potential nontight receiver templates as fields nor claim an exclusion of the two supports.

## What is paid and when

Two disjoint ordinary triangles may have exactly two cross edges; those edges are a matching. Such an unordered pair has two sign choices with one positive site on each triangle, the two positive sites nonadjacent and opposite on the cross four-cycle. Fix any canonical ordering of the two physical triangles; selecting the two positives orders their remaining native pair uniquely (the cross end and its unused mate). We call this a signed ticket, and never own both signs merely for giving a ticket two descriptions. Each signed four-cycle has two opposite-edge pairs: extending those edges by their unique triangular caps gives two signed two-cross tickets unless the two caps are adjacent and the pair is instead a prism. Each actual prism removes six signed extensions (three squares and both diagonals). There are precisely 4,158 signed positive diagonals; hence 8,316−6P genuine signed tickets.

Take a genuine positive cap at an isolated negative edge of a source. The resulting physical triangles in type #0 form three distinct two-cross pairs; those of #9 form two distinct two-cross pairs, and #18 has one. The three pairs in #0 have six ordered roles, two for each pair. Those of #9 have four ordered roles in two intrinsic groups; in the first group the unused two negative sites have a common third positive cap in the original source, whereas in the second group they do not. This last distinction does not depend on how the two triangles were ordered. #18 has two ordered descriptions. The 25-site bitmasks regenerated from the original ledger are embedded. In this checker b=0,5,12 are array indices for native labels #0,#9,#18, not different types.

Fix a signed physical ticket and a role. For #0 or #9 the shared signed ticket forces the same **five positive and seven negative sites** in any two occurrences of that role. Starting at its six physical vertices, if supported lists of neighbors for a matched pair exceed the ambient codegree unless two vertices agree, branch on all allowable identifications. The unique forced correspondence is the identity on labels 0,1,2,3,4; 7,8,9,10,11,12; and either 18 (#0) or 20 (#9). At least one positive diagonal of an actual clean square on this list is the same in both copies; its two gates, as in the ambient graph, are determined by the two positives. For #18, the signed-ticket uniqueness was already proved in 9274fcbc72291fc91128f77bbf598a265ce2bdcb; both roles combined allow at most one actual source. We next prove the harder single-role uniqueness for #0 and #9.

## Two-source proof

If the sources have another positive in common, they coincide by the six-positive/common-key result (b323282b6e22288720dc16f670564e44e87f6924), including its seven-positive case. Otherwise their private positive pairs are disjoint. Enumerate every additional partial bijection between the two remaining 13-site lists preserving the original induced adjacencies to common labels and one another. This permits opposite-sign crossings: in fact only sites 6 and 24 can match with opposite signs. Let r count such crossings and m be the number of matched sites. For F=Y−G let s=||F||²=50−2m+4r. The shared key/tight-source exclusions at 14 and 16 and absence of unit 018 force s≥20 (nonunit 018 is impossible); if r>0 then s≥26 because removing one signed station at a double gives a charge-one field of square s−5≥21. When r=0 remove s=26 by genuine 026 absence; by m≥12, s≤26. These reductions apply to all partial maps before any shape selection.

For each remaining map form the named union. A pair exceeding its one or two common-neighbor capacity is impossible, and an unknown edge with two fixed witnesses is zero. At a site private to Y the opposite signed field G is zero, so its G-neighbor sum is exactly −2, and conversely. Enumerate permitted full row and column neighbor masks between the two private sets and iterate match/capacity support. This is a necessary (not assumed sufficient) test. Every nonunit possibility fails. For unit F write I,J for its n=s/2 shores and C for the common named sites. They have equal internal edge count e, by AF=−4F. The three dirty negative edges were pinned in both sources; every other negative is isolated in both original negative graphs. Each F shore's internal edges therefore run from its two private positive sites in one field to private negatives in the other. Fix the four cross bits between the private positive pairs. If u is a private positive of Y, its number of such internal edges in F is exactly 2 plus its number of G-positive neighbors minus the number of common negative neighbors it sees: use AG(u)=−2 and independence of Y's entire positive shore. Similarly on the other side. Negative degrees cannot help a lower bound on a sum of binomial degrees.

For exterior x let z(x) be its equal number of neighbors into either shore, H the integer function z on exterior sites only (zero extended on support). Writing a_i for internal degrees on both shores, the exact exterior binomial cost is

    sum_ext bin(z−1,2) = n² − 19n + 99 − 5e − sum_shores bin(a_i,2),

where bin(z−1,2)=(z−1)(z−2)/2 is also used at z=0. This follows by counting I-neighbor incidences and I-pair common neighbors; the opposite degrees on support are 4+a_i. All z on C are known. Paying even just the positive-degree costs eliminates all possibilities e≥2; the checking program asserts this after the private-mask filter. For e=1 choose the actual endpoints on each side, for e=0 there is nothing to choose. Write v for the support indicator and h for its internal degrees (extended by zero). Then

    Av=4v+2h+2H,      AH=2n·1−4v−5h−5H−Ah.

Thus for each named station the remaining number of unnamed neighbors is 14−2z−d_C outside F or 10−2h−d_C on F. Their height sum is determined by the second displayed identity after subtracting neighbors on C, except that some adjacencies to h may be unknown. In that case keep both favorable interval endpoints instead of asserting equality. If b is the remaining binomial cost after paying C, the height sum must be between this remaining number minus b and twice the number plus b. Repeat the local masks with the exact same-shore spec. The only final diagrams are:
    
| source | independent 020 | independent 022 | one internal edge per 022 shore | others |
|--|--:|--:|--:|--:|
| #0 | 55 | 4 | 0 | 0 |
| #9 | 74 | 5 | 2 | 0 |

For each of these 140 diagrams enumerate all unnamed-neighbor masks by joining the two original zero-site row lists on their common names. Impose graph degree and codegree caps and binomial budget. The physical multiplicities would be nonnegative integers and even a nonnegative real solution would have to pay the exact total unnamed population, total unnamed height (10n−4e minus the heights on C), binomial budget, all remaining named degrees, all known weighted degrees, and all pairwise common-neighbor remainders for C pairs. For uncertain degrees use the upper and lower bounds just derived (both as upper rows with the appropriate sign); for all other named pairs bound their outside common-neighbor count above by 2−A0[i,j]−(A0²)[i,j] with unknown named adjacencies replaced by zero. All these requirements are favorable to hypothetical simultaneous sources. A separate integer receipt for every diagram values every possible mask nonnegatively while the required total is strictly negative; coefficients on upper bounds are nonnegative. No approximate feasibility test is used by the checker. Thus an individual role has multiplicity ≤1.

## Coupling roles without spending the physical ticket twice

For each pair of ordered roles test whether their two actual 25-site boards could share the six signed stations using the compulsory identification procedure above. All potentially compatible sets of roles form cliques of this small necessary graph. The program checks all 4,096 subsets. A #18 ticket cannot occur together with any #0 or #9. Each #9 occurrence from the **second** intrinsic pair is exclusive even of any other #9 occurrence. On the tickets not used by #18 or this second pair, writing u for #0 incidences and v for #9 first-pair incidences, always u+3v≤6. In particular a ticket with a #9 first-pair and three #0 roles is allowed as an upper bound, not assumed realized.

Over the complete signed physical stock at least X18+X9 tickets were assigned exclusively. The remaining tickets have 3X0 incidences of type #0 and X9 incidences of the first #9 type. Hence

    3X0+3X9 ≤ 6(8316−6P−X18−X9).

Division by three gives the claimed simultaneous upper price. It cannot be obtained by summing independently available triangle stocks.

Run `node verify.cjs` next to `prices.json`. Each price vector is a zlib-compressed little-endian int32 array with omitted trailing zeros. Replaying uses Node's standard library only.