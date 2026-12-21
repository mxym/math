# At rank 40, at most fourteen exactly-three supports remain; only one omits 018

Zhang, Yongxian

For an SRG(99,14,1,2) of Seidel rank 40 over F7, among the twelve selected actual signed-unit markings, assume exactly three occur. If 018 is absent, those three must then be **024,026,230**. Equivalently, without 018 a graph at this rank either realizes this triple or at least four distinct types. In particular adding any one of the absences 024,026,230 forces at least four types when 018 is absent. This is graph-wide, covers arbitrary automorphism group, and does not rule out the last triple, or rank 40. No claim on the support size at rank 42 follows.

On the 139-dimensional original three-station chart for rank 40, for each three-set S use the same unweighted objective sum of the nine actual oriented counts N_i outside S. For 205/220 three-sets the included dual is a nonnegative linear combination of unconditional inequalities, plus exact equalities, giving a strictly positive rational lower bound for this sum. The remaining 15 are explicitly listed in the data; these were not counted as excluded even if a projected or floating probe appeared positive. By the unconditional injection N127≥N016 and the known theorem that even each individual maximal extension realizes three distinct types, the candidate (016,018,024) is also impossible. Indeed 016 would vanish, leaving at most two actual graph types. The 14 remaining triples are:

    016 018 127
    018 020 024    018 020 125
    018 024 026    018 024 121    018 024 125    018 024 127
    018 024 226    018 024 228    018 024 230    018 024 337
    018 125 127    018 125 230    024 026 230

Fewer than three types were already impossible; no test here asserts that any remaining support is realizable. Most of the 205 are consistent with earlier exclusions; this is not 205 newly excluded supports. Compare the earlier common-six and 32 rank-independent hit families and the 38/40 four-way hit; also the all-rank terminal-transfer and the 40/42 three-neutral-Hoffman exclusions. The 026,125,230 triple does not occur in the displayed residual list.

**Replay.** Reassemble the three numbered parts as `cat certificates.part00 certificates.part01 certificates.part02 > certificates.json.gz`; SHA-256 `dce16f4829f4b40e0e3af2486d1f6750ded590babbf00c94b23bbba40461340d`. Supply the rank40.json.gz from the original-three-station package (hash checked), with optional published unrestricted-colored-neighborhood archive (779e52f5); no optimizer required. Every used physical root row in the census comes from that unrestricted archive; no 018,026 or other absences are assumed in any of the 205 duals. The two non-atlas positive rows are the oriented Fano–Hoffman injection and the oriented 016→127 injection. All charges use actual P=50 rank-40 counts. Source rebuilding and the exact atom-index correspondence are documented with that atlas.
