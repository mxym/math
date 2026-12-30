# The 4+4+2 independent ten has uniform angle four and a two-cap 230

Zhang, Yongxian

Take the native-C rank-38 J=1 pencil of the [two-mark theorem](https://github.com/mxym/math/commit/0c803ae1678cec7bafc060af604141388eaa7994). The 018 signed spectrum is 0,±1,±2,±3,±4,±7. There is no genuine 016/020/024/026/226; true 228 is allowed. Orient each line positive on I={p,q}⊂C and denote the common neighbors by a,b. Suppose ten distinct participants have no product seven, with four using only a as negative, four using only b and two using both. (The previous cap census has another possible 3+3+4 type, not addressed here.) Write S for their sum, D=d_p+d_q, and R for the four additional C-neighbors of the two caps. Use D_R=Σ_{r∈R}d_r; the four actual sites form an independent set since they are in C.

**Every single one of the 45 pair products is 4.** The entire C restriction of S has sorted values 10 twice, −2 four times at R, −1 twelve times and 0 four times. There is a genuine 230 of C sum −8 with exactly two positives on each cap's exterior neighbors and no positive elsewhere. This does not exclude the configuration.

The two single-cap quartets each use every one of the four slots at their omitted cap exactly twice, by the two-mark paper (apply its three-negative-contact lemma). Every source uses exactly two, so none of its far positives are adjacent to the omitted cap. In particular S takes values 10 at p,q, −6 at both caps, and −2 on all eight slots (four mates and four extra C sites). Other sources vanish at these slots, by the actual-cap geometry in the [cap census](https://github.com/mxym/math/commit/1548be7517734d944401268e6087f947ef2c5dea).

The remaining scalar sums on disjoint groups of sites are:
~~~
C outside I and R:                −12 on 16 sites
each ordinary exclusive wing:     −24 on 10 sites
each eight far cap-neighbors:      12 on  8 sites
other blind exterior sites:        44 on 35 sites
~~~
These are valid for both t=2 and t=3 double-cap participants. Indeed each contributes two negative sites per wing; each single contributes three, giving 28 before subtracting two mates of occupancy two. On C the sum is zero. Within the 51 blind exterior sites each single contributes 7 and each double contributes 6; subtract 24 for the cap-neighbors. Applying the integer equalization bound to the four rows above and adding the named squares gives S²≥538. Since all pair products are 2,3 or 4, S²=540−2e3−4e2. Thus e2=0 and e3≤1.

In particular the C squared mass has only the values σ=228 or 230, the latter only when S²=540: the named positions give 216 and the remaining sixteen integers of sum −12 need at least 12, with all excesses even. To rule out σ=230, put
~~~
Z=3S−Σ_{x∈C} S(x)d_x.
~~~
This is neutral because S(C)=0. On C it vanishes, and Z²=9S²−21σ by d_x·S=7S(x) and the Gram 21I+2J of the 22 stations. At each of a,b it takes −18+10+10−2−2=−2. If σ=230 then Z²=30, so Z+d_a+d_b has charge two and squared norm 30+50−56=24. The whole raw charge-two norm-24 shell is empty (the universal [short-shell proof](https://github.com/mxym/math/commit/42bb8fdb1894eebc6601aa08b8ba849603091472) uses this same prerequisite). Therefore σ=228: all sixteen ordinary C entries are 0 or −1 as claimed.

Consider this additional field, different in its marked caps from the two single-cap quartet receipts:
~~~
K = −S+3D−D_R−d_a−d_b−1_C.
~~~
The part after −S has squared norm 610, and its product with S is 560: D·S=140, D_R·S=−56 and (d_a+d_b)·S=−84. Thus K²=S²−510, namely 30 or 28; it has charge two and is genuine at both costs. A positive double corrects down to charge one below 21; a negative double corrects up to charge three at most 33 with a positive pivot (or violates its mass bound for larger magnitude). On C this field vanishes at p,q, is −1 at the four extra sites R, and on the other sixteen has value −1−S(x). It is −1 at a,b. Its C sum is −8 and it has no C positives.

At each negative site of a genuine charge-two field the numbers of positive and negative neighbors are equal by (A+4I)K=−4. At a the two C sites in its extra pair are negative; likewise at b. The two cap neighborhoods meet exactly in p,q, where K=0. Thus K must have at least four distinct positives. A true 228 has only three; hence K²=30 and e3=0. In the remaining case K has exactly four positives, two on each cap neighborhood, all outside C. Each cap has precisely its two extra C sites as negative neighbors. The residual Z above then has squared norm 72.

Run `python3 -IB verify.py` to check the integer masses, normalization, signs and shell costs.
