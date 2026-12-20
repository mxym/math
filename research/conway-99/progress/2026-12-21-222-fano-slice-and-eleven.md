# Two supplements to the 22-coclique exchange count

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), D=3I−A, and use the convention (A+4I)f=−2a·1 for a charge-a field. Its centered vector is f+(a/9)1. The 222s in this note are −1_I, where I is a 22-coclique.

**The no-026 matching counts hold in each maximal seven-extension.** The [global matching theorem](2026-12-21-337-fano-switch-fibres.md) associates to each original unit 014 exchange F=1_S−1_R its two 22-cocliques I=S∪Z and J=R∪Z, where the 15 points Z see neither Fano shore. Put h=A1_S−3·1_R−1; the height formula gives h=−1_I, with the reversed field giving h'=h+F=−1_J. Center h, which has charge two. Modulo seven, h+(2/9)1=−D1_S+3F, since −1+2/9≡0. The sum of the seven centered site vectors on S is D1_S+(7/9)1, with residue that of D1_S, and has trivial class in the native discriminant quotient. Thus the corrected classes of h and h' are 3F and 4F=−3F in the quotient. For *any* maximal totally isotropic subgroup H, F eligible (F⊥H) therefore implies both endpoints eligible. No 026 globally ensures no 222 endpoint is reused. In fact one can impose the weaker assumption that the chosen extension has no eligible unit 026: for two eligible Fano vectors that meet there at a coclique, their signed difference as in the global matching proof is also eligible in H. With oriented native field counts one has N014(H)≤U222(H), and even the count at any fixed value x of the residual obeys N014(x)≤U222(3x), orienting each F to the displayed endpoint.

**Distance eleven.** This part needs no rank, Fano or avoidance assumptions. Take distinct 22-cocliques I=C∪S and J=C∪R exchanging eleven points, so |C|=|S|=|R|=11. Each site outside any 22-coclique sees four of it (equality, or the elementary first two moments). Every S-site has four neighbors in R, and conversely. Other sites see a common height h in S and R; by the contact moments in the preceding 22-coclique theorem, sum(h−1)(h−2)=0 at r=11, so these 66 sites have h∈{1,2}. The height sum is 110, so they form classes L of size 22 at height one and X of size 44 at height two. Put f=1_S−1_R and u=A1_S−3·1_R−1. Charge of u is −2 by (A+4I)A=3(A+4I)+2J and (A+4I)f=0. A coordinate check on C,S,R,L,X gives exactly −1_I−u=−1_X, a charge-four field, so each outside-X point sees eight X neighbors and each X-point sees four.

These conditions give the following exact equitable neighbor counts, with both rows and columns ordered C,S,R,L,X:
```
0 0 0 6 8
0 0 4 2 8
0 4 0 2 8
3 1 1 1 8
2 2 2 4 4
```
For example a height-one point sees three of C because it sees four of I; the unique remaining neighbor belongs to L. Thus L is 11 independent edges, X is 4-regular, S∪L and R∪L each give genuine unit 333s upon negation, and 1_C−1_L is a unit 133. In each 333 every component is a cycle of length divisible by three: an L-site has one S-neighbor and one L-neighbor, while every S-site has two L-neighbors (or replace S by R). No theorem here forces a triangle among those cycles.

**The distance-eleven bridge is genuinely between different extensions.** Each 222 has isotropic seven-class, so eligibility in a fixed maximal extension forces its class into the chosen isotropic subgroup itself. The original seven-pairing of the two centered 222 indicators is the graph-coordinate inner product $154/9-r$ reduced modulo seven. A common extension is therefore possible only when $7\mid r$, so the distance-eleven pair above cannot have a common extension. The identities nevertheless identify the classes of the outputs in the full discriminant space. With brackets for the original seven-class and $b=-1_I$, $b'=-1_J$, the output $c=-1_X$ satisfies $[c]=4([b]+[b'])$, since the centered class of $u$ equals $3([b']-[b])$. The two 333 classes are $-[b']-[c]$ and $-[b]-[c]$ by the partition into five cells; the 133 class is the first of these minus $[b]$. These are population links across extensions, not evidence for any distance-eleven pair inside one extension.
