# Forty-seven Fano axes are impossible at station rank 38

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station rank 38 over F7, the number F of distinct unoriented Fano axes is at most **46**, with no marker assumed absent. This is a population bound, not an exclusion of the rank.

The [seven-per-site theorem](../2026-12-31-fano-station-seven-cap/) gives F≤47. Suppose F=47. Write A for adjacency. For a Fano axis i let S_i be its support of size 14, W_i its blind set of size 15 and H_i their disjoint union. Let t and w count supports and blind sets respectively at each site. Put
~~~
δ = 7·1−t,    D = Σ δ_x²,    E = Σ_{xy an unordered edge} δ_x δ_y.
~~~
Then 0≤δ≤7, Σδ=35, and At=2F·1+2t−2w gives
~~~
w = 5·1−δ + Aδ/2.
~~~
In particular Aδ is even. There are at least nine odd entries of δ: their number is odd, and the fourteen neighbors of any odd site must each meet at least one more odd site. Each other site accounts for at most two of the fourteen.

## Counting the same deficits twice

Let a,b,h count Fano pairs of absolute product one, two and four. By the [physical intersection table](../2026-12-28-rank38-fano55-and-no018-337/) and [exclusion of the cheap four-contact pair](../2026-12-31-fano-four-no-cheap-edge/), these exhaust the pairs; each four-contact pair is heavy. Thus
~~~
a+b+h = 1081,
|S_i ∩ S_j| = 1,2,4,    |W_i ∩ S_j| = 3,2,2
~~~
in the respective cases. The [local product-two bounds](../2026-12-31-fano-seven-light-sixteen/) together with t≤7 imply b≤16F=752. Consequently
~~~
tᵀt = 14F + 4·1081 − 2a + 4h = 7²·99 − 14·35 + D,
2b = 1541 + D − 6h ≤ 1504.
~~~
For each i let h_i count its four-contact partners. Summing the other supports on H_i gives
~~~
Σ_{x∈H_i} δ_x = 7·29 − 14 − 4·46 − 2h_i = 5−2h_i.
~~~
In particular δ=6 is impossible (it would be on one support), and a site with δ=7 is on no H_i. At such a site w=0, hence (Aδ)_x=4. No two such sites are adjacent, so if there are z of them their incident edges contribute exactly 28z to E.

Sum the H_i identity over all i. Since t+w=12·1−2δ+Aδ/2,
~~~
235−4h = δᵀ(t+w) = 420−2D+E.
~~~
In particular 4h=2D−E−185. Combining this with 6h≥37+D from the product-two count yields
~~~
4D − 84z ≥ 4D − 3E ≥ 629.
~~~
It is essential here that the same h occurs in both counts.

## The last histogram has the wrong parity graph

Partition 35 into positive parts from {1,2,3,4,5,7}, keeping at least nine odd parts. The maxima of D for z=0,1,2,3,4 are 161,177,185,201,209; larger z are impossible. The only partition with 4D−84z≥629 is
~~~
5,5,5,5,5,5,3,1,1.
~~~
The short checker enumerates these unordered partitions in decreasing order. With D=161, necessarily E≤5 and E≡1 modulo four, so there is a positive-weight edge. All nonzero parts are odd. Since Aδ is even at each vertex, the graph on these nine sites has every degree even. A nonempty simple graph of that kind has at least three edges. Even the three cheapest distinct pairs already cost 1+3+3=7, a contradiction.

Run `python3 -IB verify.py` for the deficit histogram and last edge test. The local theorems linked above are inputs, not regenerated here.
