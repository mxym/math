# Many edges must carry ordinary 016s and two genuine 121 directions

Zhang, Yongxian

Both remaining rank-38 fourth-entry supports are covered, independently of the presence of genuine 228. Let D be the number of unoriented ordinary 016 axes and g=G121 the number of actual positive-charge 121 fields. Every such 121 has exactly one positive edge. On that edge the two reflected fields give one centered direction, and a physical edge has at most two directions ([edge cap](https://github.com/mxym/math/commit/a31cbdae)). Thus if m_e is the number of directions, g=2∑m_e, not ∑m_e. Write r_e for the number of ordinary axes through the same physical edge (with opposite signs on its endpoints).

The attached original-coordinate prices, which use the [joint grid tariff](https://github.com/mxym/math/commit/0e8998c671b3b70be7f2ce0d62c54c917987f5ea) once and the [rank-38 141 cap and physical 016 prices](https://github.com/mxym/math/commit/2bf27ef83833112e937411d1c65ea27a510a563a), show g≥2236 and, more importantly, **g+16D≥4384**. Indeed the exact rational certificate for the latter is strictly above 4382 and the objective is even. All 221 coordinates are reconstructed and recombined with no solver or floating point. We do not assert that either displayed lower bound is attained.

For k=1,2,3,4 write E_k=#{e:r_e≥k} and M_k=#{e:r_e≥k,m_e=2}. Since the whole graph has 693 edges, g≤2772−2E_k+2M_k. For k=1 the [two-wing arrow bound](https://github.com/mxym/math/commit/46b8bcb2369a953ae1f14118d54787ee0033ad0a) gives 2E_1≥16D−1089; hence M_1≥262.

For k=2,3,4, use the [four-block star](https://github.com/mxym/math/commit/a02e76f8a8dbb068d79739de7541ba4f17ca1318). At any vertex let m≤23 be its number of ordinary axes, and h the number of its fourteen ports on girders of multiplicity r≥k. Every incident field contributes one four-subset of the 14 neighbors; no such subset contains sibling tips of the same triangle. Any three tips belong to at most one block. Each pair is used at most five times; if used five times it gives a physical square with multiplicity five. Every girder admits at most [two such squares](https://github.com/mxym/math/commit/2ba537b3beed4e6d6f5c67f2f26e7314fe5a96e7). Thus the pairs wholly inside the h ports have at most 4P+min(P,h) uses, P=C(h,2)−b, b=max(0,h−7) a *lower* bound on the matched pairs there. The triple uses are at most C(h,3)−b(h−2), since a three-set cannot contain two disjoint sibling pairs. These are upper bounds, not assertions of simultaneous attainability.

The total block membership of those h tips is at least X=max(0,4m−(k−1)(14−h)). If X>m min(4,h), the state is impossible. Otherwise, among m nonnegative integers s_f with sum at least X, convexity gives Σ C(s_f,i) at least the balanced split of X into m parts, for i=2,3. Compare with the two upper bounds above. Exhausting only m=0…23,h=0…14 gives h≥m−13, m−14, m−16, respectively. Summing over all stations gives 2E_k≥16D−99c_k. Consequently
```
k                         1     2     3     4
double-direction edges ≥ 262   163   113    14
```
The sets are nested; do not add the four bounds. In particular it would suffice to show there can be at most thirteen double-direction edges bearing four or more ordinary axes. This last exclusion is not proved here; there is no claim these supports or Conway 99 are closed.

Run `python -IB verify.py` from a repository checkout (or pass the same five atlas locations and CONWAY_PRIOR as for the preceding 141 proof). `star.py` is an independent exact finite check of the point bounds.

