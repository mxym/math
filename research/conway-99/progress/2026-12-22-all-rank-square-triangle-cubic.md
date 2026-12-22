# An exact mixed cubic moment for all squares, triangles and vertices

Zhang, Yongxian

Let A be adjacency of an srg(99,14,1,2). Let S range over all 2,079 induced four-cycles, T over all 231 triangles. For any field b with Ab=−4b−2a·1 and Σb=−11a, write b(B)=Σ_{i∈B}b_i and t=b·b. Then
```
Σ_S b(S)^3 + 3Σ_T b(T)^3 = −6Σ_i b_i^3 −63 a t −132 a^3.
```
This is a per-field, unweighted identity; fields can be real, with variable charge, and no rank or marking assumption is needed. A marked family may be summed with any weights after applying the identity pointwise.

**Proof.** A vertex belongs to seven triangles and 84 squares. Every edge belongs to one triangle and twelve squares (extend at one endpoint to any of its other twelve neighbors apart from the cap; the path has a unique square completion). Each nonedge belongs to one square as an opposite pair, since its two common neighbors cannot be adjacent. Every induced three-vertex path has a unique square completion, and every three-vertex subset of a square is such a path. Thus full expansion gives, for U=Σb_i³ and s=Σb_i, the following distinct-index contributions.
1. Singletons: (84+3·7)U=105U.
2. Ordered pairs (one squared variable): 3[st−U+14Σ_i b_i²(Ab)_i]. Indeed the weight for an adjacent unordered pair is 12+3=15, compared to 1 for a nonedge.
3. Three distinct sites: 3Σ_i b_i[(Ab)_i²−Σ_{j~i} b_j²]. Each induced path has one center. An actual triangle has three and receives the same coefficient as three weighted triangles on the left.

Substitute s=−11a, Ab=−4b−2a·1, and Σ b_i[A(b²)]_i=Σ(Ab)_i b_i². Expansion gives the claimed cubic. The first two moments underlying the normalizations are Σ_T b(T)=−77a, Σ_T b(T)²=3t+22a², Σ_S b(S)=−924a, Σ_S b(S)²=39t+363a².

**Mixed form.** For any fields b,c,d with charges a_b,a_c,a_d, polarization over the reals yields
```
Σ_S b(S)c(S)d(S) + 3Σ_T b(T)c(T)d(T)
 = −6Σ_i b_i c_i d_i
   −21[a_b(c·d)+a_c(b·d)+a_d(b·c)] −132 a_b a_c a_d.
```
In particular, simultaneous named physical markings can be inserted directly, not only third moments of one anonymous shell.

**True335 with no neutral024.** Here a=3,t=35; h has one positive and 34 negatives. A triangle at p has either two negative sites (three such triangles) or one negative and one zero (four); two zeros would yield forbidden norm24 via h−D_T. There are 39 internal negative edges, so if θ counts entirely negative triangles, exactly 36−3θ triangles have two negatives and one zero. Values h(T) can only be −3,−2,−1,0, with counts θ,36−3θ,159+3θ,36−θ respectively (the −1 count follows from Σ_T h(T)=−231; the remaining count from 231 triangles). Consequently Σ_T h(T)³=−447−6θ and
```
Σ_S h(S)³=−8640+18θ.
```
This row and its mixed versions are compatible with, but do not in isolation exclude, the rank42 M51 four-field exchange. In that branch the four θ coincide and are either zero or one.
