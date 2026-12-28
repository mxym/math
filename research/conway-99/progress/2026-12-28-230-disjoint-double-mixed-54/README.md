# A pure and a full adjacent-opposition red root cannot pay the same 230

Zhang, Yongxian

In the 00 double-root problem for a rank-38 fourth-support genuine 230, the mixed pure-red/b22 configuration is impossible. This physical proof does not invoke the separate global exclusion of pure-red axes. It completes the two-root result together with the pure/pure and [b22/b22 exclusions](https://github.com/mxym/math/commit/cde489a81233462eea191f384bd5fe46465e44a7). It does not restrict an individual one-root or unrooted 230 by itself and is not the nonexistence of the graph.

Use exactly the previous b22/b22 verifier's complete mother construction and population transport. Of the 2,816 mixed mother rows, 576 match the full 26-station b22 ledger, with 3,712 possible identifications and complete 26-point adjacency matrices. The other red pair is pure: its two ordinary 016 supports share only their two common positive roots. In a mixed row the full union B of the four source supports has 50 sites. After installing the full 26-station graph, the checker verifies for each positive p in P={0,1,2,3} that its degree into B already equals 12; and each of the four cross nonedges 02,03,12,13 already has one common neighbor there. On any outside station w equals minus its number of neighbors in 01 and also minus its number of neighbors in 23. Exactly four exterior negatives must therefore occur: *one* y_c for each cross pair c, adjacent to the two coordinates of c and no other positive. These four complete each of the four 14-neighborhoods, and complete the negative shore (22 in B, four outside). The other 45 stations have no neighbor in P and are zero in w.

Construct every possible neighborhood of each named site s on B, respecting the complete b22 core/exterior word domain and both other ordinary 016 cores (an interior native row is fixed, otherwise use all 113 possible external 016 words). All overlaps must agree and new commoners may not overspend SRG pair capacities. For an incoming y_c impose its exact P-mask c. Lift each 50-bit row h to the entire 54-point board by adjoining each possible four-bit t of adjacencies to y_02,y_03,y_12,y_13. For s distinct from the four positives, retain only
   
    |{c : t_c=1 and p in c}| = 2 − h_p − |h intersect N_B(p)|     (all four p),
    |t| = 4 + 4w(s) + |h intersect P| − |h intersect N_w(B)|.

The first equation uses complete positive neighborhoods; the second uses the complete set of w-negative sites and the signed 230 equation. At a positive site its four new bits are fixed. At y_c its own bit is zero. This enumerates full actual 54-bit candidate rows rather than four independent margin totals.

Finally, for each row at each i require a partner row at every j different from i having symmetric ij/ji bits and at most 2−Aij common 1-bits. Remove any candidate with a missing partner and repeat. All **3,712** complete26 choices have individual nonempty site domains at first, but all acquire an empty domain during this integer consistency check. There is no search-depth or floating-point cutoff.

Reproduce with standard Python 3 and a C++17 compiler:
    
    python3 -B verify.py OLD00_DIR OLD26_DIR work_b22_ledgers.dat PUBLISHED_B22_DOUBLE_PACKET_DIR

The first three arguments are the same as in the b22/b22 proof. The final argument is the preceding b22/b22 packet containing its public SHA-pinned verifier. The wrapper reuses its original 00 and complete26 stream unaltered, replacing only the separate final checker. It makes no opacity-based use of a precomputed list of chosen layouts.
