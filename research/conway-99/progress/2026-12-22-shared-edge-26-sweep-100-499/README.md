# Conway 99: completed shared-dark-edge 26-site exclusion sweep

Author: Zhang, Yongxian

Scope: rank 38, final seven marking families, centered angle 2 between marked primary edges of the same physical triangle, with an actual shared dark edge. This is a conditional exclusion, not a solution of the graph problem.

The earlier broad five-absence sweep removed 431 of the 1,108 conservative representatives. In the narrower final-palette branch, the completed 677-representative sweep excludes a further 225, leaving 452 representatives with a feasible relaxation (not actual graphs). The first 39 are in [the preceding packet](../2026-12-22-shared-edge-26-sweep-000-099/README.md). The 186 additional exclusions here cover ranges 100–499. No entire representative was eliminated in ranges 500–676.

Across all 225 excluded representatives the generator rejects 4,856 boards: 3,291 strict integer prices, 1,472 group-interval contradictions, and 93 empty domains. This packet supplies the additional 4,021 boards (2,652, 1,291, 78 respectively). The independent replay of all four original range batches passed 55, 38, 40, and 53 complete representatives, respectively. All 186 IDs are distinct.

## Reproduction

Use the generator/verifier from the preceding packet, which regenerates every legal board for a claimed excluded representative and checks the exact integer inequalities and interval/empty-domain certificates. No LP solver is required for replay.

```sh
OPENBLAS_NUM_THREADS=1 python3 ../2026-12-22-shared-edge-26-sweep-000-099/verify.py certificates-*.json
```

Expected: PASS all 186 whole original representatives. The certificates are JSON arrays split purely for transport. See [summary.json](summary.json) for range counts. IDs closed in this additional packet: 110, 111, 112, 113, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 129, 131, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 155, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 180, 195, 196, 197, 199, 204, 205, 206, 208, 209, 211, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 243, 244, 259, 260, 277, 279, 281, 282, 284, 286, 288, 290, 292, 294, 296, 298, 299, 300, 306, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 366, 368, 380, 382, 402, 403, 404, 405, 406, 407, 409, 410, 411, 412, 413, 414, 415, 417, 418, 419, 420, 421, 423, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 444, 446, 447, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 494.

The 452 retained representatives have at least one board that survives this necessary-condition relaxation. No conclusion of realizability is implied.