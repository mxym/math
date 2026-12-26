# Real contrast dimensions, singleton sphere and a conditional collision cap for the fourth rank-38 entry

Zhang, Yongxian

Let z count only unordered 016 pairs over the same **original projective norm-two residue**. It is not the total of pairs of ordinary angle two. In all ranks, if no true 026 is present then z≤594; if in addition S=0 (no original genuine 123) then z≤370. Without assuming absence, z≤594+32T and, if S=0, z≤370+18T, where T is the total true unoriented 026 stock. On the **entire fourth rank-38 entry** (no true 018 or 026), the stronger z≤446 holds, improving the previous 476. Neither result excludes a whole entry.

## Orthogonality and the global unconditional restoration

Write m_i for the multiplicities over different original residue points. Orient each group to its common representative. With no ordinary absolute-three pair the cross products are constant on each cross block: the residue has a unique integer lift among 0,±1,±2,±4. The contrast dimension e=Σ(m_i−1) in the real −4 eigenspace is real and orthogonal across groups, by [the contrast system](https://github.com/mxym/math/commit/d1a977a99afe8c87a69ca82f15ab65d2bb0b5813). In a single group the Gram is 14I+2J. Its mean is nonzero and perpendicular to all contrasts, so e≤43 (empty inventory is trivial). Each m_i≤33 by the [uniform single-bucket theorem](https://github.com/mxym/math/commit/b01d34d979f253d0ebdb64272473f80660d0addd), or m_i≤19 if S=0 as in the contrast system. Convex packing of the 43 excess units gives C(33,2)+C(12,2)=594 with general S, or 2C(19,2)+C(8,2)=370 without native 123. Absence of true 026 guarantees absence of angle 3. Conversely all absolute-three pairs give distinct genuine 026s by [the physical difference/Sidon argument](https://github.com/mxym/math/commit/2d4a466954342d7a6515f76dd6a75c8745aa1794). Removing one endpoint of each eliminates all such pairs, so applies the previous bound to what survives. Any deletion loses at most 32 (or 18) same-residue pairs, proving the restoration.

## Counting singletons and angle-four pairs on the large-z side

If z≥447, write k for the number of nonsingleton groups and m for one of maximum size. Their combined number of fields is e+k. All singleton fields lie in an r=44−e dimensional real space orthogonal to every contrast; their normalized mutual absolute products are at most 1/4. If r=1 there is at most one singleton. For r<16 the Welch bound gives at most 15r/(16−r). For 2≤r≤43 a second bound is 15r(r+2)/(46−r): sum the polynomial f(t)=t²(t²−1/16) over all ordered pairs of normalized fields. Off-diagonal terms are ≤0, and f(1)=15/16. In the monic spherical kernel basis P₂(t)=t²−1/r, P₄(t)=t⁴−6t²/(r+4)+3/((r+2)(r+4)), both aggregate sums are nonnegative by the harmonic-tensor addition formula. The coefficient on P₄ is one, on P₂ it is 6/(r+4)−1/16>0, and the constant equals 3/(r(r+2))−1/(16r)>0. This proves the bound; rational values are rounded down, never rounded up.

Fix the largest group of size m. A field in an outside group either has absolute product four with all of it or none, by constant cross blocks. Orient all q such outsiders to product +4 with its fields. Their sum has square at most 16q+4q(q−1); projection onto the sum of the m fields gives square at least (4mq)²/(14m+2m²). Thus for m>7, q≤floor(3(m+7)/(m−7)). With dmax=e+k+the sphere bound on singletons and out=dmax−m, all angle-four pairs are at most C(out,2)+m min(out,qmax); there are none within the selected largest group.

Enumerate e=1,…,43; k=1,…,e; m=2,…,33, with the remaining k−1 nonsingletons of sizes from 2 to m. Given these values, their excess over two is e−(m−1)−(k−1); reject a negative or excessive value and pack this excess into buckets to size m one by one. Convexity makes this the **maximum z** for these indices. Retain every triple capable of z≥447; do not assume its extremizing partition is physically realized. Taking safe maxima across all retained triples gives **e≥30, D≤136 and b₄≤5584**. In particular 2Σ_j b_j=D(D−1)≤135D.

## Original unrestricted ledger

Add the three proven upper rows on D, D(D−1) and b₄ to the [previous 221-coordinate no-018/no-026 cone](https://github.com/mxym/math/commit/d1a977a99afe8c87a69ca82f15ab65d2bb0b5813). An exact positive combination forces z≤446.029667… on the hypothetical side z≥447, a contradiction. The checker rebuilds the upper bounds itself as well as all 221 original columns, without an optimizer. Use source.zip and base.py at the same pinned digests as the indicated predecessor:
```
python3 -IB check.py source.zip base.py cert-NT-zmax1.json
```

## Optional separate application: the two surviving fourth-entry supports without 125

These two supports have D≥346+8S and 0≤S≤9 by the [published source](https://github.com/mxym/math/commit/d248be7dbd0306cb2e57b7a76a648d500af5b9b5). The [contrast/cut theorem](https://github.com/mxym/math/commit/d1a977a99afe8c87a69ca82f15ab65d2bb0b5813) provides total opposite-sign shared positions O≤S+E≤2S, and for each group of size h gives the lower cost
```
o(h)=max(0, ceil((minSquares(99,16h)−14h−2h²)/4),
            ceil((32h−C(h,2)−442)/6)).
```
Here minSquares is the integral balanced minimum. Sampling any h-subset of m counts each fixed opposite-overlap pair with probability h(h−1)/(m(m−1)), so the required cost of size m is at least the largest ceil(o(h)m(m−1)/(h(h−1))) over 2≤h≤m. Over states (e,k,total mandatory cost), append arbitrary groups m=2,…,33 and retain the largest z. Omit states with e>43 or cost>2S or with e+k+the residual singleton cap below 346+8S. This is a necessary packing bound independent of the previous original-cone certificate. The resulting z caps in order S=0,…,9 are **181,196,211,231,231,231,231,210,210,210**. Reproduce with `python3 -IB supports.py`.

Independent cold replay: exact 221-column 77-term certificate and all ten support-stratified integer packing caps PASS, exit status 0.
