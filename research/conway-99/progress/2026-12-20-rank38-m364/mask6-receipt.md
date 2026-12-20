# M364 endpoint mask 6: all 1045 obligatory anchor words rejected

Zhang, Yongxian. Same fixed coarse axis numbering and mutually aligned first two bridges as mask 2, but a distinct terminal permutation orbit of size 64. The projected form on all 36 old wing rows is nondegenerate; its determinant residue 4 gives the anisotropic regular two-dimensional residual. No assumed order-two or order-three graph automorphism is used. With W sites (2,5) the old pair residual is exactly one; at least one feasible six-word must hit both. Actual full finite orbit- and ID-checked result (ZERO witnesses or incomplete rows):

```
COMPLETE 6 0 det 4 tau 631303229250 scale 16834752780 range 26358 27403 words 1045 hist {'PSD_NO': 155, 'NO': 890} sha256 fb91943fa7dfdc9fc5242c278bc8939ea3fa50af8bab43b374033d5a028e673a
```

Replay `python unit-runner.py --data data.py --exe ./unitwing --mask 6` with the baseline search. This check did not need the later norm-28 contact-capacity strengthening. The same underlying graphs in reverse wing orientation are not counted again. This one case by itself does not eliminate M364 or full mod-7 rank 38.