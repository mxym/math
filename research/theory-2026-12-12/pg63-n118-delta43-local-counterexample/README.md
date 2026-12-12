# A 43-point Delta section for which the no-nine condition matters

Author: Zhang, Yongxian.

**Local counterexample only.** In PG(5,3) there is a 43-point cap H with a fixed intact 20-point Delta cut K and with these properties:

1. No projective 3-space (solid) has ten points. Exactly six solids have nine.
2. No 4-space of size at least nineteen contains a nine-point solid. In fact, for each of the six nine-solids its four containing 4-spaces have sizes 18,18,17,17.
3. The 23 exterior labels over K are **not** contained in any signed translate of the specified 36-label Hill parent A. Of the 486 sign/translation choices the largest overlap is 22.

This is **not** an example of 118 points in PG(6,3). No extension of the displayed 43 points is asserted. In particular the example makes no claim about larger hyperplanes in a putative ambient lift. It does not contradict the existing threshold classifier with no nine-point solids. It shows why the *local* absence of large marked 4-spaces is not a valid replacement for the no-nine condition in that classifier, in the fixed coordinates under discussion.

## Coordinates and verification

The 43 six-tuples in delta-witness.json represent projective points by their first nonzero entry equal to one. Coordinates are in F₃. The cut is last coordinate zero. The model is the set of 56 projective points supported on one of 123,124,245,345,135,146,156,236,256,346, or on all coordinates with an even number of 1 entries. Its 20 points with last coordinate zero give K. Scale each other point to last coordinate one and then drop this coordinate, obtaining A. Do the same for the exterior points of H, obtaining Z.

Run the following with CPython 3.10+ and assertions:

    sha256sum -c SHA256SUMS
    python3 -B -S -u check.py

For every pair of points the two other points of its projective line are obtained by the normalized sum and difference. All 364 projective hyperplane normals in six dimensions give the 4-spaces of H. Every solid occurs as an intersection of two such distinct 4-spaces; a solid containing nine points is uniquely determined by them, since they cannot fit in a plane (a plane through a cap point has only four lines on that point). For each such intersection the code records the point indices and all hyperplanes containing it. The signed overlap is checked for every t∈F₃⁵ and both ε=±1 by directly forming t+εA. No symmetry pruning, search receipt, construction history or external table is needed.

The short example was found at first-stripe index 53 of the old 11,165-member Delta list, with stripe labels 0,1,3,4,9,11,14,23. This index only records provenance. The original coordinates by themselves are the certificate.
