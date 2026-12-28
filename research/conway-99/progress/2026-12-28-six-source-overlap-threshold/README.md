# Six ordinary 016 axes on one double-121 edge are compulsory in the high native layers

Zhang, Yongxian

Consider either surviving genuine-125/genuine-230 support of the rank-38 fourth entry, with or without genuine 228. Use the [native surplus notation](https://github.com/mxym/math/commit/3a7cc610e9915464df20788277c65af3c566cb40): S is the count of nonliteral native 123s, E the number of these having a positive edge, and Z the native 339 count remaining after the S+E previously injected fields. No saturation or absence of bad prisms is assumed.

For each of the 693 physical edges write r for the number of ordinary 016 axes through it and m_e for the number of centered genuine-121 directions on it. As in the [four-block edge ledger](https://github.com/mxym/math/commit/1c3f027b38e6dc2c420a8aef77339360d2889331), 0≤m_e≤2 and g=G121=2Σm_e counts positive-charge fields, not axes. Write E_k for the number of physical edges with r≥k, and M_k for the subset with m_e=2. These variables are not additive in k, and E_k is not the native count E.

At a physical vertex let m≤23 be its ordinary 016 population and h its number of incident edges with r≥k. Each of the m axes uses four of the 14 incident ports, so the h heavy ports have at least X=max(0,4m−(k−1)(14−h)) total uses. The [published four-block test](https://github.com/mxym/math/commit/1c3f027b38e6dc2c420a8aef77339360d2889331) is unchanged: distribute X as evenly as possible over m blocks to lower-bound pair and triple uses. With b=max(0,h−7), at most P=binom(h,2)−b different nonsibling pairs are available, giving at most 4P+min(P,h) pair uses by the two-fivefold-square cap. At most binom(h,3)−b(h−2) triples are available. If X>m min(4,h) the state is impossible outright. Exact 24×15 evaluation gives h≥m−20 for k=6 and h≥m−22 for k=7. These are necessary local bounds, not realizability assertions. Each axis has 16 physical stations, so 2E_k≥16D−99c_k, c6=20 or c7=22.

Since every heavy edge not in M_k loses at least one direction, g≤2772−2E_k+2M_k. Hence
```
8 M_k ≥ 4g+64D−4·2772−4·99c_k.
```
Adding eleven copies of D≥101+7S+E+Z to 4g+53D≥16417+421S+60E+68Z (both in the native surplus certificate) proves
```
8 M6 ≥ 498 S + 71 E + 79 Z − 1480,
8 M7 ≥ 498 S + 71 E + 79 Z − 2272.
```
Thus at S=3 at least **two**, at S=4 at least **64**, physical edges must each have two centered 121 directions and at least six ordinary 016 axes. Any positive E or Z further raises the requirement according to ceil((498S+71E+79Z−1480)/8). This does not exclude either layer. For the five-source case the [separate stronger bound](https://github.com/mxym/math/commit/3a7cc610e9915464df20788277c65af3c566cb40) applies. No floating-point optimization enters this proof.

Run `python -IB verify.py` for the complete finite check.
