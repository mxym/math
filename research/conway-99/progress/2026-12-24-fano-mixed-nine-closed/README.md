# Nine further mixed Fano–016–018 cores excluded

Zhang, Yongxian

In the all-rank classification in c3b5c0db485d51403824fce5062b5c9f4c54904c, nine of the ten necessary 30-site cores have no graph extension: (7,6), (42,0), (70,22), (71,0), (75,0), (76,7), (81,2), (142,1), (152,1). The one remaining necessary core is (142,3). This stage does not claim an exclusion of the whole mixed class.

At a named induced core with adjacency rows B, each as-yet unnamed vertex has a word m recording its neighbors in B. Write z_m for the number of such vertices. Retain the previous single-vertex, named-pair and blank-set equalities Tz=r and integer bounds l<=z<=h. For any two candidate exterior words m,u to be adjacent it is necessary that they have at most one common named neighbor, do not both describe Fano blanks, and do not put an endpoint inside a class where its prospective partner needs zero exterior neighbors. Each word m has 14−|m| exterior neighbors; for named j it needs 2−1_{j∈m}−|m∩B_j| of them adjacent to j. The two known blank-class neighbor totals are obtained by subtracting named neighbors from the totals 3t (Fano exterior) and k₂+3t−2 (016 exterior), as in the previous proof. These formulas also give exact totals for the complementary classes.

For a fixed source type i and target class j, let Q be the exterior neighbor quota per source and U the set of compatible target types in class j. In the used price rows i does not belong to U, as is explicitly checked. For any S⊆U there are at most h_u z_i edges to type u∈S, and at most h_i z_u edges to any other u. Hence
`(Q−Σ_{u∈S} h_u) z_i − h_i Σ_{u∈U\S} z_u ≤ 0`.
These rows are used with nonnegative integer prices. Write H for them, p for arbitrary signed equality prices and q≥0 for inequality prices. Every certified leaf either fails integer bound propagation or has
`p(r−Tl)+qHl > Σ_i (h_i−l_i) max(0,(pT−qH)_i)`,
which is impossible if z exists.

Some roots use the following additional exact word filter. The SRG eigenvalues 14,3,−4 show that both 27I−9A+J and 44I+11A−2J are positive semidefinite (direct substitution on the three eigenspaces). The principal submatrix including any one true exterior word is therefore positive semidefinite for both matrices. The checker performs this necessary test by fraction-free elimination with integer pivots, explicitly enforcing a zero pivot's vanishing residual row; no floating-point rank test is trusted.

When a certificate branches, either one word has positive proved lower bound, or a named incidence row has positive right-hand side. In the latter case at least one of its still admissible supporting words must be realized. The verifier demands every such choice. Name one vertex of its type, retain both possible adjacency bits for all remaining words unless already impossible by common-neighbor capacities, and reapply the same test. Empty integral boxes and every strict leaf are recomputed from the core. The self-contained standard-library checker regenerates the original 30-site boards; run `python -I verify-nine.py nine-prices.json`.