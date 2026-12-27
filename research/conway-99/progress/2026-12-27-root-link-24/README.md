# No-228: at most 24 ordinary 016s through one station, at most 148 in the whole graph

Zhang, Yongxian. This result is specific to the fourth rank-38 support with true 125 **without 228 or 230**. The new local restriction follows from [square-only four-products](https://github.com/mxym/math/commit/1e813dcd2bd4c5ca5d7f6944e7f0b9f66c20cade), the physical ordinary edge census [9cfa7c4a](https://github.com/mxym/math/commit/9cfa7c4a79f6e3c8452332aae485b8984581da6b), and pure edge occupancy at most 17 [13ccee04](https://github.com/mxym/math/commit/13ccee04b96641d427f959e216b206ccfec3aaa4). It does not exclude smaller inventories or apply unchanged to the +228 support.

Fix a physical station p. Set k equal to the number of ordinary 016s through p, h the number of its 14 neighbors whose edge to p is used by at least one such field. All fields are oriented positively at p. Among the 84 nonneighbors q of p, each line uses two on a single-cap same-shore diagonal and five on a full square diagonal. Every single is exclusive: if another line also included p,q on the same shore, it would necessarily share an entire alternating square with that line, impossible for a single-cap diagonal, by the no-228 classification. A full square has at most five lines. Thus k≤28. Let m0 be the number of **distinct physical squares containing p which occur in at least one ordinary 016**. Each square incident to p is indexed equally well by its opposite nonneighbor, or by the unordered pair of its two tip neighbors. Hence
```
m0 + 2k ≤ 84 .
```

The four negative neighbors of p in any such line give six unordered pairs. Exactly five are full (one for each of the five internal squares through p), and the sixth has p as its unique same-field cap. As just proved, a different field cannot use that sixth pair on the same shore at all; nor can a full pair coincide with one of these singleton pairs. All six pairs are pairs of **nonadjacent** members of the active neighbor set of size h. The link of p consists of seven disjoint edges, at least (h−7)_+ of which have both members active. Therefore
```
m0 + k ≤ binom(h,2) − (h−7)_+ .
```

For each incident physical edge e=pu write r_e for its through-line count, x_e for its number of lines with two (rather than three) internal squares on e, and m_e for the number of **distinct full square labels** on e. Every 016 through p contributes four to sum r_e. Its one singleton pair among the six tip pairs has two endpoints, so exactly two of these four edges are 2-square edges and it contributes **two**, not four, to sum x_e. Every distinct used physical square through p contains exactly two of its incident edges. Thus
```
sum_e r_e=4k,        sum_e x_e=2k,        M=sum_e m_e=2m0 .
```
These are exact simultaneous counts, not marks per occurrence.

The included standard-library check regenerates the earlier 3,430 necessary edge profiles (using the complete integer pencil constraints) and keeps r_e≤17. Every such profile (including the inactive case r=x=m=0) satisfies the short price
```
85m ≥ 136·[r>0]+47r−13x.
```
Consequently 85M≥136h+162k. On the other hand M is an even integer no larger than twice the minimum of 84−2k and binom(h,2)−(h−7)_+−k. Among k=25,26,27,28 and all 0≤h≤14 this leaves exactly **k=25,h=12,M=68**.

There are j=5 or 6 matched pairs of the local link wholly contained in these 12 active neighbors. For an active neighbor u, set eta=1 if its p-link mate is active, else 0. The m_e distinct full partners and x_e distinct singleton partners of u among p's tips are all active, different from u, and cannot be its mate. At h=12 this gives **m_e+x_e≤11−eta**. Enumerating the same edge profiles under this restriction gives two integer prices: the slack
```
60m_e −31 −65 eta −37r_e +13x_e
```
is ≥0 on every active edge, and its smallest positive value is 37 for eta=0, or 12 for eta=1. But summing the slacks over these 12 edges gives 60·68−31·12−65·2j−37·100+13·50, which is −122 for j=6, or **8** for j=5. No sum of the admissible nonnegative integers has either value. This excludes the last k=25 case.

Hence every physical station has k≤24. Since each ordinary 016 has 16 support stations, **16D≤99·24=2,376**, giving D≤148. This removes D=149…173 from the no-228 support; no global nonexistence claim is made. Replay `python3 -IB root_link.py` for the core counts, edge profile generation, two exact prices, integer end cases and ceiling.