# Rank 42 no-Fano endpoint: 49 native Hoffman cocliques and 20 genuine 335 fields

Zhang, Yongxian.

Assume the previously reduced no-Fano rank-42 signed palette `026−,125+,230+`, M=49 native Hoffman 22-cocliques and 20 genuine 335 fields. In the ordinary shell normalization Y=20/8=5/2. The directed 4,480-row phase census at commit d1fa26ccc3780fd1c4e90df561ed396d1b41eae1 gives exactly one possible 444 average, t=1/2, and W is even. This excludes this inventory, **not all M=49**.

## Reproduction

Use the four pinned input verifier paths in the order Y8 complete, Y16 t0, Y16 t2, M50 Y36/32; leave their published sidecars beside them. Concatenate this package's four `prices0` through `prices3` consecutively without inserting linebreaks as `verify.prices` beside the corrected `verify.py`. Run

```
python verify.py Y8/verify.py Y16-t0/verify.py Y16-t2/verify.py M50-Y36-32/verify.py 49 20
```

The exact verifier regenerates all nonempty original (W,E) groups, not only a list of hard tail triples. E counts genuine 123 fields with a positive edge; T counts unordered overlap-eight coclique pairs. The integer initial scalar domain has 2,603 nonempty groups with W from 514 to 612. No group has a surviving T. The full run ends `PHASEEND 49 5/2 1/2 groups,failed 2603 0 band 514 612` and `VERIFIED native 335 total 20 at M= 49 phases: [0]`.

## Three families of valid prices, used disjunctively as exclusions

* Retain the inherited fixed-point/shell moment and original physical transport prices, including both steps of the real neighbor transport. For each weight field the first transport has row mass 14 times its vertex mass and weighted target occupation 4(M−a) times that mass; the second uses the actual strongly regular identity A²+A=12I+2J. The previous E-edge and 339 residual inequalities remain separate necessary conditions; the physical low flags reserve at most 2R after subtracting the marked high partners. Neither a missing low flag nor a fictitious new 339 is counted.
* The JSON entry `baseline` contains seven older scalar-angular certificates. They are decoded using their **own** price kernel `RT` in the verifier: this kernel uses the true six (positive,negative) intersection classes of a genuine 123 with each native coclique, marked-primary pair marginals, and nonnegative residual 339/coclique angle classes. Residual 339 are separated by the presence of a negative double site; the genuine low classes with three or four positives retain their respective flag charges. Apply each frozen scalar certificate separately at exactly the same (t,W,E,T), including the 2R reserve. The two-hop equations and 339/028 station decompositions retain their original meanings. These are not new six-square prices retrofitted to an old dual vector.
* The five entries in `49:20.new` represent a different, jointly strengthened physical relaxation (`NT`). Each of the six shells 125,230,232,333,335,444 has one common squared projection total, rather than allowing distinct copies for different harmonic inequalities. The allowed fixed-Hoffman projection differences are multiples of 7, giving valid linear supporting rows for the squares on the lattice. All marked endpoints, 339 reserves, and first/second neighbor transport rows refer to the same physical quantities throughout one certificate.

For every integer T at every feasible (W,E), it suffices that **one** of these independent necessary systems has a strictly positive exclusion price. Lower bounds from the families are joined by maximum, not by summing prices or by combining their auxiliary variables. The actual integer verification includes the signed, exact row weights; no optimizer, floating point tolerance, or input list of residual triples is used to declare an exclusion. In particular, the old scalar certificates cannot simply be omitted: for example the early reduced-only replay did not cover (516,318,947), whereas the corrected verifier includes the missing old price and closes it. The complete corrected replay, rather than the reduced-only run, is the proof.
Independent exact replay: the corrected code and complete four-piece price list regenerated all 2,603 W/E groups, W514..612, all allowed integer T, zero failures. In particular this final replay supersedes the incomplete earlier packaging and was independently executed from a fresh cloud directory.
