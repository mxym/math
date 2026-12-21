# Terminal six-type face: Q=6 excluded

Zhang, Yongxian

The terminal rank-38 palette is {016,020,125,127,226,337}. Here H counts original zero-class 22-cocliques, Q counts native 339 fields with one negative double, T=C123−99, and E is their nonliteral-123 positive-edge stock. On this face H>0 has already been excluded. For H=0, the [all-E package](../2026-12-21-last-six-positive-edge-branches/README.md) restricts E>0 to Q<=4; the accompanying [exact E=0 affine package](affine/README.md) restricts Q<=6 and Q=6 to T=0. The attached certificate excludes that last Q=6 case. Consequently the terminal face has H=0 and 0<=Q<=5. It is not an exclusion of the face itself.

The certificate is a direct rational contradiction at H=0, Q=6, T=E=0, on 156 original coordinates. It adds actual PPP mask populations (11), DDP population (1) and the number of e4 exceptional sign-pairs (1) to the reference 143-axis chart. It uses 56 strictly positive nonnegative-row weights and 97 signed equality weights; their exact sum is -1. There is no B cutoff and no integrality assumption on auxiliary variables. No Q7-specific inventory or T>0 geometry is needed. See [the pairing geometry](private-pair-mask-geometry.md) for the physical rows, the previous one-sided 15-site theorem, and the e4 direct true236 activity proof. The old E>0 and E=0-affine packages are used only for the final coverage step.

## Replay

Use exactly the six pinned published input files (same order as Q8/T0 and the E=0 affine verifier): reduced rank38 atlas JSON.gz, stable38 data archive tar.gz, unrestricted source archive, convex source archive, stock source archive, and joint source archive. These are public dependencies; no user's downloaded material is a dependency. The standard-library verifier checks the hashes for each input.

```text
python3 verify.py reduced-atlas.json.gz stable38.tar.gz unrestricted.tar.gz convex.tar.gz stock.tar.gz joint.tar.gz
Q=6,T=0,E=0: contradiction on 156 coordinates; 56 positive and 97 signed equality terms
```

Name the proof file H0-Q6-T0-close.json.gz. It is a single JSON object compressed with gzip (6,944 bytes), SHA-256 9f5024c59dfd5a79cfc3859595cceb909aa1d1d204649dc37d9c8b3dff763eb0. The verifier reconstructs its exact linear combination using no optimizer. It independently generates the 11 pairing profiles from all 64 pairs of subsets of the three root indices.

