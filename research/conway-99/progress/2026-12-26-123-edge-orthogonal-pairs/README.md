# Orthogonal paired axes at one physical negative edge

Zhang, Yongxian

In rank 38 fix any actual edge uv. The number of original-native unit 123s whose six-point negative shore contains this edge is even and at most 36; equivalently there are at most 18 mate pairs there. In fact, if these m pairs have individual 8+s_i edges on their far eight-point support, then
~~~
20m+2 sum_i s_i <= 372.
~~~
This applies independently on every actual edge, without any excluded marker hypothesis. It does not assert a graph or a particular mate exists.

Let d_x=(3I-A)e_x, D=d_u+d_v, and choose one Y_i per [physical mate pair](https://github.com/mxym/math/commit/cae15db935e4005bc9540322aeffe25b627e46fa), its partner being -Y_i-D. Every such field has product -18 with D. For a second, different pair, the two cross products with an oriented Y_i sum to 18. Each is at most 9: the nonzero difference of two original-native 123s is a neutral field of even square divisible by 7, and the [original-native norm-14 shell is empty](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). Both products must therefore be exactly 9. The half-differences h_i=Y_i+D/2 have ordinary sum zero, h_i²=14 and are pairwise orthogonal. They vanish on u,v and their common neighbor c. On the 24 private neighbors (six plus and six minus on each root side) write h_i=σ_i/2 for the two signs. The only remaining nonzero coordinates are +1 on four far sites and -1 on four far sites. In particular selecting another representative only negates h_i.

Here is the exact projection bound, to distinguish 12 same-side edges from 12 cross edges. The orthogonal projection onto the real -4 eigenspace equals (3I-A+J/9)/7, as seen on the full adjacency spectrum 14,3,-4. Write K=3I-A+J/9. Its submatrix on the triangle u,v,c has diagonal 28/9, off-diagonal -8/9, eigenvalues 4 (perpendicular to the all-ones vector) and 4/3 (on constants). All the h_i vanish on that triangle. For any test vector z,
~~~
sum_i (z·h_i)^2 <= 2 [z^t K z - (Kz)_triangle^t K_triangle^{-1} (Kz)_triangle].
~~~
This is Bessel for the orthonormal h_i/sqrt(14), subtracting the projection onto the span of the three projected station coordinate vectors; K already contains the factor seven.

Private neighbors of u and v each induce six disjoint edges. The edges between the two private sets form a perfect matching of size twelve. On any such boundary edge xy use z=e_x-e_y, so z^t K z=8. On a same-side edge (Kz)_triangle=0. On a cross edge it is (-1,1,0) up to sign, so the subtracted quantity is 1/2. Each pattern alternating across the edge contributes one to Bessel and the other patterns contribute zero. Thus at most 16 paired axes can alternate on a fixed same-side edge, and at most 15 on a cross edge. The total allowable alternating-edge incidences are at most 12*16+12*15=372. In the [exact mated boundary deck](https://github.com/mxym/math/commit/dbd587d305ba2a3fb245cabb9432258ac5cd97d2) the number of same-sign edges across the full boundary is 2(2-s_i), hence each pair occupies 20+2s_i alternating edges. This establishes the inequality and the integer cap.

A reusable interpretation: any two of the actual paired axes give two distinct original-native norm-28 lines h_i+h_j and h_i-h_j. All 2*binom(m,2) such lines at this one edge are distinct up to sign by orthogonality; this is an inventory within one edge and is not added across different physical edges without controlling reuse.
