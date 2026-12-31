# Six Fano axes through a vertex have at most twelve two-contacts

Zhang, Yongxian

For **any** selection of F distinct unoriented Fano axes at station rank 38 in a putative SRG(99,14,1,2), let a,b,h denote the numbers of their unordered pairs of absolute product one, two and four respectively. Then
~~~
b ≤ 14F.
~~~
For the whole graph, with N,T the genuine unoriented 018 and 026 counts, this gives
~~~
T+10N ≥ 345,    T+11N ≥ 371,    T+12N ≥ 376.
~~~
If N=0 and T=376 then F=42 and h is 100 or 101. No realizability of the endpoints is claimed.

## Six-axis census

Choose six axes all through a prescribed vertex x. Orient them positively at x. Their product-two pairs meet in one common tip at x. To test at least thirteen such pairs, enumerate non-two graphs with at most two edges, trying both products one and four on each exception. The checker uses the [published finite Gram and tip-column enumeration](../2026-12-31-fano-seven-light-sixteen/), with no additional restriction on the palette. The 11 Gram inputs leave 9 after the mod-seven rank and determinant test. There are 15 tip-column multisets after enforcing their multiplicities, four tips per label, no three pairwise product-two labels on one tip and no triple sharing two tips. A true pencil is included by the cited arguments.

The 14 actual tips must form seven mate pairs with disjoint labels. Require a mate crossing of the exclusive triples for every one-tip overlap. This gives 2,860 different lists after forgetting the order of matched pairs. To use the published permutation checker directly, append one unused label to the six. It has empty incidence, while each of the others has four tips. Any collision of canonical keys thus identifies the two empty labels, so it is safe to delete that bit, without deleting any physical tip. The 225 keys give 17,784 signed charts by choosing a private negative matching for each of six fields on its six untouched terminals.

Run the same necessary physical tests as in [the seven-site calculation](../2026-12-31-rank38-fano-seven-fourteen-376/). In particular all pairs sharing two tips are [heavy](../2026-12-31-fano-four-no-cheap-edge/). The template pass retains 16,809 charts, the blind-set pass retains 13,067, and the joint pass retains **none**. The last pass used 43,764 joint nodes and had no joint limit exits. Its 2,156 incomplete individual blind-set enumerations are not contradictions: the corresponding incomplete lists are discarded and the axis is left unrestricted by that subtest. Other limited searches return a possible completion on timeout. Thus the bound is twelve, not just thirteen.

Run `python3 -IBu verify.py` in this directory or supply the path to the original seven-light-sixteen directory. The eight input sources are checked by SHA256. The six-field specialization changes the field loops and the terminal completion mask (63 instead of 127), the input length (60 instead of 67 integers) and the heavy-pair choice as shown in the script. It keeps all seven physical mate pairs, the two reserved halves of the status arrays and all 84 remote labels. Python 3.10+ and GNU C++17 with unsigned 128-bit integers suffice.

## Consequences from the actual station counts

Write k_x for the number of selected supports through x and b_x for their product-two pairs. The [seven-per-station cap](../2026-12-31-fano-station-seven-cap/) gives k_x≤7. For k_x≤5 the binomial bound gives b_x≤2k_x. For six use the new calculation; for seven use the published bound fourteen. Each product-two pair has two common sites, so
~~~
2b = Σ b_x ≤ 2 Σ k_x = 28F.
~~~
In the remainder take all Fano axes. Since p=binom(F,2)=a+b+h and [T≥a+2h](../2026-12-31-fano-four-no-cheap-edge/), this gives T≥p−14F+h. Keeping the station saturation and ordinary-square bounds as in the seven-site proof, we use
~~~
T ≥ max(0, 2h, F(F−43)+4h, p−14F+h),
2399T ≥ 1460913 + 292(p−h) − 18600F − 30223N.
~~~
Enumerate F=0,…,46 and 0≤h≤min(p,4F). For each N=0,…,37 take the least T not rejected by the two displays. Larger N already suffice for all three linear bounds. The minima of T+10N, T+11N and T+12N are 345,371,376. At N=0,T=376 these inequalities leave only F=42 and h=100,…,103.

There is one further check at that endpoint. Set δ_x=7−k_x. The nontrivial entries 1,…,6 of δ contribute the entire value
~~~
S=Σ δ_x(7−δ_x)=2(a−F(F−43)−2h).
~~~
The unused deficit to reach 693−14F must be nonnegative and divisible by seven. Each nontrivial entry contributes at least max(0,2k_x−binom(k_x,2)) to Σ(2k_x−b_x)=28F−2b. Enumerating those small partitions rules out h=102,103 and leaves just the following possibilities in this relaxation:
~~~
h    a    b    S     nontrivial deficits
100  174  587  32    2,2,3
100  175  586  34    1,1,2,3
100  176  585  36    1,2,2,2 or 1,1,1,1,3 or 1,1,1,6,6,6
101  174  586  28    1,2,4
~~~
Run `python3 -IB frontier.py` for the integer minimization and partition check. These restrictions apply only at this particular endpoint.
