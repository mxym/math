# Opposite positive diagonals of one square have nonpositive 121 product

Zhang, Yongxian

Consider distinct real 121 square receipts on one physical square of a hypothetical `SRG(99,14,1,2)`, in the no-018 setting of the [physical marked-square theorem](https://github.com/mxym/math/commit/f380bd84d83d12f2bb85d670dd3355fbcf953564). Suppose their positive diagonals are opposite: write the square cyclically as `p,c,x,d`, and name the first field f with main point p, isolated point x and other main tip P, and the second h with main c, isolate d and other main Q. Choose labels p/x and c/d independently to make this so. Let L_f and L_h be the respective four dark negative leaves that neighbor P and Q, and put l=|L_f ∩ L_h|. Then, at any rank,
```
              f·h ≤ min(0,l−1).
```
In particular every such product is nonpositive, and it is negative if the leaf sets are disjoint. No claim of a square capacity or a rank exclusion follows by itself.

**Dark inventory.** Let D be the 51 sites seeing no square corner, excluding the corners. The marked-square theorem gives, for each input F=f,h, precisely two positive darks Y_F and five negative darks in D. These negatives consist of a special b_F adjacent to both members of Y_F, and L_F of size four: each leaf sees its actual extra main tip and exactly one of the two Y_F sites. This last fact also follows because each pair (extra main tip, positive dark) has two distinct common negative neighbors, each of which has exhausted its two positive neighbors. The four caps and two normal wings of the negative corners are zero in F. Since the positive diagonals are opposite, all products outside D vanish except the four corner contributions, each −1. Therefore
```
  f·h = −4 + f|D · h|D.
```
Ignoring opposite-sign intersections can only increase the right-hand dark product. Write Y=Y_f, Y'=Y_h, b=b_f, b'=b_h. Then
```
  f|D · h|D ≤ |Y ∩ Y'| + l + [b=b'] + [b∈L_h] + [b'∈L_f].
```
If |Y ∩ Y'|≤1, the three indicators sum to at most two: when b=b' both cross-leaf indicators vanish. If Y=Y', neither cross-leaf indicator is possible, since b (or b') is adjacent to both common dark positives while a leaf is adjacent to exactly one. Thus the dark product is at most 3+l and f·h≤l−1. When P and Q are adjacent, their unique common neighbor in the graph gives l≤1, since each shared leaf is an actual common neighbor. This proves the nonpositive bound in that case.

**Nonadjacent tips.** For completeness the complementary bound f·h≤[P~Q] requires no imported pair classification. Put d_v=(3I−A)e_v and define the physical reflected 121 partner f'=d_p+d_P−f. Recall for charge q that u·d_v=7u(v)+2q, d_v²=23, and the ordinary coordinate sum is −11q. Here f'(x)=−1: x misses both p and P and f(x)=+1. Each negative corner of a source sees the two positive opposite corners and no negative neighbor; it is zero at every other neighbor of such a corner. Therefore h(P)=0, f(Q)=0. With V=f'+h+d_x and t=f·h we obtain f'·h=−3−t, f'·d_x=h·d_x=−5, hence ||V||²=39−2t. V has charge three, so
```
  Σ_v V(v)(V(v)+1)/2 = (||V||²−33)/2 = 3−t .
```
Every summand is nonnegative. The values at P and x are +1. Since Q lies in the normal c-wing it misses p and x, and V(Q)=1−[P~Q]. These three distinct sites give 3−t≥3−[P~Q]. In particular t≤0 for nonadjacent tips as well. This completes the claimed joint bound.

For families on opposite diagonals, summing over actual pairs gives the direct aggregate bound `Σ f·h ≤ −#{(f,h): L_f ∩ L_h=∅}`. Reflected partners were used only in the proof and are not counted as extra receipts. No enumeration or numerical solver is needed.