# Source-pair accounting on four simultaneous shelves: five 016 and five 026 lines already force 337

**Zhang, Yongxian.** In rank 38 put D=G016/2, F=G026/2 and B=G337. The first two count actual unoriented neutral lines; the last counts positive-charge 337 fields, without doubling. There is no restriction on any other shell. The following necessary bounds come from one chamber per row, with no cut in the 020 population.

| both D and F at most | rigorous B lower bound | positive prices | equality prices |
|---:|---:|---:|---:|
| 2 | 7,706 | 70 | 52 |
| 3 | 5,661 | 71 | 20 |
| 4 | 3,512 | 68 | 52 |
| 5 | 1,073 | 67 | 50 |

Thus if B=0, at least one of D,F is at least six. These are not exclusions for arbitrary B, nor a full rank-38 contradiction.

## Exact same-source identity

For s in {16,22,24,26}, fix a genuine unoriented axis q of squared norm s. Let n_q be the number of actual unoriented norm-18 splits on q. After orienting q, such a split is uniquely {q/2+w,q/2−w}. Distinct splits cannot share a corner. Two splits w,w' give a physical rectangle with pairwise perpendicular axes q,w+w',w−w' and four genuine 018 corners. Conversely a physical rectangle plus a distinguished axis of cost s recovers exactly its unordered pair of q splits. Signs and order are discarded, but equal numerical costs do **not** identify two different axis lines. The 13 possible cost triples and the refinements by the native 028 axes are exactly those at [67846254](https://github.com/mxym/math/commit/67846254ab010b53a1be8be5b7b7d2cfa396fde0); in particular no 018 axis results, since two true 018s cannot have absolute product nine. If P_s is the sum of all 13 physical box counts with multiplicity equal to the number of axes of cost s, and E_t denotes the number of unordered physical 018 line pairs at absolute product t, then
```
sum_q n_q = E_{(36-s)/2},     2 P_s = sum_q n_q(n_q-1).
```
The second identity uses exactly the SAME box variables simultaneously at all four shelves. Bounding them independently by formal nonphysical completions is not sufficient.

**016.** By [52a61b60](https://github.com/mxym/math/commit/52a61b60a7573ebde14de78d80abff0748affd7e), each n_q ≤ min(27,21+R_q), where R_q counts same e11 ownership pairs sharing a private station. Each such pair makes an actual (16,16,40) box with distinguished mother q. The difference is the other true 016 line; given that line and q at most one third completion exists, by [4891e5ac](https://github.com/mxym/math/commit/4891e5acb34db98ab64539fbd1244ab33ed18f9b). Thus R_q≤D−1 and sum R_q≤2W_1640, where W_1640 is the number of (16,16,40) boxes. No assertion that every such box pays twice is needed. For upper ceilings D≤d and F≤f, put k=min(27,20+d). Then
```
 E10 ≤ kD,           E10 ≤ 21D+2W_1640,
 2P16 ≤ (k−1)E10,    2P16 ≤ 20E10+2kW_1640.
```
The last bound multiplies n_q−1≤20+R_q by n_q and applies n_q≤k only to its actual exceptional term. If D=0 there are no q and all these left sides vanish.

**024.** The independent [weighted twenty theorem](https://github.com/mxym/math/commit/d7fefd71d2f7cf9ff2c5c9532c226ddfc16ef8a6) gives n_q≤20+x_q+y_q+8p_q. Here x_q,y_q are the actual bad boxes (16,24,32) and (22,24,26); p_q counts actual signed 026-pair short sums defining q, using the sign convention of [b8cc7681](https://github.com/mxym/math/commit/b8cc76819c46cc2911380d2f0a519b55f03d9364). Write X,Y,P for their sums over q. The 13-box two-axis uniqueness gives x_q≤D. A 026 source in a (22,24,26) box is orthogonal to q, whereas a source in a p_q pair is not; the p_q pairs form a matching at each fixed q (one end recovers its partner), so y_q+2p_q≤F. Hence k'=20+d+f+6 floor(f/2) bounds n_q. Consequently
```
 2P24 ≤ (k'−1)E6,       2P24 ≤ 19E6+k'(X+Y+8P).
```
Again X,Y,P are the existing common objects, not new copies in the model.

**022 and 026.** The pointwise kernels in [8f0b47d6](https://github.com/mxym/math/commit/8f0b47d67aa41dd8c2e852f0abf17e860658bb7d), with their original exceptional inventories, give on summing
```
 2P22 ≤ 48E7+196U0+7Y,     2P26 ≤ (75/2)E5+7V26.
```
Here U0 counts native-028 (22,22,28) boxes and V26 the actual (16,26,30) boxes. In the second kernel, before summation, n_q²≤(77/2)n_q+7v_q. Since each v_q needs its own actual 016 with fixed q by two-axis uniqueness, v_q≤d; thus k''=floor((77+sqrt(5929+112d))/4) bounds n_q and 2P26≤(k''−1)E5. These refinements do not presume the presence of a line on any shelf. The certificates use only those inequalities whose listed prices are positive; in particular the new 024 average and 016 source-pair caps have positive price in all four chambers.

## Replay

The exact atlas rules, 13 physical categories, finite-geometry kernel orbit generation and harmonic lifts are from [267b8476](https://github.com/mxym/math/commit/267b84764bb5a00050477d50e726a2c512c28a8e) and [8829c130](https://github.com/mxym/math/commit/8829c130ea8f99f9f076a44d0d2e622e60b7626a). The two-base uniqueness inequalities use the all-rank A/C exclusions, rather than the previously allowed repeated cubes. All four exact duals verify every one of the 169 coordinates, including the constant, with no numerical solver at replay. The two raw inputs are the SHA-pinned decompressed atlas.json.gz and unres.json.gz from the four-families data bundle. With price.b64 beside the script, run `python -I verify.py /path/to/four-families-data`. Prices are exact fractions in zlib-compressed base64 JSON. Integrality of B rounds each exact lower value upward.

Independent cold replay of all four 169-coordinate certificates reproduced 70/52, 71/20, 68/52, and 67/50 exact row counts and the integer B bounds 7706, 5661, 3512, 1073. Exit 0.
