# The 339/446 inventory forces real balanced remote subgraphs at the 412 endpoint

Zhang, Yongxian

Assume the [unique extra-123 endpoint](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0): rank 42, determinant 49, the selected {026,228,230} face, no Fano, G335=G444=0, G333=412, (M,S)=(0,1). Thus there is no real 222 and the only positive-charge 123s are the 99 stations and the unit field s=1_P−1_Q (six positives, seventeen negatives). Write yz for the unique edge in Q and σ=1 if its triangle tip belongs to P, 0 otherwise. All counts in this note refer to genuinely distinct positively charged fields, not a conjectural isomorphism classification. Nothing assumes a high 333 exists. The underlying graph and the entire 412 endpoint remain unresolved.

**Main identity.** Write I for the number of unit 339 fields with an independent positive triple. Let b_x be the number of unordered complementary splittings of the 84 remote nonneighbors of x which actually come from charge-four 446 fields with a negative double at x. Then

> 2 Σ_x b_x = I + 37 + σ.

In particular there are at least **19 actual anchored splittings**, and when σ=0 there is at least one independent-positive 339. This is **not** a claim of 19 different anchors. At one anchor distinct splittings give normalized lines of squared norm three and mutual products 0 or ±1 in a 30-dimensional space. We do not claim this is already impossible.

## 1. Exact shell partition

A charge-a integer field g has Σg=−11a, Ag=−4g−2a·1 and d_x·g=7g_x+2a for d_x=(3I−A)e_x. Write n=||g||²; thus Σg_x(g_x+1)=n−11a. The products of distinct stations at adjacent and nonadjacent vertices are −5 and 2, respectively, and d_x²=23.

For a 339 the excess is six. The one exceptional coordinate +2 would yield g−d_x of charge two and square 22, absent. A lone −3 with every other value nonpositive is impossible: (Ag)_x=6. In the remaining cases there are three coordinates each +1 or −2, the rest zero or −1. At every −2 there is neighbor sum two. This forbids two or three −2 entries (not enough positive mass). If there is one −2 at x, the two positive sites must be neighbors of x, and x has no negative neighbor. Then h=g+d_x has charge four and square 46, with h_x=1. Conversely every 446 with its unique +1 at x has exactly 45 negatives of value −1, and h's neighbor sum at x is −12. Exactly two of x's fourteen neighbors are zero; g=h−d_x has −2 at x, +1 at precisely those two sites and norm 39. These are inverse bijections. The only other type of 446 has one −2 and 42 single negatives, by its excess two.

A unit 339 has three positives B and 36 negatives. If B induces e edges, g−D_B has neutral square 42−14e since D_B²=81−14e and g·D_B=39. Thus e=2 would give the forbidden 014. If e=3 we have g=D_B; conversely each physical triangle gives its own such field. There are 99·14/6=231 triangles.

If e=1, let uv be the edge and r the independent third positive. Then g−d_u−d_v is a 123 (square 39+36−52=23). Its value at r is +1, not a coordinate of any station, so it is s. Its values at u,v are −1, so uv=yz. Conversely h=s+d_y+d_z always has charge three and square 39. At the common tip c it is s_c−2; since no other Q point has a Q neighbor, c is in P or O. If σ=0 this is −2 so the field is nonunit. If σ=1 the field is unit: the endpoints both become +1, the tip becomes −1, each remaining vertex gains 0 or −1, and no other negative is adjacent to y or z. The two endpoints have exactly three positive neighbors each, with c the only overlap. Thus the third positive is the unique p* in P adjacent to neither endpoint; it is isolated from them. There is exactly σ such field.

We have shown G339=231+σ+I+#positive-single 446 and G446=#positive-single 446+#negative-double 446. The [same marked native equations](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0) give G339=1026 and G446=832; stock.py checks both rational identities against the original authenticated rows. Subtraction proves #negative-double 446=I+37+σ.

## 2. Real splittings and exact local spectrum

