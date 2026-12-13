# A marked-bank overlap certificate on an intact twenty-cut

Author: Zhang, Yongxian.

Let K be a twenty-point projective four-space section in PG(6,3). Assume there are two 44-point hyperplane sections B and C through K each containing a nine-solid, each satisfying the marked local input: in that hyperplane all solids of size at least nine have size exactly nine and every four-space through one has size at most eighteen. Suppose a third hyperplane through K has width at least 46, and is internally free of solids of size at least nine. The fourth hyperplane plays no role.

We use the single-bank rows and charts from marked20 at mxym/math commit 3b966dfee3d2ba11f89e8e6c4340caffe1572c76. No width-43 bank, or even an arbitrary marked 44-point bank, is asserted to lie in a signed parent.

## Coordinate compatibility before the search

For an actual marked hyperplane, take its complete pair consisting of its 20-point section and 24 affine labels in a fixed frame. Choose **one** explicit invertible identification of the section with the twenty directions of a Hill chart. As in marked20, the model fingerprint only guides the choice; each map must pass all direct checks on the vectors. Let W be the transported exterior 24-set. For its chart with affine 36-list A define

    p(W) = max_{σ=±1, t∈F₃⁵} |W ∩ (σA+t)|.

This overlap does not depend on the chosen chart identification. Indeed start from any complete parent σA+t in these coordinates and adjoin all twenty points of K. This is a projective image of the full Hill 56-cap: the transverse basis vector can absorb a sign and an arbitrary translation. The code checks the cap directly, and evaluates cuts by all unordered pairs of distinct normalized forms in dimension six. Their common kernels run over all solids, possibly with repetition, and sizes are at most eight. Thus this **auxiliary 56-set** is internally free of nine-solids, independently of whether its union with anything else is a cap.

Transfer these 56 points to the other coordinate system on K, extending the linear map by a transverse lift. The commoncut intact classifiers (mxym/math add49445486c2b428dcb3683525174fd72d747e7, component SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9) apply **in that fixed chart**. They use a 43-point threshold in Delta and a 44-point threshold in Gamma. Their single-exchange argument covers the entire auxiliary 56-set. Its 36 exterior labels must therefore coincide with a signed translate of the new chart's 36-list. The common overlap with the actual 24 points was transported intact. Reversing the roles of the charts proves equality of the two maxima. This argument also covers different choices of transverse lift and projective representative. It does not require the two marked hyperplanes to start in identical coordinates.

For the transported W let m(W) be the least, over the two signs σ, all 243 translations t, and both sum/difference choices, of the maximum matching size on two copies of A with edge (i,j) when

    A_i ± A_j ∈ σW + t.

Only a lower bound on m in the one chosen identification is required.

## Why a one-row inequality suffices

Name the two marked members B and C so p(B)≤p(C), using the well-defined maxima. Use the one chart chosen for B. The no-nine bank contributes at least 26 labels from a signed parent, by the intact classifier. In C **retain only** the p(C) actual labels of a maximizing parent. That parent is a signed translate in B's same chart by the preceding argument; the remaining actual points of C impose no condition in this relaxation.

Choose independent transverse lifts for the no-nine bank and C that absorb the signs and translations of their two parents. In the resulting coordinates B is on their sum or difference ray, with exactly one common sign and one common displacement applied to its 24 labels. Its edges in that layout must all be hit by deletions from the two copies of A. This uses all ordered (i,j), including i=j: the lifted points are on distinct rays. The number of available deletions is at most

    (36−26)+(36−p(C)) = 46−p(C) ≤ 46−p(B).

Consequently it suffices to check m(W)+p(W)>46 in every actual marked row with K. There is **no** requirement that the same shift be used to maximize p(B) and minimize m(B); the proof only uses a valid lower bound on every matching and an overlap in the other member.
