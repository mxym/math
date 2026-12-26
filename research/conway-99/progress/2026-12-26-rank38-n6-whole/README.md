# Closing the native six-123 layer on both fourth-entry no-125 supports

Zhang, Yongxian. December 26, 2026.

**Scope.** Rank 38, no true 018, 026 or 125. Both surviving native supports in this face are included; do not infer exclusion of this face, any 125-present support, or the full graph.

Let D be the number of unoriented real 016 fields, N the number of native signed-unit 123 fields, and L the number of unoriented Fano directions (G014 / 2, not the oriented population). Suppose N = 6. The zero-illumination and locked-edge theorem [d8af5c47af2f08891b078eee1e92353bba8c3058] gives D >= 395, E = 0, and every such 123 field orthogonal to the real 016 fields with its positive shore independent. Select one of the six. Its transversal slot price [f35e5c5c7d73e719782c31302aab5b8218d63f8b] gives D <= 397. The common Fano price [38fba4c345cf3974f4b6dbca6aaf2f6ebfc97044] gives 1152 D + 154 L <= 458178, even after forgetting its additional nonnegative orthogonal Fano penalty.

The original 221-coordinate cone on the whole fourth no-125 face, subject only to N=6, D fixed and E=0, gives the following independent prices:

| D | exact lower bound on L | integer lower bound | excess over 458178 |
|---|---:|---:|---:|
|395|17983/488|37|2560|
|396|2499/200|13|16|
|397|403/40|11|860|

Each excess is **strictly positive**. This excludes N=6 in its entirety on both supports. In particular the remaining interval is N=0,...,5 after the earlier N>=7 exclusions.

**Reproduction.** The checker uses Python 3 standard library and the parent source pinned by SHA-256. Supply the original three station/triangle source files, joint angle package, the H0 stock reader and certificates, and the pinned nine-layer verifier exactly as in the earlier exact 221-coordinate certificates (e.g. 6d66a198996bda3aaf3b768fcb363b6c2fbb7fb4). Run:

```
python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py
```

For each D, the serialized certificate writes L as a nonnegative combination of valid inequalities, an unrestricted combination of exact equalities, and the reported constant. The reader checks every rational coefficient sign, every original row name, every coordinate of this identity, and the final integer contradictions. The D=396 step requires integrality; the nonintegral lower bound must not be inserted without rounding. No LP solver or floating tolerances are used by the verifier.


Independent cold replay passed all 221 original coordinates for each layer and reproduced the three positive strict margins 2560,16,860. Together with the previously verified Fano tariff this is the full six-field exclusion on both no-125 supports.
