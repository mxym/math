# Each actual 770 triple pays at most one double-native completion, or two unrestricted completions

Zhang, Yongxian

Assume the angle/shell hypotheses of the [real three-018 transport theorem](../2026-12-30-real-three018-transport/): rank 38, genuine 018 present, no ordinary 016 or genuine 020,024,026,226. No hypothesis on J, Fano or the 123 shelf is used. In particular raw 026 is **not** empty here. Take actual signed 018s f,u,v with f·u=f·v=7 and u·v=0; T=f−u−v has square 26. The three genuine 018s (f,−u,−v) form one actual P770(T) receipt. The distinguished f is uniquely selected by T-product 4, and the other two signed lines are unordered.

At the u wing seek a signed genuine 018 a with f·a=7, u·a=−4, v·a=0; at the v wing similarly seek b with f·b=7, v·b=−4 and u·b=0. A completion requires both, plus a·b=7. Its long axes are H=u+a and K=v+b; each has norm 28. Here no orthogonal third splitting on either axis is assumed. Order u,v arbitrarily **once**; there is no factor two for swapping them. For an unoriented T, use one orientation for its whole inventory; simultaneous negation preserves every record.

On the b wing, Q=f−v is a genuine 022 and Q·b=11. Thus Q−b is a genuine 018. For distinct candidates b,b′, neither is the other's complementary summand: f·(Q−b′)=4, not 7; its negative also has Q-product −11. Opposite b,b′ are excluded by f·b=7. Hence b·b′ and 11−b·b′ belong to the signed actual 018 angle list 0,±1,±2,±3,±4,±7. This leaves 4 or 7. If the former held, the integral neutral field
~~~
−2f+u+v+b+b′
~~~
would have square 24. Such a field must be unit (shifting a double gives charge-one norm at most 19), forbidden by hypothesis. Thus every two b candidates have product 7. The argument for a is the same.

In the finite six-space of the [square determinant theorem](../2026-12-20-rank38-337-seven-common-pair.md), f,u,v give three mutually perpendicular norm-4 vectors. Their three-dimensional complement is nondegenerate of square determinant. For every b, w=v+b lies there with norm 0. Any two such w have product b·b′−4−4+18=17 ≡3. A zero w (a native K) therefore excludes every other candidate on its wing. Three w would have Gram determinant 54≡5, a nonzero nonsquare, incompatible with spanning that complement. Each wing has at most two candidates, with distinct isotropic lines when there are two. Compatibility a·b=7 forces (u+a)·(v+b)≡0. Nonzero orthogonal isotropic vectors of a nondegenerate three-space are proportional: an isotropic two-plane would be contained in its one-dimensional perpendicular. Thus if neither wing contains a native candidate the allowed pairs are a matching, at most two. If just one wing contains a native candidate there are at most two possibilities, and if both longs must be native there is at most one.

As a global application take the [intersecting full native 028s](../2026-12-30-native-six-intersections/) with signed H·K=7 after orienting through their unique common source f. For every entry x_ij=7 take u=H−a_i and v=K−b_j. They satisfy exactly the conditions above. Distinct cells within this pair cannot induce the same record: u,v determine the rows via H and K, or the same wing inverse recovers the unique full pair and its two splittings. Locally H and K are genuinely distinct; a swap of u,v just swaps them. Consequently the sum of (4−m) over such unordered full pairs, where m is the number of cross entries 3, is no larger than the total number of real P770 decompositions, summed once per unoriented norm-26 owner. This is a **global injection per actual triple**, not an injection into the number of raw 026 axes or distinct 121s.

Run python3 -IB verify.py for the elementary exact Gram, signed-angle and finite form arithmetic.
