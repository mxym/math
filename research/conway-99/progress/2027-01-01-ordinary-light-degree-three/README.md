# No four light partners for one ordinary 016

Zhang, Yongxian

**Theorem.** In a hypothetical rank-38 SRG(99,14,1,2), with arbitrary palette, an ordinary 016 lies in at most **three** unordered light pairs. A light partner has absolute product two and shares an actual alternating square; this is not an upper bound for all product-two partners. Distinct partners on the same square count separately. The theorem does not impose requirements on the angles among the partners.

If D is the number of ordinary axes and L=Be+Bn the unordered light-pair count, then 2L≤3D. By 56D−2(L+b4)≤4158, where b4 counts the unordered product-four ordinary pairs, this gives 53D≤4158+2b4. In particular D≤78 without genuine 024. No global nonexistence claim is made.

**From the raw host to the two last physical cases.** Use the [signed ordinary host and companion proof](../2027-01-01-ordinary-light-degree-four/README.md). Each of the 1,820 physical exterior hosts is represented modulo the full 16-element colour-preserving-or-reversing automorphism group of the signed ordinary core. Generate all 163 host representatives, all 80 signed slots in each, the actual ten outside labels for each partner, and the reverse-host boards. There is no division by formal slot permutations. On the full signed singleton and pair domains apply the simultaneous test and the companion test. Generate all four-element cliques of the surviving pair relation and take orbits only under the physical stabilizer. Every genuine four-fan survives this necessary test, with all signatures oriented to product +2 with the root. Test each orbit using the signed, literal-companion, and ordinary-edge searches, passing all unresolved records forward. Host 87 with slots 7,32,40,46 and host 162 with slots 9,10,48,51 are the hard cases, not realized subgraphs.

**Companion scope.** The ordinary-edge stage and the last solver both use the original rooted companions: a near light partner of the fixed axis gives two true charge-one norm-23 companions; a far partner gives its true Fano companion. Their literal support and signed equations must hold on the same graph. The last solver differs from the ordinary-edge stage only by the increased branch budget and the exact height-two rows below. No satellite-satellite companion assumption or derived-field augmentation is needed.

**Exact height-two rows.** On the fixed ordinary support the exterior is split into eight height-two vertices H, sixty-four height-one vertices Y and eleven blind vertices B. A height-two vertex v is adjacent to four core stations, six Y and four B, and no other H. For each core point i, its required number of common Y-neighbours with v is

    c_i = 2 − [v adjacent i] − |N_core(i) ∩ N_core(v)|.

Every Y point is labelled by exactly one core point of each sign. In the group of Y labels incident to each positive i choose exactly c_i distinct actual vertices; also enforce the eight negative target counts. A legal choice contains six Y, not six unlabelled pairs. Combine it with every allowed choice of four distinct blind vertices. Keep only whole rows satisfying forced edges/nonedges, the assigned signed equations and degree/codegree intervals. If a complete candidate row list has at most twelve members, branch on every one, setting each involved undirected edge consistently at *both* endpoints. An empty list is impossible. Where a list exceeds the working limit it is not taken as an exhaustive small list. The fallback branches on single actual edges; an unresolved branch is retained. A cap in the signed support generator is fatal, not a successful exclusion. No assumption concerning any additional ordinary or Fano axis is made.

Run `python3 -IBu verify.py` with standard Python and g++/C++17/libstdc++; no external data or solver is needed. The driver rebuilds all registries and exact domains, and explicitly requires the final survivor set to be empty.

## Complete counters and refined endpoint stock

The frontier of 2,802 labelled keys gives 667 orbits, then 479, 130 and two. In the penultimate pass two node limits leave both final cases explicitly unresolved. Replaying them with the height-two rows gives zero survivors and zero limits (1,091 signed-search nodes, 1,786 graph nodes). Neither earlier limit is counted as a contradiction. The attached transcript is for comparison; the verifier generates everything afresh.

Every far endpoint has at most one near partner by the [mixed obstruction](../2027-01-01-ordinary-one-far-endpoint/). Since the far pairs form a matching, the 2Bn endpoints contribute at most 2Bn to the near degree sum. With the present result on the remaining axes this gives

    2Be + 4Bn ≤ 3D.

Write E for the even number of genuine 123 positive edges counted with their fields. In the [one-ticket price](../2027-01-01-one-far-ticket-per-fano-667/) keep the [unused term](../2027-01-01-ordinary-far-matching-662/) 146(E−2Be). For the true unoriented 026,018 counts T,N at T+13N=667, we have F=26 Fano axes, N=0 and

    (E−2Be) + 2(26−Bn) ≤ floor(921/146) = 6.

In particular Bn≥23, so E≤3D−2Bn−46≤3D−92. Thus E≤330 by D≤141 and parity. At F≤25 and T+13N=670 we have F=25 and the analogous right side is floor((1782−964N)/146), either 12 or 5. The left side is even, giving 12 or 4. With Bn≥19 or 23 respectively, the bounds on E for N=0 and 1 are 346 and 330. None of these counts asserts existence at the stated endpoint.
