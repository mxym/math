# The remaining H=0 terminal rank-38 six-type face: 99,190 ≤ G337 ≤ 101,302

Zhang, Yongxian

Scope: rank 38, selected families exactly {016,020,125,127,226,337}, no negative-triangle hypothesis. Write H for the actual native Hoffman 22-coclique count and Q for the number of native339s with exactly one negative double. The [companion H1 closure](../2026-12-21-last-six-no-native-Hoffman/README.md) and earlier H≥2 exclusion show that H=0 is required on this terminal face. The present 18 exact 143-coordinate certificates are conditional solely on H=0 and their specified Q split, except for the final conditional high-G337 Q cap.

| Actual Q | Lower G337 | Upper G337 |
|:---|---:|---:|
| 0 | 99,190 | 100,914 |
| 1 | 99,218 | 101,302 |
| 2 | 99,251 | 101,226 |
| 3 | 99,284 | 101,046 |
| 4 | 99,339 | 100,865 |
| 5 | 99,395 | 100,684 |
| 6 | 99,450 | 100,504 |
| ≥7 | 99,506 | 100,323 |

The last range is a single free-Q linear certificate with \(Q\ge7\), *not* an extrapolation of the fixed-Q rows. The same free-Q proof directly gives \(Q\le10\). An independent further combination gives \(Q\le8\) if \(G337\ge100,000\). It uses that threshold on precisely that one certificate, not in either endpoint or in the unconditional Q cap.

## Inputs and provenance

The same six public pinned files as in the previous H1 certificate are used, including the original 138 reduced atlas, the stable38 archive, and the four selected public cone/geometry sources. The final five coordinates are the prior physical ledger extension. The [companion graph proofs](joint-D0-and-fifth.md) provides all newly active physical rows:
* the earlier **paired usable D0 no-double-C6 lemma** actually prohibits any one secondary D0 path in either usable orientation, because that path's required companion would be the other secondary D0 path on the opposite sign;
* private and fifth nonsaturated reverses are disjoint at the output where the private charge needs both isolate defects; the marked opposite-cap and surviving-path argument proves this, not a blanket injection assertion for fifth reverses;
* same-source joint parity − bad-mark payment, and the alternate old no-double rows;
* one-sided fifth-edge or edge-deficit accounting;
* the all-T local failed-pair charge \(F\le2D-4M\), with a separate literal proof of the no-three common-zero and independence checks.

The pure143 checker retains only the necessary rows for these certificates and independently reconstructs each fraction equality. It does not use the exploratory floating-point solver, a worst-Q reuse assumption, the newer crossed-one-sided strengthening, or the conditional T splits.

## Standard-library replay

Keep the four gzip files next to `verify.py`. Run `python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source` with the [same six pinned public inputs](../2026-12-21-last-six-H1-Q02/README.md). Omitting any extra argument checks all 18 records; supplying indices 0..3 as extra arguments replays only those data groups. The exact byte counts and SHA-256 hashes of the four decoded gzip files are:

    H0-envelope-0.json.gz 24555 877938c5ff6e7fde2dc474cb1103b517fb10fd084281a6c86b6ae6352c9a2237
    H0-envelope-1.json.gz 25492 bfbb910177e01b97590b1e0cf134f0b5c8bc65ce5e177c033746f83461ac1414
    H0-envelope-2.json.gz 25360 466be675821a0d8a77110ba0bc78cc04afcc13237f330f4600e161282fd6dfb4
    H0-envelope-3.json.gz 38615 43b4f102d74c59ac9abd4e0c0ec7ec7d5975f8f8157e441761ccfd05da582af4

Each record has been replayed independently of the generating solver. This is a two-sided necessary census interval and does not exclude the H=0 face or settle Conway 99.
