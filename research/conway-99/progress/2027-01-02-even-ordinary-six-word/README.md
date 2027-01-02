# No small binary relation among even ordinary contacts without 018, 024 and 230

Zhang, Yongxian.

In station rank 40, suppose genuine 018, 024 and 230 do not occur. For any selected family of actual ordinary 016 axes whose mutual absolute products are only 0 or 2, the binary code of relations among their physical support indicators has minimum nonzero weight at least **seven** (or is zero). Neither genuine 125 nor genuine 226 is assumed absent. In particular the six-label endpoint is excluded. We do not assert that an arbitrary family of ordinary axes has no absolute-one pair.

The initial classification before the 230 restriction is useful separately: without genuine 018 and 024, any such relation with at most six labels in rank 40 must have six labels; its nonorthogonality graph consists of two balanced triangles. After signs are chosen each triangle is coherent with all internal products +2; all nine crosses are perpendicular with exactly four common sites each, inducing two actual edges. Every occupied physical vertex belongs to exactly two of the six axes, and the signed support incidence has the unique form described below. This classification does not require 230 to be absent.

## The binary relation and its signed energy

Use the [rank-40 four-space](../2027-01-02-rank40-ordinary-inertia/), with nonsquare determinant. Modulo seven four mutually perpendicular ordinary vectors, each of norm 16≡2, would be independent and would span a nonsingular block of square determinant. Thus no four ordinary axes are mutually perpendicular. Only this last fact about the rank is used after fixing a putative relation.

By the [all-rank ordinary no-light and same-shore classification](../2027-01-02-all-rank-ordinary-no-light-pair/README.md), every absolute-two pair has exactly two contacts, both conforming to its inner-product sign. Every zero pair has at most four contacts by the [zero-pair theorem](../2026-12-26-zero-016-no-copositive/README.md). In the absence of genuine 018 a four-contact zero pair consists of two induced disjoint edges: in the (++),(−−) agreement cells, nonadjacent poles p,q would give the neutral norm-18 field d_p−d_q−f−g. Negate a field for the two opposite cells. This is the same all-rank reduction in the [two-edge low cross-height theorem](../2027-01-02-ordinary-two-edge-low-cross/README.md); neither of the quantitative cross-height exclusions is needed here.

Let k be the number of distinct labels in a nonempty binary relation. At every occupied site the number of labels is positive and even. Thus the total of the unordered pairwise support intersections is at least 8k, whereas it is at most 4 binom(k,2). This excludes k≤4. At k=5 equality would require all ten pairs to meet in four sites, hence all to be perpendicular, impossible already on four labels.

Take k=6. Write e for the number of nonorthogonal pairs. The upper bound on intersections becomes 60−2e≥48, so e≤6. For every choice of six signs ε_i the half sum x=Σ ε_i f_i/2 is an integral neutral field (the binary relation is on coordinate supports), with squared norm

    24 + Σ_nonorthogonal_edges ε_i ε_j (f_i·f_j)/2.

Its squared norm is even, so e is even. In the absence of 018 and 024, no sign choice may have energy −6 or 0 in the displayed sum. These norms would be genuine signed-unit: a nonzero neutral norm below 14 is impossible, charge one has minimum 21, and shifting a coordinate of absolute magnitude at least two in norm ≤24 would give absolute charge one of norm at most 19. For these minimum facts see the short proof in the two-edge low cross-height theorem.

Also, the nonorthogonality graph has no independent four-set by the rank-40 argument. The small signed-graph loop in verify.py checks e=0,2,4: there are respectively 0,0,240 eligible labelled graphs, and every signing of each of the 240 graphs permits energy zero. Fixing one vertex sign for the spectrum loses no energy because simultaneous negation preserves it.

Thus e=6 and equality holds in the two intersection bounds, so every occupied site has exactly two labels and every perpendicular pair has four contacts. Each individual field has total overlap count 16 with its five companions. If a label has nonorthogonal degree b this total is 2b+4(5−b), giving b=2. The only possible nonorthogonality graphs are a six-cycle (60 labelled graphs) or two triangles (10 labelled graphs). The signed check verifies both types: a six-cycle always permits a forbidden energy; the two triangles survive only with positive cycle sign product in each (160 signed labelled cases). This gives the asserted balanced two-triangle form.

