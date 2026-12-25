# An exact five-shell tight frame recovers all 99×99 adjacency entries

Zhang, Yongxian

Work on the selected rank-42 determinant-49 {026,228,230} face, no Fano, no 335 or 444, and the N=412, (M,S)=(0,1) endpoint. The 123s are the 99 stations and the extra s, f is the integral quarter-center of the actual 412 marks. All statements are conditional on this face, and neither assume a graph has been found nor exclude it.

For a raw field g of charge a put g'=g+(a/9)·1 in the real −4 space of dimension 44. Define S_{at}=Σ g'(g')ᵀ over the entire oriented raw shell of charge a and square t. Neutral shells include both signs; positive charges are counted only at the stated charge. Let P=(3I−A+J/9)/7 be the orthogonal projector. The main identity is a **positive tight frame**:
```
        4 S022 + S026 + 2 S028 + 8 S333 + 4 S339 = 10136 P.
```
Thus it holds on every ordered pair of vertices and when tested against any real direction, not only as a trace, integrated count, or station diagonal. The five oriented sizes in order are 220, 4720, 2080, 412 and 1026. Their centered squared lengths are 22,26,28,22 and 28. Equivalently the weighted column matrix X has XXᵀ=10136P, so (XᵀX)²=10136 XᵀX and rank X=44.

For raw coordinate outer sums G_{at}=Σggᵀ let m_xy count 333s containing both x and y (m_xx is the point count). Using the [proved barycenter identities](https://github.com/mxym/math/commit/3db826f9b09be8d074dd109f9e6915f1802a668a),
```
  4 G022_xy + G026_xy + 2 G028_xy + 8 m_xy + 4 G339_xy
    = 4344[x=y] −1448 A_xy +976 −12(f_x+f_y)+4(s_x+s_y).
```
In particular these actual shell arrays, f and s linearly reconstruct A on *every* pair. Indeed Σt_T=4f−136·1 and Σg_339=f−342·1−3s. Centering 8S333+4S339 adds 12(f_x+f_y)−4(s_x+s_y)−7336/9 to 8m_xy+4G339_xy. The projector's J coefficient is 1448/9, giving 976 after clearing that shift. For any particular T the frame also prices its full intersection distribution through the term 8Σ_U(|T∩U|−11)²; all the other summands are actual nonnegative squared contacts, and their total with this term is 222992.

Two companion (signed) covariance identities are
```
 −5 S022 −6 S026 +8 S028 +S030 +S032 +144 S123 = 89824 P,
 32 S022 +16 S028 +2 S030 −S032 +36 S228 +18 S230 +66 S333 = 55160 P.
```
Besides the five above, the actual oriented sizes used for tracing are G030=35868, G032=89288, G123=100, G228=792, G230=1744. The numbers do not rely on any six-mark double-cover type argument.

## Literal parity and a second, unweighted 026 frame identity

Let B_t(x,y) count **unoriented** neutral t-axes whose two indicated coordinates are odd. For 022,026,030,032 these are simply support coincidences of unit fields: a double gives a forbidden short translate. Let C230(x,y) count positive-charge 230s with odd coordinates at x,y. These 230s are unit too: a positive double subtracts its station to yield charge-one square 17; a negative double adds a station to yield a charge-three square 33 with a positive coordinate, not a negative indicator. Absolute values ≥3 violate a translated charge/norm floor (a −3 would already give charge-three cost 19). Then for distinct vertices and also on the diagonal,
```
  B26(x,y) ≡ 0  (mod 2),
  m_xy ≡ B32(x,y)+C230(x,y)
       ≡ B22(x,y)+B30(x,y)+C230(x,y) (mod 2).
```
For the first assertion take the raw 99×99 formula modulo four: G028 has even entries by sign pairing, and G026 is twice the unoriented signed sum. For the second assertion divide each companion identity by two before reducing modulo two (all center denominators 9 and the projector denominator 7 are odd). S032/2 is the neutral unoriented sum. In S230 the shift 2/9 vanishes modulo two. In S333 the shift is one modulo two, but m_xy differs from the centered sum only by the two point counts and 412, all even by the four-divisibility theorem. The first companion identity gives B22+B30+B32 even.

In fact the 026 incidence parity has an exact sign-sensitive strengthening. In the anisotropic F7² coordinates of the pinned harmonic archive, the 026 projective directions are the two coordinate axes with representatives (0,2),(2,0) and the two diagonals (3,3),(3,4). Form the sum of q qᵀ over the **unoriented** actual 026 axes in each of these two groups. The two entire matrices are **equal**, not merely proportional. In particular each physical site sees the same 026 support count in the two groups, and for any pair of sites their signed support coincidences agree between groups. Equality of traces (and the scalar 4720) gives 1180 unoriented 026s in each group. No individual 026, graph automorphism, or matching between columns is asserted.

## Proof and exact reproduction

Use the [pinned original rank-42 native harmonic archive](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz), SHA-256 `7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b`. Only its published harmonic polynomials, auxiliary shells/station setup and valid harmonic identities are used; there is no graph sample, fitting or LP. Inputs are the same as for the [previous first-order signed transfer](https://github.com/mxym/math/commit/e7decc2f3b99480a1afae017de665fb3720a699b). The new step is keeping the trace-free **physical degree two**, then exact rational elimination.

For two arbitrary real physical directions u,v of the same norm in the 44-dimensional summand, mark a shell by the unknown
```
 X_at = Σ_g ((u·g')²−(v·g')²).
```
Insert a test direction (Y u,h) in physical and 4 auxiliary dimensions into each genuine source harmonic identity, subtract the test with (Y v,h), and take the coefficient of Y². In the archive normalization, the physical component of a lattice point is a fixed common scalar times g' (independent of its shell). All norm-derivative terms cancel because ||u||=||v||. The coefficient is a common scalar times the auxiliary weight H_d''(z,V,2n), with two derivatives in its scalar first argument z, V=9hᵀΓh and z=3(w·h)/scale, scale=1 or 3 for the unshifted/shifted auxiliary summand. Explicitly each H_d term c_j z^{d−2j}(V·2n)^j contributes c_j(d−2j)(d−2j−1)z^{d−2j−2}(V·2n)^j. Both traces and this difference concern the *same actual fields* in the same graph.

For the ordinary whole-shell rows average over the eight norm-circle rotations in the gluing plane: each nonzero residual appears uniformly (denominator eight), zero remains fixed. Multiply by two for a positive charge, as the negative-charge reflected fields in the ambient lattice give the same even contribution. With the native raw absences and no 222, the system has 46 variables. Exact independent row counts after degrees 2,4,6,8,10,14 are 8,18,30,37,39,39. verify.py proves each of the three displayed coefficient vectors belongs to the rational row span. Thus the corresponding covariance combination is scalar on the whole 44-space by polarization and zero on its complement. Tracing, using each centered squared length t−11a²/9 and the raw sizes independently proved by stock.py, gives exactly 10136,89824,55160. The stock checker is a specialization of the [original true-site count proof](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac).

For the 026 sector equality, average the **same** physical-degree-two identities with signs (−1)^j over the eight powers of R:(x,y)↦(2x−2y,2x+2y) modulo seven. R preserves the form and labels; −I=R⁴, so the character is unchanged upon passing to unoriented projective classes. Within each nonzero norm circle the single unknown is Σ_c χ(c)X_at,c, with either initial phase fixed once; the zero-residue shell drops out. The same derivatives and signed auxiliary weights give 37 variables and row ranks 6,13,23,30,33,33. Exact elimination shows that the 026 coordinate alone vanishes. Thus its signed sector covariance is scalar. Finally repeat the signed gluing argument in physical degree *zero*, with H rather than H'', to verify its signed population difference is zero. Equal lengths imply zero trace, hence the operator itself vanishes. Averaging different valid gluing identities does not assume an automorphism of the 99-site graph.

Run in this directory (Python, NumPy, SymPy):
```
python3 -I -B verify.py /path/to/rank42-one-fano-rich.tar.gz
python3 -I -B alternate.py /path/to/rank42-one-fano-rich.tar.gz
python3 -I -B stock.py /path/to/rank42-one-fano-rich.tar.gz
```
A prime selects independent original rows, but the stated identities are finally verified over the rationals. This supplies exact constraints on the 412 endpoint, not an existential conclusion.
