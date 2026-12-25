# The actual 99-vertex adjacency is determined by four ternary shells, or by two real spans

Zhang, Yongxian

**Scope.** Only the rank-42, determinant-49, no-Fano face with support in {026,228,230}, no 335/444, G333=412 and (M,S)=(0,1). This is a graph-reconstruction and incidence test, not an exclusion or construction. No six-mark table is used. We write A for adjacency, J=11ᵀ, P=(3I−A+J/9)/7 for the rank-44 orthogonal projector onto the −4 space. The oriented shell S_at is the sum of g′g′ᵀ with g′=g+(a/9)1; raw neutral shells contain both signs. The unique nonstation 123 is s, with values +1/−1/0 at 6/17/76 sites.

## Neutral shells alone: exact entries and a four-shell test over F₃

Form L=−5S022−6S026+8S028+S030+S032 using only the actual neutral axes, both signs counted. The [companion covariance and stock theorem](https://github.com/mxym/math/commit/16008597eeefa08ca6d7d4788f9aea5b82da1715) gives L+144S123=89824P. Every station d_x=(3I−A)e_x centers to 7P e_x, so S123=49P+s′s′ᵀ, where s′=s+1/9. It follows that
```
L=82768P−144s′s′ᵀ,
L/16=739(3I−A)+82J−s1ᵀ−1sᵀ−9ssᵀ.     (1)
```
In particular L is entrywise divisible by 16. Its diagonal, divided by 16, is 2288,2292,2299 precisely at s=+1,−1,0 respectively. Off the diagonal it is one of 71,75,81,82,83,91 for a nonedge and the *same* six numbers minus 739 for an edge. Thus its sign recovers the adjacency with no prior knowledge of any 333 or the exceptional s. Equation (1) furthermore forces −9L/16 mod 739 to be the rank-one matrix (9s+1)(9s+1)ᵀ (739 is prime). This is an exact all-site congruence on the neutral-shell tensor.

Even the 026s can be discarded for deciding edges. For distinct x,y let H_t(x,y) count the unoriented true neutral t-axes with q_x and q_y *different* modulo three. Orientation does not affect that predicate, including nonunit 028s. Then
```
A_xy ≡ H_22(x,y)−H_28(x,y)+H_30(x,y)+H_32(x,y)  (mod 3).
```
In particular the residue 2 cannot occur. Evaluate (1) on e_x−e_y: the left quadratic form for L is 11824(6+2A_xy)−144(s_x−s_y)². Modulo 3 it equals 2A_xy; on the shell side, a square is the indicator of being nonzero modulo three, the two signs contribute twice, and the 026 coefficient vanishes. This determines every one of the 4851 unordered pairs from four ternary axis families; it is not a construction of those families.

## Just two types suffice with their actual coordinates

Independently choose **either** of the two previously proved equal-covariance 026 blocks: the axis-direction pair (0,2),(2,0), or the diagonal-direction pair (3,3),(3,4), in the published residue chart. Let Q be the covariance of all 1180 unoriented 026s in that block, and U28 the covariance of all 1040 unoriented 028s. The two blocks have equal covariance and partition the signed axes up to sign, so S026=4Q and S028=2U28. Then
```
Q+S446 = 329P + U28 + s′s′ᵀ + S333.                     (2)
```
This is an identity of positive operators, not just traces. Its independent whole-shell input, verified in verify.py by the same actual 46-column harmonic rows as the companion theorem, is
```
S026−2S028−4S123−4S333+4S446=1120P.
```
Trace uses the positive-charge 446 count 832 from [the actual inventory](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc), alongside oriented stocks 4720/2080/100/412. Substitution gives (2). Thus the selected 1180 axes and 832 centered 446s span precisely the full 44-dimensional physical space: they lie in it, and their frame operator has every eigenvalue there at least 329. From their actual coordinates alone, project orthogonally onto their span and recover A=3I+J/9−7P. No 333/123, other half of the 026s, vertex neighbor data, or 339s need be supplied to execute reconstruction. Neither a single shell spanning nor the existence of any such incidence lists is asserted.

**Independent exact reproduction:** use the [pinned original harmonic archive](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz), SHA-256 7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b. Run `python3 -I -B verify.py /path/to/rank42-one-fano-rich.tar.gz` (NumPy/SymPy). The membership and trace are exact over the rationals; the checker also tests every s_x,s_y,edge-state combination in the two finite congruences.
