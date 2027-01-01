# At least two strong pairs at the Fano maximum

Zhang, Yongxian

In station rank 38, for arbitrary palette, if there are 26 different genuine Fano axes, at least **two** unordered pairs have absolute inner product four. The [four-at-a-point upper bound](../2027-01-01-fano-four-at-a-point-26-total/) already implies these strong pairs are a matching. In particular its residual domain for the number of strong pairs improves from 0..9 or 13 to **2..9 or 13**. This does not exclude the whole F=26 layer, nor its perfect-matching case.

The finite statement used here is hereditary: in any selected 25-axis family with no strong pair, if every axis has at least 14 blue neighbours (absolute product two), the total of its internal blue degrees is at most 358. Indeed for total at least 360 the 25 degrees have sum of binomial second moments at least 15·91+10·105=2415. This exceeds 8·binom(25,2)=2400, so a pair of weak anchors has at least nine common blue neighbours. Use the exact [two-root six-dimensional finite model and degree-aware branching proof](../2027-01-01-fano-four-contact-independent-26/). Normalize anchors e,a e' with a=1 or 2. The programme, unchanged, uses the 700 common-blue points in the 2800-point compatible pool, fixes two of the five required same-layer points by the stabilizer, and exhausts nine-point records followed by every compatible completion to 25. The red anchor enumerates 65,145,734 nine-point records and the blue 36,455,778; neither has a completion with minimum 14 and total 360. These are labelled records, not inequivalent configurations. The verifier never declares an unfinished search empty.

For the physical consequence write d_i for the strong degree, b_i for the blue degree and δ=4−k for the station support deficit. Let S_i,W_i be the support and blind sites of a Fano. Incidence gives
δ(S_i∪W_i)=2−2d_i and b_i=17−3d_i−δ(S_i).
In fact the 29 sites meet the support of i in 14 and each further support in 4 (weak) or 6 (strong); S_i alone meets the others in 1,2,4 according to product. Thus a strong endpoint has blue degree exactly 14; an unmatched axis has degree 15..17.

If there is one strong pair, remove either endpoint. Its partner keeps blue degree 14, all other vertices lose at most one blue neighbour, and the degree total remains at least 24·15+2·14−2·14=360. If there is no strong pair, remove a vertex of minimum blue degree, which is at most the average. The remaining degree total is at least (24/26) times the original, hence at least 360, and the minimum degree is at least 14. Both cases contradict the finite statement.

    python3 -IBu verify.py ../2027-01-01-fano-four-contact-independent-26

Only the Python standard library and a C++17 compiler are needed.
