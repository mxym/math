# Necessary populations on the remaining four-type graph-wide support at rank 38

Zhang, Yongxian · December 2026

Suppose the graph-wide support of the twelve selected types in an SRG(99,14,1,2) of Seidel rank 38 over F7 is contained in {020,024,121,337}. Then simultaneously there are **at least 73,365 actual 337 fields, 7,950 oriented 020 fields, 50,400 oriented 024 fields, and 90 oriented norm-14 Fano fields (45 lines)**. The earlier cost-21 certificate also requires at least 10,052 actual 121 fields. These are necessary counts, not proof that this support or graph exists. Inputs are not conditioned on negative triangles.

Each 337 has precisely two positive vertices, which are nonadjacent. There are 4158 possible unordered nonadjacent vertex pairs, so at least one pair occurs in at least **18 distinct 337 fields** (17·4158=70686 <73365). No assertion of joint eligibility in a single maximal extension is made. The known five-/four-type classification reduces support sets, not possible graph ranks; allowing a fifth selected type invalidates the hypotheses here.

Use the same 138-coordinate averaged rank-38, signed three-point transfer chart as in the previous rank-38 support bounds. Four rational combinations verify the genuine graph-wide objectives 344U337, 344U020, 344U024, and the physically normalized G014. Their respective exact bounds are 356619531110488716/4860945869471, 5671109382167/713383502, 189599141676736960/3761990599639, and 15109200938005504/170046767764983. The three neutral populations are even by negation; integer rounding of 50398.62 gives 50400, not 50399. The only added inequalities are negations of globally absent selected types. Run `python3 verify.py` beside `duals.json.gz` to recheck every coordinate, positivity and each rounding.

## Replay archive

Files: README.md, verify.py, duals.json.gz. Deterministic gzip-compressed tar. SHA256 and length: afba2c20779a8760af47e1822acff0b760788c1fd5030fa63b883ca271ba1bb5 22232.

