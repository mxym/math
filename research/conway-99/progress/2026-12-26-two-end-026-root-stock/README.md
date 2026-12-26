# Fewer actual 3/47 and 3/49 rooted payments for an oppositely oriented double 026 anchor

Zhang, Yongxian

In the [unconditional two-end 026 account](https://github.com/mxym/math/commit/eb78c5a421abe0dfc69c51726aeaf2e4ef06fcdd), the coefficients on raw actual signed charge-three squared norms 43/45/47/49 can be taken as **1/3/4/5**, respectively, instead of 1/3/7/14. No 018 or 026 disappearance, rank restriction, selected palette, or support symmetry is assumed. At norms 47 and 49 this reduces the quoted upper expression by 3R347+9R349; it does not measure the reduction of the whole four-family budget after other minima.

Fix a real field W issuing one of these receipts, and let r be the number of distinct possible source roots p for W. Each has W(p)=−1 and exactly four positive neighbors, all unit-valued; (W,p) issues at most one b by the fixed-slot inverse. Let P be the set of j positive sites of W and e its number of internal edges. When j≤6 the preceding capacities 1,3 for j=5,6 are enough.

If j=7 or 8 and W is unit, it has 33+j negative sites. Set k_x=|N(x)∩P|, ignoring signs of the site x in this definition. A positive site has 10+its own-shore degree negative neighbors. Hence Σ_(x negative) k_x=10j+2e. The complete unordered common-neighbor count is Σ_all x binom(k_x,2)=j(j−1)−e (an adjacent pair has one common neighbor and a nonadjacent pair two). For negative sites use binom(k,2)≥k−1+3[site is one of the r candidates], valid since all candidates have k=4. Then
~~~
3r ≤ j(j−1)−9j+33−3e.
~~~
Thus j=7 gives r≤4−e and j=8 gives r≤5−e (retain the integer part).

Only one nonunit case can matter: norm 49, exactly j=7. Indeed positive mass m≥j and W²≥33+2m, with equality precisely for signed units; for j≥7, costs ≤49, a nonunit forces m=7 and cost 49, with entirely positive units and exactly one negative double. There are 38 negative single sites and a single negative double z (39 negative sites altogether, total negative mass 40). With k=k_z, Σ_negative k_x=70+2e−k, subtracting its excess multiplicity in the weighted positive–negative edge count. The double z is not a candidate p, so keep its exact binomial contribution rather than just k−1. Then
~~~
42−e ≥ (70+2e−k)−39+3r + binom(k,2)−k+1,
3r ≤ 10−3e + 2k−binom(k,2) ≤ 13−3e.
~~~
The last integer bound follows by maximizing k=0,…,7 (maximum 3 at k=2,3). Consequently r≤4−e also in this case. All smaller positive-support sizes keep their earlier bounds; W343 must still be the true independent positive pentad with a qualifying physical root.

Independent cold replay reproduced every positive-mass case, the binomial common-neighbor bounds and the single negative-double correction (38 negative single sites), confirming the rooted coefficients 1/3/4/5.
