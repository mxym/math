# A cost-30 charge-two field admits at most five compatible extreme 22-cocliques

Zhang, Yongxian

Fix one maximal determinant-49 extension. For any signed-unit charge-two norm-30 graph field b, consider eligible 22-cocliques C with b·c_C=15, where c_C=−1_C. The conclusion applies in particular to eligible b; the proof below does not require b itself to be eligible. Write P for its four positive stations, e for the number of their induced edges. The extreme family has size at most **5 if e=0, 3 if e=1, and 2 if e≥2**; the two in the last case must meet in fifteen. The bound 5 becomes 4 if the raw charge-one norm-25 shell vanishes (e.g. if both 016 and signed-unit 125 are absent). This is an incidence bound, not any rank or support exclusion.

**Physical input.** All charge-a fields have coordinate sum −11a, squared norm t, and A b=−4b−2a·1. The field c_C−b is neutral of norm22 and so is signed-unit: a coordinate of size≥2 would yield charge one of norm≤17 by translating its station, contradicting the charge-one minimum 21. This also gives P∩C=∅. Any two distinct eligible 22-cocliques meet in 1,8 or 15. The first cannot occur among the extremes, because c_C+c_D−b then has charge two and norm16<22. For an overlap-15 pair, each third eligible coclique meets both ends in one by the Fano endpoint intersection table. Hence whenever the family contains three, *all* mutual overlaps are eight. Sources: [Fano endpoint intersection table](../../marked-coset-shells/README.md), [extreme-angle counting and compatibility](../../unpublished-neighbor-sieve/shared-norm-18/three-neutral-hoffman.md), [short-shell classification and raw125 corrections](../../unpublished-neighbor-sieve/short-shell-moments.md).

**Proof.** For m distinct extremes with all overlaps eight let Y be the sum of their c_C and D=Σ_{p∈P}(3I−A)e_p. The raw data are
Y²=8m²+14m, D²=116−14e, b²=30, Y·D=16m, Y·b=15m, D·b=44.
Indeed b(p)=1, every extreme misses p, and (3I−A)²=21I−7A+2J. For m=6, Y+D−4b+1 has charge −1, norm 11−14e, below 21. For m=4, Y+D−3b+1 has charge −3, norm 41−14e, below 33 when e≥1. For m=2 with overlap eight, Y+D−2b has charge 4, norm 64−14e, below 44 when e≥2. This proves the three caps. For m=5, e=0, Y+D−3b+1 has charge −1 and norm25, giving a nonempty raw125 shell after sign reversal. If b is eligible, this last field is eligible as well (station and constant shifts preserve eligibility).

Consequently writing N230(e) for actual positive-charge eligible counts with e positive edges, and K_C for the literal angular incidence at 15, one has
  Σ_C K_C ≤ 5 N230(0) + 3 N230(1) + 2 Σ_{e≥2}N230(e).
This uses *one fixed extension*. Globally rank42 all 22-cocliques are native. An averaged chart with folded nonisotropic W230 and corresponding folded K230 divides both sides by the same eight. Do not substitute the rank40 graph-wide family for one H.
