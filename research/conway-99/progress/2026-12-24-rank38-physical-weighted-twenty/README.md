# A twenty-split physical 024 capacity and two real 016 reverse prices

Zhang, Yongxian

With the notation of [the paid twelve-direction bound](https://github.com/mxym/math/commit/b8cc76819c46cc2911380d2f0a519b55f03d9364), the **total number of actual splits**, not merely distinct residue directions, satisfies on every rank-38 face
\[
    E_6\le 20L_{24}+X+Y+8P.
\]
In particular it is at most 20 on each physical 024 when raw 016 and 026 are absent. This replaces 48 in the linear row, not the separate quadratic twelve-direction row. On the whole rank-38 domain the unordered physical boxes also satisfy
\[
  W_{16,20,36}\le4L_{16}L_{20},\qquad
  W_{16,16,40}\le12\binom{L_{16}}2.
\]
None is a global graph exclusion.

### Counting genuine multiplicity, not just distinct projective residues

After the paid deletions already proved, a fixed 024 has physical half-splits with products \(0,\pm2\) and no five that can be signed to have all products \(-2\). Residue directions are normalized norm-one points in the square five-space over \(\mathbf F_7\), with pair products \(0,\pm1\) up to sign. There are at most twelve directions. Give each its actual multiplicity \(m_i\). Every switchable all-positive tangent clique has total weight at most four: orient all lifts to those representatives and every distinct pair, including repeats of one direction, has real product \(-2\). In particular \(m_i\le4\).

Call directions with \(m_i\ge2\) heavy. A triple of heavy directions cannot have switched-all-positive products. The checker uses the same rooted \(x+e\), perpendicular \(z\), and split determinant polar form as [the twelve-direction enumeration](https://github.com/mxym/math/commit/42f4245ad57878dc522c37d7c14b9fa7b661419b). With a heavy root the tangent heavies have distinct rows and columns: two on the same ruling and the root would make a positive triangle. The code forbids *every* switchable-positive heavy triangle, including triangles not containing the root. A rooted star with any tangent neighbor can fix its first oriented rank-one \(e\) by transitivity. In each branch add all possible perpendicular heavy directions by clique search, omitting a third vertex exactly when its signed product around a previous pair is \(+1\). With an orthogonal-only root the greatest total heavy size is **five**, root included. Across the six possible nonempty tangent star sizes the counts are \(1,98,1176,2597,735,147\); the greatest full heavy size is **nine**.

In the nine-heavy case select a root of maximum heavy tangent degree (some tangent pair must occur; mutually perpendicular norm-one directions are independent). List every nine-heavy completion, retaining the chosen root only if it has maximum degree. This tests 294 rooted completions. For each, check every other projective point admissible relative to the root (384 oriented tangent and 168 unoriented perpendicular candidates). Any additional light point must make allowed products with every heavy and cannot form a switched-positive triangle with two heavies, since \(2+2+1>4\). No point survives in any of the 294 completions.

If all weights are at most two, the eight-or-fewer heavy case therefore has total at most \(12+8=20\), and nine heavies have total 18 with no other direction. Otherwise root at a weight at least three. Every other heavy is perpendicular to it, so the orthogonal-only bound just proved gives at most five heavies. If at most four are heavy and no weight four is present the mass is at most \(12+2\cdot4=20\). A weight-four root has **all** other directions perpendicular, so by the unconditional seven-point perpendicular clique bound in the twelve-direction paper there are at most eight directions; with at most four heavies their total mass is at most \(8+3\cdot4=20\). For five heavies and only one weight above two add at most seven to the twelve directions. For five heavies and two weights at least three, fix that perpendicular pair. All other heavies lie in their perpendicular three-space of square determinant, where unequal unit directions cannot have products \(\pm1\): after sign choice their difference would be isotropic in the perpendicular binary square-determinant space, which is anisotropic over \(\mathbf F_7\). Therefore the five heavy directions are an orthonormal basis of the five-space. A permitted point has coordinates \(0,\pm1\) in that basis, whose number of nonzero entries must be \(1\bmod7\), hence exactly one. There is no sixth direction, and their total is at most twenty. This proves the claim on the retained physical family. Add back exactly the same already charged deletions, not a second cost.

### Actual 016/020 and 016/016 reverse cells

Fix signs for real orthogonal axes \(q,r\) of costs \(16,20\). Two different possible third axes with halves \(z,z'\) give corner extremes \(z\cdot z'\pm9\) attained on distinct nonantipodal 018s. Each must be integral, lie in \([-10,10]\), and avoid absolute nine. Thus \(z\cdot z'=\pm1\). The full third axes have square 36 and mutual products \(\pm4\). In the four-dimensional perpendicular complement of \(q,r\) the finite discriminant has nonsquare determinant class since \(16\cdot20\) is a nonsquare. Divide the form by 36 so the axes have norm one; this has no effect on four-dimensional determinant class. Different axes have different projective lines because their normalized finite absolute product is three, not one. The checker enumerates the 175 unit lines and proves the absolute-three graph has clique number at most four: root at a fixed unit line by Witt, and exhaust 39 coloring-bound nodes.

Similarly two *distinct* fixed 016 axes have square-determinant four-dimensional orthogonal complement. The two-corner extremes \(z\cdot z'\pm8\) now force \(z\cdot z'\in\{0,\pm2\}\). The third axes have squared norm 40 and after normalization their finite products have absolute values zero or three. There are 168 unit lines in this model. The corresponding clique bound is twelve, in 24 search nodes after rooting. The single assigned unordered 016 pair determines the cell, so there is no factor of two on its twelve completions; similarly the 016 and 020 axes have different types. This proves both reverse prices.

Independent cold replay of the standard-library companion exited 0 and reproduced the stated complete finite counts or exact coordinate identities.
