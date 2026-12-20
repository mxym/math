# The rank-35 old principal block in the three exceptional M #364 endpoint orbits

This is a continuation of the rank-38 conditional triangle-wing exclusion search. It does not recheck the excluded *global* rank 36. The three exceptional endpoint masks have old 36-by-36 wing Gram rank 35 over F7, despite the ambient rank-38 assumption.

Split off a nondegenerate 35-dimensional span U of old rows; let V=U^perp, so dim V=3, with determinant square class equal to det U since the full determinant class is square. Choose a generator l for the nullspace of the old wing Gram, normalizing its coordinate at the omitted pivot site to 1. It has sum zero as the constant row eigenvalue is 4. Its *actual* mark n=sum l_i m_i is therefore an isotropic vector in V, and for any far vertex x its mandatory pairing with r_x is -l dot C_x. There are precisely two geometric cases before inspecting the rest of the graph.

1. n=0, hence -l dot C_x=0 for every far word. The three-dimensional complement is unrestricted as a ternary form. A zero-norm root needs the zero-vector and nonzero-null orbits; all nonzero roots of a prescribed nonzero norm form one orbit.
2. n is nonzero isotropic. All such vectors form one orbit, so fix one actual ternary n. Search far residuals with their specified norm and specified pairing u=-l dot C_x with n; only quotient by the subgroup fixing n. When u is nonzero every norm gives one orbit. When u=0, zero norm gives seven distinct orbits (the scalars of n, fixed pointwise); a nonzero norm gives one orbit if it is in the square class of the line n^perp/<n>, zero otherwise. Since a hyperbolic pair has determinant -1, this line has square class minus the class of det U.

The code does not need these orbit claims as a black box: enumerate ordered triples of new basis vectors having the diagonal Gram diag(1,1,k), with k=1 or 3; there are precisely 672 resulting isometries and 14 fix the chosen n pointwise. For each admissible root residual iterate minimum-index representatives, recomputing the root stabilizer for the first far neighbor. In case 1 restrict the entire footprint pool, not merely the anchored row, to current zero. Actual near Gram pairings and exact real Schur tests are as before. The compact replayer additionally verifies the orbit counts against the preceding scalar formulas and checks that every root footprint is covered.

**Verified case-1 result.** On each of the three exceptional masks, a root with zero actual old null mark is impossible. The necessary old pair P2,P5 requires at least one of the 1045 footprints; below are three independent complete receipts, with the output IDs and orbit counts rechecked. Each NO is one residual root orbit (for a zero norm, two orbits may occur), not a second count of external words. This does not eliminate *case 2*.

```
COMPLETE 0 0 det 1 tau 627894426600 scale 41859628440 range 26358 27403 words 1045 hist {'PSD_NO': 159, 'CURRENT_NO': 742, 'NO': 156} sha256 221c5005edda777b8db6a369b01b3a4a6ab96744fe1b81589997ce94062d6ef9
COMPLETE 36 0 det 3 tau 636034944951 scale 15704566542 range 26358 27403 words 1045 hist {'PSD_NO': 154, 'CURRENT_NO': 767, 'NO': 142} sha256 46885f5029ab41d371500d7e9c009b2b17c453cbde960674a5037013d753ae16
COMPLETE 54 0 det 4 tau 640951215975 scale 3165191190 range 26358 27403 words 1045 hist {'PSD_NO': 141, 'CURRENT_NO': 782, 'NO': 136} sha256 df8be6527ce8286146e6dfdd0088be5e70371525c894aefc7b27a82d176bb881
```

Source: tern-data.py and tern-star.cpp; to regenerate one mask use e.g. `python tern-data.py 0 | ./ternwing 26358 27403 2 5 -1 -1 0 0 1`. For the nonzero-null branch use the final integers `1 2`. The wrapper unit-runner.py supplies an additional check of distinct IDs, root-orbit counts, exit status, and counts/digest of normalized search records.
