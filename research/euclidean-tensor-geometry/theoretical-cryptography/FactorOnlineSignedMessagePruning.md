# Online signed-message pruning with a certified exterior weight

This tests the requested online absolute-tail rule on the **same** two frozen circuits as the [depth profile](FactorSignedDepthProfile.md), at physical bias error 0.05. The 15-wire depth-16 run reduces memory and computation relative to the older multiprecision normalized-grid implementation. The 18-wire depth-10 circuit now returns a certified estimate despite the old static scope cap. An exact raw-integer ablation is faster on both circuits, and most savings in generated labels do not come from the approximate drops. This is a memory/candidate tradeoff, not a general speedup or a proof about arbitrary BQP.

Basic [bucket elimination](https://www.sciencedirect.com/science/article/pii/S0004370299000594) and [mini-bucket bounds](https://ics.uci.edu/~dechter/publications/r62.pdf) are established methods. The important check here is which scalar weights are valid for dropping **signed** buckets normalized to a real physical circuit. No positivity of the signed calculation is assumed.

## 1. A valid local drop charge

Use the previous circuit-to-factor construction without alteration. The desired physical bias is λ times the signed sum of the remaining m binary variables, with λ=2^(e−m)>0. Signed leaves have magnitude 1; constraint leaves are 0/1. Each ordinary bucket message is consumed once. At bucket j let its eliminated subtree variables be T_j and its remaining interface be R_j. Its signed output is a raw **integer** message M_j on R_j. The set of other variables is X_j, the complement of T_j∪R_j. For a fixed interface value r, define

    W_j(r) = sum_(x in {0,1}^X_j) prod_(constraint leaves not inside j) f(r,x).

No outside leaf can depend on a variable eliminated inside j: it would already have been consumed there. W_j is therefore a legitimate absolute environment bound; it need not be a conditional average and it need not be <=1.

Run the truncations in the forward postorder of calculation. At each step compare the actual signed message used in that hybrid immediately before and after zeroing a set D_j. Ancestors have not yet had their future pruning inserted. For this one edit the output is linear in the edited message. Its exact signed environment contains some previously pruned sibling subtrees. Their magnitudes are bounded pointwise by their original, unpruned **unsigned** message, by induction using nonnegative support sums and the triangle inequality. Expanding those unsigned subtrees recovers the same W_j as above. Therefore the physical local error is at most

    λ sum_(r in D_j) |M_j(r)| W_j(r)  <=  B_j sum_(r in D_j) |M_j(r)|,

where B_j is any proved upper bound on λ max W_j. Summing these actual hybrid changes includes interactions between several edits. It does not assume they are independent or estimate only first derivatives at the original computation. No full Pauli expansion is part of these runs.

To get B_j cheaply, select a set of exterior quadratic constraints with disjoint **free-variable** scopes in X_j, allowing overlap on fixed R_j. A polynomial with nonzero quadratic rank q on X_j has solution fraction at most (1+2^(−q/2))/2 for every r. If quadratic rank is zero and its linear coefficient vector is never zero (checked by affine consistency of its coefficient equations on r), use 1/2. Otherwise use 1. Apply the product of the selected fractions times λ 2^|X_j|. This is valid regardless of the neglected constraints. It needs no array of internal support counts and no dense reverse weight table. In the optional mini-bucket lane, first multiply a bounded-scope group of nonnegative exterior factors, then replace a sum of a product across groups by one group-sum times maxima of the other groups. Max elimination can use a product of the group maxima. This yields a second valid B_j; it is not necessarily monotone in the chosen scope cap.

## 2. Online candidate generation

If a local result is nonzero, at least one of its two summands is nonzero. Every child must therefore have a nonzero entry on at least one of the two values of the eliminated bit. Project a chosen child support away from that bit, deduplicate its projected keys, and combine each with every free interface completion. This covers every possible nonzero, with no duplicate candidates; candidates that do not pass other children may still have value zero. Choose the best such single-child anchor when it beats scanning the whole local cube. The projects and candidate labels are based on the current **signed** messages.

For each bounded chunk of candidate labels, form both products and sum them in exact integers **before** screening for a drop. Use int64 only when a conservative product bound prevents overflow, otherwise arbitrary integers. Maintain a fixed total error ledger of 0.05 with predetermined per-bucket structural shares and forward carry of unused capacity. A threshold on small integers within each chunk merely proposes drops; the exact sum of dropped absolute integers times B_j is debited. Store surviving output on sorted sparse keys (except arrays of at most 4,096 cells), then release consumed messages. Bounded candidate chunks prevent constructing a full dense output, but do not guarantee few retained entries. The final sort, sparse key projections, and simultaneously live messages can still cause substantial RSS.

An optional exact exit exploits a different fact: if a selected large interface has only a few truly exterior variables, enumerate their signed leaf product for each generated row and accumulate its contribution immediately without retaining that boundary table. Other non-descendant messages are never built in this lane. The raw estimator is still computed at the same physical scale; this is exact summation at that cut, not an approximation or a source of free error budget.

## 3. Frozen replay

Planning is the same frozen matching family and elimination selector as the depth profile. For 15/16 the factor system has 265 active bits, e=192 and width 18; for 18/10 it has 166, e=117 and width 25. Full rectangular counts are 9,768,015 and 195,518,271. Rounding, no-prune, and raw-dense comparisons are separate runs of the same setup. RSS below is process peak on the same Linux machine with one NumPy thread, including the interpreter, key sorting, and preparation; it is not the sum of just retained value arrays. Times are representative, not comparisons under a controlled exclusive machine load.

| Wires/depth and lane | Max width | Generated output labels | Total retained nonzero cells | Dropped nonzero cells | Physical error bound | Solve s | RSS MiB |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 15/16 old MP normalized grid | 18 | 9,768,015 dense | 7,174,926 | – | .03234864 | 6.32 | 257.1 |
| 15/16 exact raw dense | 18 | 9,768,015 dense | 7,161,901 | 0 | 0 | .29 | 52.8 |
| 15/16 online pruning | 18 | 7,590,262 | 7,106,494 | 38,460 | .04992382 | 1.19 | 52.5 |
| 18/10 old normalized grid | 25 | capped before solve | – | – | no estimate | – | – |
| 18/10 exact raw dense | 25 | 195,518,271 dense | 81,821,682 | 0 | 0 | 3.15 | 676.7 |
| 18/10 exact sparse, no pruning | 25 | 90,090,461 | 81,821,682 | 0 | 0 | 21.12 | 575.5 |
| 18/10 online pruning | 25 | 89,960,513 | 80,336,902 | 1,349,937 | .04990891 | 17.60 | 575.4 |

The online 15/16 solve includes suffix-bound setup and scans 7,144,954 nonzero candidates before dropping. Its independently enclosed input-reference difference is <=.00009345, including reference roundoff. In the reported runs, planning was about 11.88 seconds for the online method and 12.06 for the multiprecision grid: total about 13.07 versus 18.38. The rapid exact raw integer solve shows that the old repeated support/rounding sweeps were the main measured cost, not that the 38,460 approximate drops accelerate a fixed integer backend.

The online 18/10 solve includes suffix-bound setup and scans 81,686,839 nonzero candidates before dropping. Its independently enclosed reference difference is <=.00003181. Including planning gives about 27.65 seconds in its reported run. The exact raw-dense run had about 8.07 seconds of planning and 3.15 solving, a faster but higher-memory choice. Against the no-pruning sparse control the change in candidate count is about 130,000, not 105 million: most avoided candidates are from the support anchor. The first test with a three-million entry retention cap refused at bucket 130 before any drops; the completed replay allows 20 million entries per new output and bounds other resources. No large **dense** signed or support message is formed by the sparse variants. The widest output actually retains 6,856,024 entries after dropping 896,411, while an earlier width-24 bucket still retains 8,280,304 with no drops. Observed maximum live arrays for the main two sparse cases were approximately 8.4 MiB and 195.4 MiB before temporary copies; the larger RSS is reported above rather than hiding those copies.

Additional negative controls identify the next bottleneck. Mini-buckets with small scope caps decreased some early width-24/23 exterior bounds by eight or more orders of magnitude, e.g. roughly 797,162 to 0.0000904 at one width-24 bucket, yet there were no early drops before the width-25 stage under the stated threshold. The variant completed at comparable memory with no stable speed advantage. The fused exact 18/10 exit processes the width-25 boundary against eight exterior leaves and one exterior bit using 7,797,776 generated candidate labels there, retaining none of that output table. It recovers the same exact bias 42647995605099/281474976710656. Nonetheless earlier live messages still dominate its footprint: measured process peak roughly 576 MiB, not an improvement over the coarse online case. The fused lane processed 82,068,209 total candidate labels and 161,963,584 nominal visited cells because later ancestors were bypassed.

These are narrow empirical obstructions, not proofs that an exact **signed** exterior envelope, a different order, or a structured compressed message cannot improve this case. The immediate falsifiable next experiment is to compress the **earlier** wide live messages (or jointly anchor on several children) and test if RSS drops below this level while maintaining physical error <=.05 and accounting for generation. Lower final sparsity alone does not establish lower peak memory or end-to-end time.

## Replay

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_online_pruned_buckets.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_online_pruned_buckets.py 15 16 sparse
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_online_pruned_buckets.py 18 10 sparse

Use ordinary Python, not -O; the zero-argument replay compares 100 exact little networks, exercised drops and answer changes, and independent exterior-bound and fused controls. Other modes are old, raw, exact (sparse without any drops), mini, and exit. Add --verbose for the per-bucket data. Timings separate planning, solve and independent hard-pruned state-vector reference. Exact raw comparison can allocate large temporary dense arrays; the replay prints physical error and measured process RSS separately. No general P=BQP result follows.
