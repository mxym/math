# Exact elimination of Q=8 on the terminal six-type face

Zhang, Yongxian

Scope: the rank-38 terminal six-type face, after H=0 and Q≤8; no assumption on the negative-triangle census of 337. Here Q is the charge-three native 339 stock with exactly one negative double (independent or adjacent positive singles), T is the nonliteral true native123 count, and E is its number of positive-edge flags. The [previously published affine bound](../2026-12-21-last-six-H0-Q-at-most-eight/README.md) gives T≤1 when Q=8. Since E is even and 0≤E≤T, the only branches are (Q,T,E)=(8,0,0),(8,1,0). The supplied exact Farkas identities eliminate both, proving Q≤7. Also verified, separately and without asserting Q=7 is impossible, are (7,1,0) and (7,2,0). At Q=7 the remaining T/E possibilities are (0,0) or (2,2). No lower cutoff on G337 is used.

| Q | T | E | original coordinates plus auxiliaries | positive terms | signed terms |
|---:|---:|---:|---:|---:|---:|
|8|0|0|143|42|97|
|8|1|0|144|46|94|
|7|1|0|144|46|94|
|7|2|0|144|46|94|

In each case the exact combined row equals the negative constant -1. Auxiliary F_Q in the positive-T rows counts failed single-shared-zero paths of Q0, so 0≤F_Q≤min(Q0,G). The local identities and complete physical inverse proofs are in the [companion geometric ledger](exact-E0-ledgers.md); they invoke the existing E=0 nine-slot decomposition and the one-sided no-extra-path theorem. For T=0 no F_Q coordinate is used; Q0 may still have productive shared-zero paths.

## Replay

Decode the certificate bytes as `H0-Q8-E0-close.json.gz` alongside `verify.py` (copy the supplied `-verify.py`). The gzip has SHA-256 `6dade1d47460e357567dc28cb1dc466388c9fabd0703bd38ace8bddb01d8001a` and 26,425 bytes. Use the same six pinned public upstream inputs as the [previous 143-coordinate envelope](../2026-12-21-last-six-one-sided-99207-100897/README.md), in the order atlas, stable38 archive, unres, convex, stock, joint. The first is the atlas JSON gzip; the second is the archive containing stable38.json; the final four may be their pinned public archives or inner JSON gzip files. The verifier checks exact hashes, sign orientation, no duplicate labels, absence of G337 cutoffs, and all original coordinates (plus F_Q where used). No optimizer, FLINT, third-party package, or unpublished input is used by the certificate.
