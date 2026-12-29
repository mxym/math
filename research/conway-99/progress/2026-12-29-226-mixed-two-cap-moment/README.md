# The two actual cap wings rule out every mixed 0/2 distance except 15 and 16

Zhang, Yongxian

Let b be a genuine 226 with zero negative caps, c a genuine 226 with both caps negative, and suppose their full positive pair P agrees. The [two-isolate-set flow](https://github.com/mxym/math/commit/024d2747d006e11efab7c1d5dabb861a2869f877) proved 12≤s≤16 for the half-squared distance s, with k=20−s and 4≤k≤8. **In fact k≤5: only s=15 or s=16 is possible, in every rank and every palette.** Neither surviving case is asserted realizable.

Use H={h,z} for the opposite diagonal, V_v for the ten exclusive tips of each corner, L for the four triangle partners, W for the 51 sites seeing no square corner. F consists of b's eight isolated negatives, four apiece in V_h,V_z; T consists of c's ten isolated negatives, all in W. Write d(x)=|N(x)∩T|. Because T is independent and graph nonedges have exactly two common neighbors, the sum of C(d(x),2) over **all 99 stations** is 2 C(10,2)=90.

Every signed station of c has d=0 (an isolated negative sees neither a positive nor a negative). All others fall into these bins, including zero sites of degree zero if present:
~~~
bin                                   sites   sum d    minimum sum C(d,2)
six zero tips at p, separately at q    6       20           24 each
opposite wings V_h and V_z             10      20           10 each
W outside the ten T                    41      60           19
~~~
In detail, c's 26 signed sites consist of P,H,L, four negatives in each of V_p,V_q, and T. This leaves exactly 73 zeros, the bin sizes 6+6+10+10+41. Each t∈T sees exactly two tips of every V_v: t has no square or leaf neighbor, so both of its common neighbors with each corner are exclusive tips. All eight are c-zero. Its remaining six neighbors are in W outside T. This proves all sums without uniformity assumptions. The minima follow by balancing nonnegative integers with fixed sum: e.g. six summing to 20 have minimum at 3,3,3,3,4,4. The baseline total is 87; only three extra units are available.

For each opposite wing the [pointwise flow](https://github.com/mxym/math/commit/024d2747d006e11efab7c1d5dabb861a2869f877) gives d(x)=1+deg_U(x) at each of its four F sites, and every one of the k common zero tips U meets exactly one F in this wing. Thus these four d-values sum to 4+k, exceeding four copies of 2 by k−4. On the whole wing the sum of d−2 is zero and its excess over 10 in the binomial moment is exactly half the sum of (d−2)^2. This is at least the sum of the positive deviations, which is at least k−4. The two wings cost at least 2k−8. Therefore 2k−8≤3 and k≤5.

**Local equality information at s=15.** In each cap wing the four F sites sum to 9 and the other six to 11. Their separately balanced degrees are (2,2,2,3) and (1,2,2,2,2,2); their binomial costs are 6 and 5. The five bins, with each cap split this way, now cost at least 89. For a bin balanced at integers a,a+1 its exact excess is the sum of (d−a)(d−a−1)/2. All excesses are nonnegative integers and only one remains. Thus among all 41 sites in W outside T at most one has a value other than 1 or 2, and none has value 4 or larger. Neither cap wing has a four-contact site: in a wing of mean 2 even a single 4 forces at least two units of compensating negative deviations elsewhere, hence its excess over 10 is at least (4+2)/2=3, whereas the other cap wing already needs one. Therefore all four-contact sites lie at the two positive wings. A six-tip wing has degrees 2..4 by the [isolated-degree theorem](https://github.com/mxym/math/commit/f8ca103f7baeda52cf9330b6ec627239b9d64b67); if it has h4 fours its excess over 24 is h4−2. There are consequently exactly four or five four-contact tips in the entire graph at s=15. These constraints only apply in the stated mixed pair.

Run python3 -IB verify.py. It balances all bin histograms and verifies the distance restriction and the residual four-contact/exception counts with standard-library integer arithmetic.
