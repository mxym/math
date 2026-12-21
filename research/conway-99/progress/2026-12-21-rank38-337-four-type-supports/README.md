# Nine further four-type supports are impossible graph-wide at rank 38

Zhang, Yongxian · December 2026

For a hypothetical SRG(99,14,1,2) whose Seidel matrix has rank 38 over F7, suppose 018 and 026 are absent **from the entire graph**. If there are only four distinct graph-wide types among the twelve selected types, they must be 337 and one of the following triples:

* 016, 127, 230
* 020, 024, 121
* 020, 121, 125
* 024, 121, 230
* 121, 125, 230.

Reason: each maximal determinant-49 extension must realize at least four eligible types, and is restricted to the graph-wide four, so it realizes precisely the same four. The 70 four-support exclusions valid within every extension therefore first leave 14 possibilities. The new nine exact identities in the 138-coordinate rank-38 averaged transfer chart exclude nine of these as **whole-graph** supports; they make no assertion about the support of a particular extension on their own. The other five are not proven realizable.

For an indicated four-type set S, the objective is the whole-graph count outside S, namely 344 times the sum of folded coordinates of the selected types not in S (all have nonzero residual norm). Each identity proves a strictly positive lower bound, printed by the verifier after integer rounding. The only extra rows beyond the ordinary nonnegative rows of the preexisting rank-38 transfer chart are -U018 and -U026, justified by their graph-wide absence. No negative-triangle, 040, Fano, or floating feasibility assumption is used. In particular if one of 226 and 228 occurs in this branch, at least five selected types occur globally; if 121 does not occur and the graph has just four, those four must be 016,127,230,337, and conversely each remaining support without 016 contains 121. This does not exclude rank 38.

Run `python3 verify.py` next to `r38-duals.json.gz`. The standard-library verifier checks all nine rational identities across every one of their 138 coefficients, the signs of every multiplier, coverage relative to the preceding fourteen supports, and the exact five named outputs. Data contains only the native fields and actual inequalities used. Chart provenance: the same 138-dimensional signed-transfer chart used by the earlier rank-38 population bounds.

## Replay archive

Files: README.md, verify.py, r38-duals.json.gz. Deterministic gzip-compressed tar. SHA256 and length: 8ce6434719b1fc20371213986ad5d46d8445dfd230a7f4c9daf6f83045abde10 78281.
