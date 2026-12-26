# The entire four-native-123 layer has an actual independent, unilluminated witness

Zhang, Yongxian.

In the rank-38 fourth entry without genuine 125 (that is, no genuine 018, 026 or 125), let N count the native genuine positive-charge 123 fields, D the unoriented genuine 016 lines, and E the number of native 123s with a positive edge. E is even: the unique positive edge uv of such a field Y has a distinct mate d_u+d_v−Y on the same edge, of the same native class. The [ordinary-shell proof](../2026-12-22-123-ordinary-edge-stock/README.md) gives the characterization. Write an unilluminated or dark field for one perpendicular to the real span of the 016s.

Our original 221-coordinate certificate proves throughout these two supports

    E ≤ 304004/424977 + (64856/60711)(D−379) − (3718523/424977)(N−4).

At N=4, the [previous lower price](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives D≥379. If D=379 or 380, E=0. At D=381 or 382, E≤2. In each of these four cases at least one of the native Ys is both dark and positive-shore independent, since [there is at most one illuminated native Y](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527). For D≥382, the [two-endpoint physical theorem](https://github.com/mxym/math/commit/473d2150919a215e6980b12914cbe82b7b7351bf) already gives at least two such fields (indeed at least three for D≥384). The [single-field physical price](https://github.com/mxym/math/commit/52bd19e980cbc13d8e53f972a8324f7bfa10691c) implies D≤390 as soon as such a field exists. Thus when N=4, **379≤D≤390**, with the endpoint parity bounds above. This does not exclude N=4.

## A native-Fano conversion with no illumination assumption

Let U=G123−99−7G014 count ordinary genuine positive-charge 123s. Consider P pairs (a native true Y, an unoriented Fano perpendicular to which Y does *not* lie). Each has an orientation F with Y·F=7 (products are multiples of seven; 14 gives charge-one squared norm 9 and is impossible). Send the pair to Z=Y−F of charge one, squared norm 23, nonnative class. The [five-field argument](https://github.com/mxym/math/commit/3e200604b0ab026742eb9eb491d930e4e3066974) proves that a nonunit has the form Z=d_p+F′ with F⊥F′, where p is their common negative point, and their common positive q is adjacent to p, necessarily giving a positive edge of Y. For fixed (Y,p) the Fano pair is unique: the vector Y−d_p=F+F′ pairs to 14 with each, and to at most 8 in absolute value with any other Fano line. Thus at most 4E inputs are lost to nonunits (≤2 pivots on the unique positive edge, ≤2 Fano choices each). If distinct inputs yield a common genuine Z, the Fano lines must be pairwise orthogonal by the same native-class product calculation as in the five-field proof. There are [no three pairwise orthogonal actual Fano lines](../../unpublished-neighbor-sieve/README.md#three-orthogonal-fano-configurations-cannot-coexist). Therefore P ≤ 2(U−N)+4E.

**When E=0 the map is injective at every D.** Indeed a repeated output gives v=F1−F2=Y1−Y2, native neutral of norm 28. The opposite-sign cells of two orthogonal Fanos are each a singleton, so v(p)=+2 and v(q)=−2 at distinct sites. The native charge-one vector d_p−v has norm 23. It is not a station (two distinct stations have squared distance 42 or 56), and is not nonunit because there is no native nonzero norm-14 Fano. Hence it is a genuine native 123. At p its entry is +1; at q its entry is 2−A_pq, which must be +1. Thus p and q are adjacent positive points in this native 123, contradicting E=0. Consequently P ≤ U−N when E=0, without assuming all native fields are dark and without assuming every site supports some 016.

Run the exact checker using the same [original four inputs and pinned parent](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e):

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py


Independent cold replay passed the original 221-coordinate identity; at N=4 the integer upper floors for D=379,…,383 are exactly 0,1,2,3,4, which give the claimed even ceilings. The physical injection uses only the already established genuine-field classification and orthogonal Fano incidence table.
