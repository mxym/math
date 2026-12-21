# Eligible norm-16 fields: unconditional and conditional upper bounds in each maximal extension

Zhang, Yongxian · December 2026

Fix any maximal determinant-49 extension H of any hypothetical SRG(99,14,1,2). Write N for the actual oriented count of eligible neutral norm-16 fields (both signs, so N is even). The following rational certificates in the ordinary 115-coordinate fixed-H three-mark chart give:

| Eligible types missing in H | N at this H, every rank | Global N at rank 40, if listed types vanish graph-wide | Global N at rank 42, same condition |
| --- | ---: | ---: | ---: |
| none | 592 | 3700 | 592 |
| 018 | 538 | 3362 | 538 |
| 018 and 026 | 458 | 2862 | 458 |
| 018 and 337 | 516 | 3224 | 516 |

The four exact rational upper endpoints lie respectively between 592 and 593, 539 and 540, 458 and 459, and 516 and 517. In the second row the floor 539 is odd and drops to 538. The objective at fixed H is 8 times folded U016. The rank-40 whole-graph norm-16 count is 50/8 times the average actual eligible H population: an individual nonisotropic norm-2 class is perpendicular to 8 of the 50 isotropic lines of the original nonsplit four-space. This is also the native P=50 normalization. Round DOWN to the next even integer after multiplying the pointwise bound. Rank 42 has a unique maximal H. No improved whole-rank-38 cap is inferred from averaging; retain its stronger direct graph-wide bounds.

## An independent geometric two-axis proof (weaker numerically)

There is a physical explanation of an upper bound even without three-point linear identities. For every H, N≤2310, and N≤1154 if 018 is absent in H. These are conceptually different, not stronger numerical estimates than the table.

An eligible neutral field projects into the terminal anisotropic plane H-perp/H over F7, with quadratic value t modulo 7 for neutral squared norm t and ordinary bilinear dot product modulo 7. This plane is isometric to x²+y². Its norm-2 circle has 8 vectors: (±1,±1),(±3,0),(0,±3). Dot products between circle points have residues 0,±2,±3. For a fixed point v, dot +2 means v itself and dot −2 means −v (alternatively the difference or sum has square zero). Dot 0 places the second point on the unique orthogonal axis.

Use a seed (o,T), a positive root vertex and an independent triple of negative neighbors from its seven neighbor-pair axes. There are 99·binom(7,3)·8=27720 seeds. The rooted norm-16 geometry gives: any two distinct fields at a seed have no opposite signs and dot ≥5; if one is good (all three nonroot common neighbors of pairs in T are positive) their dot is ≥6. Indeed each field contains at least two of the three prescribed positive centers, in addition to the four root/parent sites. The known impossibility of a norm-14 difference of norm-16 fields and the neutral minimum 14 exclude dots ≥9 for distinct fields. Thus only dots 5 and 7 remain after the circle test. Dot 5 means opposite residues, dot 7 means perpendicular axes. No two field residues at the seed are equal. All axes used belong to a single pair of perpendicular axes, with at most two fields (antipodes) on each; an axis holding a good field must be a singleton (it cannot also have dot 5). Consequently if m is the number of fields and g the number good, m+g≤4. If 018 vanishes, even dot 7 is impossible since the difference is an eligible neutral norm-18 field, necessarily signed unit. This gives m+g≤2.

Each norm-16 field occurs at 8·4=32 seeds and is good at at least 16: at each of its eight positive vertices at least five of the six nonroot pair-centers among the four negative neighbors are positive, yielding at least two good triples. Summing m+g gives 48N≤4·27720, or 48N≤2·27720 with 018 absent. The latter gives N≤1155, even hence ≤1154. The argument uses neither 020 absence nor 026 absence. The seed and norm-14 difference facts are detailed in `unpublished-neighbor-sieve/shared-norm-18/norm16-good-triple-cube.md` and `unpublished-neighbor-sieve/norm16-packing.md`.

Run `python3 verify.py` alongside `caps.json.gz`. Uses no LP solver. Besides ordinary three-mark nonnegative rows, the only added rows negate types explicitly absent at the stated H. No new aggregate incidence bound is assumed in the exact chart.

Archive 52157 bytes SHA256 6e99e4ddae5d72b88574de59e8b9f75c8dcbfa39e34fbcc39ed3e9777eb19e7c.