For a negative-double 446 h centered at x, all fourteen neighbors of x are zero: (Ah)_x=0 with no positive entries. Let Z be its 42 negative sites outside x, R the 84 remote vertices. Every nearby vertex has six neighbors in Z (besides the double x); every remote vertex has four neighbors in Z if in Z and eight if not. The complementary field h'=−1−d_x−h has the same double and takes the complementary half of R. In particular the splits count each such field exactly twice per unordered complementary pair, and h'≠h. Conversely these three neighbor conditions on a 42-subset of R give the integer eigenfield h=−2e_x−1_Z. If constructing a split from the neighbor equations alone, membership in the selected native extension must also hold to count it here. The bijection is with splits realized by the true fields; no converse saturation assumption is made.

Take N=N(x) and denote by M its seven-edge matching, by B the N×R incidence and by K the R×R adjacency. Each remote vertex sees two nonpartners of N; each pair of nonpartners has exactly one common neighbor beyond x, necessarily remote. Thus R indexes the 84 edges of the complete seven-partite graph with parts of size two; each selected half is a 6-regular spanning subgraph there. Its sign vector v=2h+1+d_x is supported on R, with values ±1, Bv_R=0, Kv_R=−4v_R. Every remote vertex has degree twelve inside R.

In particular the relevant local eigenspace has exact real dimension 30. Indeed BBᵀ=11I+J−M has positive eigenvalues 24,10,12, so B has rank fourteen. BK=2J−B−MB by A²=12I−A+2J. On im Bᵀ, K has eigenvalues 12 (once), −2 (six), 0 (seven). On its seventy-dimensional orthogonal complement ker B, K²+K−12I=0 by the RR block of the same identity; the trace on that space is zero, so its multiplicities are 40 at +3 and 30 at −4.

Moreover every 446 has zero signed residue in the [determinant-49 anisotropic plane](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb), since 9·46−11·4²=238≡0 mod 7. The polarized norm congruence gives 9h·k−11·4²≡0 mod 7 for two such fields. At the same x, h·k=4+|Z_h∩Z_k|, so the intersection is divisible by seven. For different unoriented splits, intersections 7 and 35 would produce a real difference of square 14, after optionally complementing one half; 0 and 42 would be the same split. Thus intersections are 14,21,28. The products of v_R/√28 are 0 or ±1, with squared norm 3.

## 3. Exactly which intersection-three pairs share an edge

Let t=−1_T and u=−1_U be distinct actual equitable 333s. At |T∩U|=3, h=−1−t−u is a unit 339 with positive triple T∩U. If this triple contains any edge, Section 1 gives precisely two alternatives:

- A true triangle F. Then h=D_F and U is the genuine triangle reflection of T in F.
- The unique configuration with edge yz and third point p*: h=s+d_y+d_z. Necessarily both marks are low because s·t=s·u=−1 (the two endpoint stations have product −1 with each mark, and h·t=h·u=−3). This is precisely the genuine QQ-edge involution of the [connected-component theorem](https://github.com/mxym/math/commit/3cf441a147b94ad9742ebd4570ffac90e2a89400); σ=1 and both contain exactly those two negatives.

Conversely each of these reflections has intersection exactly its positive triple, so each T has exactly τ(T)+1_{T low and yz⊆T} such partners; τ(T) is its number of triangle components. Every other intersection-three pair has an independent intersection and its reflected 339 is in I. This does *not* count independent pairs injectively into I.

For comparison, a high T and low U intersect in at most sixteen points. If l=|T∩U|≥17, the [true pair spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd) leaves 17,18,19,20. Then g=s+u−t has charge one and square 61−2l; 27,25,21 are absent. At l=19 the cost is 23 and s·g=9, so g must be a station of a positive point of s (not s itself). But t·g=−1 places this point in high T, which avoids all six positive sites. Also two high marks meet in at least ten points: both use thirteen of the seventeen Q, and at l=9 their folded field t+u−s+1 has absolute charge four and square 26+2l=44, absent.

## Replay

Run python3 -I -B verify.py (standard library) for the integer classifications and the graph and pair arithmetic above. Run python3 -I -B stock.py rank42-one-fano-rich.tar.gz (NumPy/SymPy; supply the [published pinned archive](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz)) to derive both shell totals from the exact rational span of native rows.
