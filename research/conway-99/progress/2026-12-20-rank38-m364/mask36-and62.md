# Two additional double-aligned M364 terminal orbits: masks 36 and 62

Zhang, Yongxian. These are two complete *individual* mask orbits from the 32-mask atlas of the specific M364 wing shape, each representing 64 of the 2,048 indicated transfers. The cumulative verified masks are now {0,2,4,6,8,36,62}, seven of 32. Excluding these completions neither eliminates M364 as a whole nor asserts that every hypothetical rank-38 graph has a double-aligned triangle. M364's old 39 sites contain prisms.

**Mask 36.** The exceptional old finite nondegenerate block has rank 35, nonsquare determinant 3 modulo 7, and spanning tree count 636034944951. Therefore the residual is ternary and both possible boundary-current orbits, zero and nonzero, must be covered. The 1,045 original far words that cover the specified mandatory near pair again have IDs 26358 through 27402 inclusive. Repeat the two mask-0 commands for the ternary solver from the previous package with mask 36 in place of 0; zero node cap, same basis/threshold51. Neither mode has a witness.
```text
COMPLETE 36 0 det 3 tau 636034944951 scale 15704566542 range 26358 27403 words 1045 hist {'PSD_NO': 154, 'CURRENT_NO': 767, 'NO': 142} sha256 46885f5029ab41d371500d7e9c009b2b17c453cbde960674a5037013d753ae16
COMPLETE 36 1 det 3 tau 636034944951 scale 15704566542 range 26358 27403 words 1045 hist {'PSD_NO': 154, 'NO': 949, 'NO_ORBIT': 50} sha256 cc8e59ee839fd2e520620085e8684221941b05d194ce481c779843b3002b44ef
```

**Mask 62.** This assignment has old rank 36 and square discriminant 1. Use the separate near-site ten-neighbor algorithm whose full dependency sources are included as nearbank.py (NumPy) and nearcheck.js (Node). For a near site outside a transversal triangle, its two cross-wing neighbors each require a different far cap. Those two far sites are isolated inside the induced ten-neighbor far subgraph, while the remaining eight sites induce exactly four disjoint edges. The bank checks local common-neighbor upper bounds, both real spectral projections, and a common finite residual plane, and exhausts the two cap choices and the four edges. The old root/site indexing for the input selects site 3, not site 32; the value 32 in the console's model row is the number `D.capmin` recorded by the generic bank. The 1,025 mandatory first-cap classes are all singletons. For each class the replayer requires that every second cap was examined and rejects any unresolved outcome. In total the five internal status counts are [1033654,373,375348,0,0]; specifically zero successful or ambiguous full stars. This is an exclusion even allowing prisms elsewhere.

Use `OPENBLAS_NUM_THREADS=1 python3 nearqueue.py 62`. The script regenerates the normalized last matching from the six axis-pair codes and mask and uses a temporary JSON file only for memory-efficient delivery to Node. The checksum excludes the machine-dependent timing column.
```text
NBANK 62 36 1 32 1025 1025
NDONE 62 0 1025 1025 1025 1025 {0: 1033654, 1: 373, 2: 375348, 3: 0, 4: 0} ad24f65460dce420751e805c7d2ebad2f498b0203462b0ab45135cad18751865
```