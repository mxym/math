# Sorting ordinary tips by their full degrees: six star prices

Zhang, Yongxian

In the notation of the [two-endpoint ordinary-star theorem](../2027-01-01-ordinary-star-full-edge-23/README.md), the following local conclusions hold on **every palette**, whether or not any 018 or 026 exists. The graph H has the k active tips as vertices; its s edges are the full pairs. Here j counts complete mate pairs and m counts ordinary lines through the center. P sums binomial(load,2) on its full pairs.

|k|j|m|s|Conclusion|
|--:|--:|--:|--:|:--|
|12|5|23|35|P≥139|
|12|5|22|33|impossible|
|12|5|22|34|P≥132|
|11|4|19|31|impossible|
|11|5|18|31|impossible|
|11|4|18|30|P≥95|

For (11,4,19) and (11,5,18) the previous [one-tip table](../2027-01-01-ordinary-nonlinear-transfer-539/README.md) and the cap s≤binomial(k,2)−j−m leave **only s=32**. This is a necessary condition, not existence of 32-label stars. For (12,5,22) one similarly needs s≥34; for (12,5,23) the earlier two-endpoint proof already ruled out s=34.

## Split on an actual integer population, not its mean

Call a tip high if its full degree c in H is at least seven. Fix h actual high tips. Since all tip degrees are at least two, cover every integer h in 0,…,k satisfying
~~~
2(k−h)+7h ≤ 2s ≤ 6(k−h)+(k−1)h.
~~~
Within a branch the actual number in each of the low and high degree classes is fixed: n₀=k−h, n₁=h. Keep every vertex and full-edge column from the two-endpoint theorem compatible with this split. Add two population equalities, and for each exact type T=(paired-status,full-degree) and each class b=0,1 one upper bound. Count incident ends at a tip of type T of full edges leading to class b. This count is at most n_b minus one if the tip is itself in b, or at most n_b otherwise; sum over all actual tips of type T. This is a bound on distinct graph neighbors, not a bound on blocks. All edge weights obey the separate endpoint identities for the number of blocks in which each end lies in the private pair. Core.py (file core.py) is identical to the one supplied with the two-endpoint theorem.

Run python3 -IB verify.py. It generates all branches and all columns from the definitions, checks the signs of the extra inequality multipliers, then checks the stored integer price directions column by column. As in the earlier theorem it subtracts the maximum positive column error times k+binomial(k,2). The two marked impossible 11-tip rows give respective lower bounds 2211 and 2593, each above binomial(m,2); the impossible 12-tip row gives 14877. These large values certify contradictions, not physical link loads. Standard library only, no solver, previous output, or network needed.
