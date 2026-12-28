# Negative stars of genuine 230s price the 454 five-point inventory

Zhang, Yongxian

This all-rank restriction uses the five-point core notation of [the 62-shape catalogue](https://github.com/mxym/math/commit/1e2247e599e947ffe0c18fabea2c8f782429dd75). Write x_b for the number of actual ordinary 454s of shape b. For all positive-charge genuine 230s w let I_k count their negative stations with k positive neighbours; at a negative station its negative degree equals k. Then
```
2x_{3.716}+x_{3.680} <= I2 <= 12V-J-Z,
x_{3.680}+x_{3.684} <= 2I3,         x_{3.676}=4I4.
```
In particular, the inverse negative edges of type 3.716 form a matching in each 230, not merely an independent aggregate budget. All roots (or no root) and both statuses of 228 are allowed; these inequalities do not in themselves prove nonexistence.

**Transfer and exact accounting.** Each marked positive edge e=uv of ordinary 454 Y gives one genuine 230 w=Y−D_e in which u,v form a negative edge, and conversely every such marked negative edge returns exactly its original marked positive edge via Y=w+D_e. A +2 exceptional 454 has no positive edge, hence is never in this population. For a negative u of w let S_u be its neighbours among the four positive sites P. Put h=1 if the unique cap of uv is −2 in Y, h=0 otherwise, and let a_u be the number of Y-negative doubles adjacent to u. There is no triangle of negatives in w: a cap with w=-1 would give Y=-3 there. Other than v, w-negative neighbours of u have Y=-2. The cap has w=0 precisely when h=1 and has w=+1 otherwise (Y=-2 or -1). Thus
```
k=|S_u|=1+a_u−h,       l=|S_v|=1+a_v−h,       c=|S_u∩S_v|=1−h.
```
Also the four positive sites of w missed by **both** u and v are exactly the positives of Y off the two ends: old +1 missed sites remain +1, all others off uv are at most 0. Thus m=|M(Y)|=|S_u∪S_v|−1. The other edges on these missed positives in w are exactly the other positive edges of Y. For any k=1,...,4 we therefore have the exact accounting identity
```
k I_k = Σ_Y Σ_{uv positive edge of Y}
       ( [1+a_u−h=k] + [1+a_v−h=k] ).
```
Multiple different positive edges of a 454 are deliberately counted as distinct marked edges. This uses only the finite 5-core row of Y and does not require any new independent inventory for I2.

**Full cover.** m=3 if and only if S_u∪S_v=P. Such a 454 contains exactly two positives and exactly one marked edge in this transfer. The 62 boards give four possibilities for this one positive edge; ordered here by nondecreasing endpoint degree:
```
shape      (k,l)   c
3.676       1,4    1
3.680       2,3    1
3.684       1,3    0
3.716       2,2    0
```
If |S_u|=2, every full-cover negative neighbour v of u sees both members of P outside S_u. A second such neighbour would have at least three common neighbours with v, namely u and those two positives. Thus u pays at most once, proving the first inequality. The existing positive-pair codegree identity gives Σ_{negative n} binom(|S_n|,2)=12V−J−Z, hence the upper bound on I2. Pure 3.716 endpoints both have degree two, proving the matching statement. If |S_u|=3, the one missing positive p is nonadjacent to u and all full-cover negative neighbours touch p; there are at most two. This proves the I3 price. If |S_u|=4, every one of its four negative neighbours gives full cover, and each such marked edge has precisely one degree-four end by the displayed enumeration; hence equality for 3.676.

Run `python3 -IB negative_star.py five454.json` to recover every endpoint debit, the four types, and all 454-shape coefficients in kI_k. With `--dump path.json` it also writes the finite labelled-star catalogue and exact shape debits. For a star at x with P-mask S and positive matching P of size j in the source w, write T_i for the nonempty P-masks of its |S| negative neighbours. Necessarily |T_i∩T_l|≤1 for i≠l (the two sites already share x) and |S∩T_i|≤1 (the sites are adjacent). For each p∈P the count of neighbour masks T_i containing p is at most 2−[p∈S]−|S∩N_P(p)| by the codegree of x and p: their common positive neighbours counted on the right are outside the negative star. The checker enumerates all such multisets with replacement; it does not prohibit distinct negative stations having equal masks. Each row lists the directed outgoing (S,T_i) edges, and on any such edge the missed positive graph determines e(Y). These are necessary star columns; no claim that all of them occur in any graph is made.

