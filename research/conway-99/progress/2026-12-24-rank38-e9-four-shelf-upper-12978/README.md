# Global angle-nine exclusion tightens the pure rank-38 eighteen face

Zhang, Yongxian

If a Conway 99 graph has modular rank 38 and its raw inventories G016, G026 and G337 vanish, then **G018 ≤ 12978** (both orientations counted). No other raw or primitive inventory is assumed absent. The previous four-shelf upper bound 14636 did not eliminate this face; neither does this one.

Use the complete 155-coordinate four-shelf presentation of commit 236930d2f7afa3cb378fa5bef28af852f411d848, directory `research/conway-99/progress/2026-12-24-rank38-four-shelf-7952`. All cross-terms are the *same* physical unordered four-source complexes there; they are not independent copies. As absolute product nine between two genuine 018 fields is unconditionally impossible (bae7f7c414e2ed78ac92581b54b116fcf463504d), there are no 018 decompositions of a genuine 018 axis. Hence its nonnegative cross-terms x4, y3, z7 (and zz9) vanish. In particular the new row cross18max is −x4−y3−z7 ≥ 0. Write L for the number of unoriented real 022 lines. The already certified sphere cut E7² ≤ 38L(E7+4U0) of 394810f9803970032b6c9910e8bdc3b178fc61a4 gives the additional linear row 1444L−38E7+152U0 ≥ 0 by (E7−38L)²≥0 (and the zero-L case directly). Other rows used below are exactly the public earlier four-shelf rows.

Combining 58 nonnegative rows and 39 signed equalities gives the rational upper bound 6673772739199204971848535803839488/514174898870428011524014407565 strictly between 12979 and 12980. Antipodes make G018 even. The verifier explicitly checks all 155 entries with rational arithmetic, using the unchanged sphere.py from the four-shelf directory. Put verify.py, sphere.py and upper-price.json together, then run `python -I verify.py /path/to/atlas-and-unres` on the same two public compressed inputs and uncompressed SHA-256s specified in the four-shelf paper. No external solver is needed.

Independent cold replay passed all 155 coordinates, 58 nonnegative prices and 39 signed equalities, with the exact rational constant above.
