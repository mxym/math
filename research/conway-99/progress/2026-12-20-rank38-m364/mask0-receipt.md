# M364 endpoint mask 0: both possible images of its old radical close

Zhang, Yongxian. The regular basis of the 36 wing rows has mod-seven rank 35. The three-dimensional ambient complement is not a proof of global rank 35. The omitted old radical may map either to zero or to a nonzero isotropic vector, up to orthogonal isometry. In each case the independent reader checked every required footprint containing W sites 2 and 5 (their old common-neighbor residual is exactly 1), plus the exact expected count of root-vector orbits for its residue and prescribed pairing. Every full root row was rejected. Reproduce using the generic ternary data and search sources already provided, with `unit-runner.py --data tern-data.py --exe ./ternwing --mask 0 --ternary --mode 0` and then `--mode 1`. No external SAT solver or symmetry of the putative 99-point graph is involved. Word IDs are 0-based with high endpoint exclusive. The number of NO rows counts vector orbits, not distinct words.

```
COMPLETE 0 0 det 1 tau 627894426600 scale 41859628440 range 26358 27403 words 1045 hist {'PSD_NO': 159, 'CURRENT_NO': 742, 'NO': 156} sha256 221c5005edda777b8db6a369b01b3a4a6ab96744fe1b81589997ce94062d6ef9
COMPLETE 0 1 det 1 tau 627894426600 scale 41859628440 range 26358 27403 words 1045 hist {'PSD_NO': 159, 'NO': 883, 'NO_ORBIT': 75} sha256 04028020beb35b88c93ecda72f8a1dcd36e85aaadbb1589fec5384d1c8cc9e48
```

The normalized log hash is taken after stripping wall times, not from a binary executable. This covers all 64 labeled double-aligned terminal permutations in the fixed coarse chart belonging to this mask orbit; it alone does not eliminate coarse M364, unconditionally all triangle roots, or rank 38.