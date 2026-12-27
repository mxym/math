# Paying for shared single-cap labels when genuine 228s are allowed

Zhang, Yongxian. Same rank-38 fourth entry with true 125, no-230 as in [the ordinary edge census](https://github.com/mxym/math/commit/9cfa7c4a79f6e3c8452332aae485b8984581da6b). Now allow true 228s. This proves **D≤251** when 228 is present (D≤233 when absent by the previous result). Neither remaining support is completely excluded.

Use the preceding edge notation: r through-lines, x among them of the two-square kind, twelve physical square labels (the others of the through-lines have three squares), s_i=number using the i-th full square. For each FIXED choice of endpoint p of the physical edge pq, let k_i count lines using that label as a singleton, through the cap p. The line/label interpretation is the same as in the unweighted proof except that singleton labels can now coincide or be full labels. Sum_i k_i=x, and s_i and x as numbers are independent of which endpoint is chosen.

The cost at this directed endpoint is
```
c(e,p) = sum_i [binom(k_i,2)+k_i s_i].
```
Each counted pair shares two equal-shore roots (q and the i-th tip) and their common cap p. By the no-two-star theorem it cannot be a genuine angular-four contact. The only remaining case is angular one with three agreements and two oppositions, a physical K2. Its triple of common agreements is exactly the common cap and these two equal-sign roots. Thus the source pair fixes its cap p and its two possible physical edge choices (pq or the edge to the other tip); it cannot appear at a different endpoint/cap. In particular, even if the entire population of K2 were of this type,
```
sum_(unordered edges e) min(c(e,p),c(e,q)) ≤ (1/2)sum_(e,v in e)c(e,v) ≤ K2.
```
Here K2 is the published physical pair count, not a free rooted or oriented copy of the true 228 inventory. K2≤U where U is the genuine 228 population, by the published [injective invoice](https://github.com/mxym/math/commit/93aaccdd86bb0b1eb705932c91d7e4bb995c30e6).

The constraints **other than singleton exclusivity** from the previous edge census all remain true. In particular any two full labels occur together on at most one line, even with genuine 228: sharing a full square already forces a pure four-product. Enumerate the sorted twelve s_i in {0,…,5}. For each candidate integer x, the smallest admissible cost (as a relaxation) is the sum of the x smallest marginal prices in the multiset union of (s_i,s_i+1,s_i+2,…); this is just the preceding separable binomial expression. Enumerating yields 331 possible (r,x) bins with a lower cost c0, at most either actual endpoint's bill. The two exact supporting inequalities are
```
7r+12x≤140+17c0,       18r+31x≤361+43c0 .
```
The maximum x considered, 30, loses nothing: 3r−x≤60 and x≤r imply r≤30. Every undirected edge is charged by its cheaper endpoint. Since sum r=32D, sum x=16D and there are 693 edges, this proves the simultaneous bounds (not independent spendable counts)
```
416D ≤ 97020+17K2,      1072D ≤ 250173+43K2 .
```

Already U≤483 makes D≤252. Retaining a nonnegative slack in the independently certified original-221 [228 upper price](https://github.com/mxym/math/commit/d0025f380a48ca4588ce92fcee54ee2ab9e19374) improves this to D≤251. Namely its constant is C and the positive coefficient of 'uniform/D259' is q, given as rationals in the verifier, so U≤C−q(259−D). Substitute into the second inequality to obtain the exact upper bound
```
D ≤ (250173+43(C−259q))/(1072−43q) = 251.856290387… < 252 .
```
The positive denominator and strict cutoff are checked in rational arithmetic. At D=252 the original price gives U≤461.319 whereas the edge census would require K2≥464.441…; the integral contradiction does not rely on rounding floats. This excludes D=252,…,259 on the +228 face; actual source populations, not the number of templates, enter the calculation. On the no-228 face the first inequality recovers D≤233.

Run `python3 -IB weighted_edge.py` (standard library), optionally append the path to the pinned `price.b64` from d0025f38 to verify its source hash and original dual coefficient. To recheck all 221 original coefficients use that publication's own full verifier and frozen inputs.