## Complete physical board

Orient the two triangles independently so each is coherent, labelling their fields A_1,A_2,A_3 and B_1,B_2,B_3. Each of the nine A/B contact cells has exactly four sites, one of each sign combination, with the two edges (++/−−) and (+−/−+). The three intra-triangle contacts in each triangle each contain two sites with agreeing signed values, initially possibly both of one sign. But the three A/B cells incident to a field contribute exactly six positive and six negative sites. Hence its two remaining pair contacts must contribute two positives and two negatives. The three equations on the three internal pair positive populations force each to be one. The same holds for B. Because all occupied sites have precisely two labels, there are exactly 36 cross sites and 12 inner-triangle sites, disjoint; their six signed field values are fully determined.

For each i,j and either choice of sign the field

    Z = ((Σ A − 2 A_i) ± (Σ B − 2 B_j))/2

is one of the eighteen neutral signed-unit 022 axes. Their norms follow directly from the coherent triangle products and mutual perpendicularity of the two triangles; the binary relation makes them integral. It suffices to use the actual eighteen support sign patterns, without imposing any extra distinctness or incidence assumption.

Every genuine 022 has independent shores in the absence of genuine 230. Indeed if p,q are adjacent positives, d_p+d_q−Z has charge two and norm 30, with two positive entries at the poles. Every charge-two norm-30 field is unit: a positive double shifts to charge one of norm at most 17; a negative double shifts to charge three at norm at most 33, where equality has a positive entry at that site, contradicting the mass bound. Thus a positive edge would produce a true 230. Negating Z deals with the other shore.

## Exact named graph contradiction

The entire 48-site domain is regenerated in cnf.py. Each variable is a possible actual undirected edge between two named sites. Omit same-shore edges of any of the six ordinary fields or the eighteen independent 022s. Require the two edges in each A/B cell. For each ordinary field, a support site's opposite-shore neighbour count is exactly four; an outside named site's two shore counts agree and lie in 0,1,2. The high (height two) indicators are shared between its two shore counts. Among named sites there may be at most eight highs, at most eleven blinds, no edge between its highs, and at most two high neighbours of each support site. All follow from the [ordinary exterior census](../2026-12-31-ordinary-exterior-load-budget/README.md). The total named degree is at most fourteen. Each pair has at most two minus its adjacency many named common neighbours; use exact conjunction indicators. Every same-shore pair in each ordinary nucleus shares at least one opposite-shore neighbour in that nucleus (verify directly from the ordinary eight by eight deck). These are all necessary conditions on the 48 actual named vertices.

The standard-library generator represents Boolean cardinality bounds either by the explicit forbidden subsets or by a truncated unary prefix counter. In the latter, a true occurrence increases the forced prefix lower count; forbidding the final excess proves the at-most bound. An actual assignment satisfying a cardinality bound extends by its exact prefix counts, so this is a complete encoding of the required relaxation. No external neighbour completion, finite-rank computation, 022 exterior classification, cross-height quantitative restriction or missing 226 is used in the CNF.

It has 396 physical edge variables, 15,144 total variables and 85,524 clauses. The supplied proof consists of DRUP additions, independently verified by reverse unit propagation against the regenerated formula; deletion records can safely be ignored. There are 14,754 checked additions through the empty clause. The verifier does not call a SAT solver. The RUP checker is the exact previously used [eight-Fano checker](../2027-01-01-fano-eight-odd-support-twelve/rupcheck.cpp), included for a self-contained replay. Proof text is compressed losslessly and split into the accompanying ASCII shards; both its full digest and the generated DIMACS digest are verified.

Run `python3 -IBu verify.py` with Python standard library and g++ C++17. The signed-graph and physical checks together exclude the entire relation of at most six labels under the stated hypotheses.
