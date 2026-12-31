# An edge correction to the two-frame inequality

Zhang, Yongxian

Let T,N,F count unoriented genuine 026, 018 and Fano axes in an SRG(99,14,1,2). Let h count unordered pairs of Fanos of absolute product four. We prove

    65745 T ≥ 12296 F² − 352251 F + 40302 h                  at all ranks,
    115882038 T + 1218047346 N ≥ 22845237750                 at rank 38.

In particular **T + 11N ≥ 198 at rank 38**. This does not exclude that rank. The new ingredient is to keep some of the off-diagonal energy that is left after removing the projected diagonal. All vector spaces below are real.

## Notation

Use the definitions and elementary frame identities of [the two-frame proof](../2026-12-31-rank38-two-fano-frames-197/). Write A for adjacency, P=(27I+J−9A)/63 for the −4 projector, t for the sum of the F unsigned support indicators and u for its projection onto the +3 space. Let a,b,c,d count Fano pairs of product one, two, and the two types of four, in absolute value. Put p=binom(F,2), h=c+d. As there,

    R = 63||Pt||² = 2F(36−F)+18a+72d−36h,
    U = ||u||² = 14F+4p−2a+4h−(14F)²/99−R/63.

X,Y are the centered sums of the unit signed and unit projected-support line projectors. Set M=X+(11/9)Y and α=(35−9·11/9)/490=24/490. The +3 part of diag M is αu. Exactly remove this component by putting

    D = M − (3969/972)α P diag(u) P.

Here diag(u) is a diagonal matrix. Since the entrywise square of P acts on u by 972/3969, the removed matrix is orthogonal to D. In particular

    PDP=D,    ||D||² = ||M||² − (3969/972)α² U.

## What remains on the edges

Take one coordinate per **unordered** edge xy. Let r_xy count Fano supports containing both endpoints, and let L_xy be u_z at the unique third vertex z of the triangle through xy. Let B be the unsigned edge-by-vertex incidence matrix, and use a subscript ⊥ for orthogonal projection off its column space. Thus a constant or any edge function v_x+v_y vanishes after this projection.

On an edge xy, the signed-frame contribution to X is −r_xy/14 up to a constant, since the two Fano shores are independent. For Y, the entries of 63P s_i on support, blind and remaining sites are 5,14,−4, i.e. −4+9s_i+18w_i with w_i the blind indicator. A blind vertex does not touch its own support or another blind vertex of the same Fano. Thus modulo column functions of B only the support-support coefficient 81/4410 times r survives in Y. This gives M_edges,⊥ = −α r_⊥.

For xy adjacent, direct multiplication using Au=3u and sum u=0 gives

    3969 (P diag(u) P)_xy = −243(u_x+u_y)+81u_z.

Consequently D_edges,⊥ = −α(r_⊥+L_⊥/12). The following are exact formulas:

    V = ||r_⊥||² = 28F+2b+8h−(28F)²/693−16U/17−16R/630,
    W = ||L_⊥/12||² = (7−9/17) U / 144.

Indeed each support contains 28 edges; two supports share 0,1,4 edges at products 1,2,4 respectively. Here we use the [common-edge theorem](../2026-12-24-fano-k2-common-edge.md) and the [common-square description](../2026-12-31-fano-square-three/). Therefore ||r||²=28F+2b+8h. Also Bᵀr=4t and BᵀB=14I+A. Projecting a vector y onto the columns removes squared norm (Bᵀy)ᵀ(14I+A)⁻¹(Bᵀy), with denominators 28,17,10 on constants, +3,−4. For L one has ||L||²=7U since each vertex lies on seven triangles, and BᵀL=Au=3u because the neighbors of each vertex form a matching. This proves both formulas.

## Why edge energy costs more than twice its unordered sum

At vertex x, subtract the mean from the fourteen entries D_yx on its neighbors. On this neighborhood the principal submatrix of P is (27I+J−9H)/63, where H exchanges mates. After centering, its largest eigenvalue is 4/7. The centered restriction of any vector in the range of P therefore has squared norm at most 4/7 times its full squared norm: compose coordinate restriction with P and then centering, and multiply that operator by its transpose. Apply this to every column of D.

The two oriented copies of r_⊥, or of any edge vector orthogonal to the columns of B, sum to zero at each vertex. Therefore subtracting the individual neighborhood means preserves the doubled projection onto that subspace. More explicitly, the inner product of the centered directed entries with the two copies of D_edges,⊥ equals 2||D_edges,⊥||². Cauchy–Schwarz gives

    (4/7)||D||² ≥ 2||D_edges,⊥||².

Use ||x+y||² ≥ (7/9)||x||² − (7/2)||y||², obtained by adding a square. The following is nonnegative:

    Q = ||D||² − (7/2)α² ((7/9)V − (7/2)W).

## Elimination

Substitute the frame inner products from the preceding proof and the identities above:

    (187425/2)Q + (605279/315)R
        = −12296F² + 352251F + 65745(a+2d) − 40302h.

Use [a+2d≤T](../2026-12-31-fano-016-026-bank/) to get the first claim. At rank 38 use [the four-source inequality](../2026-12-31-global-024-four-banks/) in the form 2399T+18600F+30223N≥1049215+292(p−h). Eliminating h yields

    115882038T+1218047346N ≥ 9474524F²−858358584F+42285462930.

The integer minimum is at F=45. The coefficient of N is less than eleven times that of T. Dividing and rounding up gives the stated integral bound. No condition on the presence of other families is needed.

Run `python3 -IB verify.py` for exact checks of the incidence, projection and elimination arithmetic.
