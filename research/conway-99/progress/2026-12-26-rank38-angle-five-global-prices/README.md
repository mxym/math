# Global inventories after the exclusion of angle five

Zhang, Yongxian

Use genuine, unoriented 016, 018 and 026 lines. Let D,n,T be their respective counts; B is the actual 337 count in its distinguished orientation, H its subcount having a marked bad cap, and M=B+T. These are graph-level counts, not counts of feasible numerical solutions.

The [angle-five exclusion](../2026-12-26-unrestricted-zero-edge-angular-five) sets b5=0 even in the presence of any other marking. Orient all true 016s from any one projective norm-two residue class to the same residue. A pair in this class now has ordinary product **+2 only**: the other possibility −5 has been excluded (absolute values 7/8 were excluded earlier). Its difference is an original native 028. Different pairs do not reuse this difference by the [true-016 Sidon theorem](../2026-12-24-all-016-sidon). Therefore the projective diagonal correction for all four exact positive kernels in the [previous atlas certificate](https://github.com/mxym/math/commit/16a940c69149ab911a0376faf53fe01c64676b96) is at most the number C028/2 of genuine-or-not native norm-28 lines. It does not include any signed-unit or raw 339 correction. We keep the full unmarked domains: 526 physical histograms in general, 514 when n=0, and 525 when T=0.

The exact 221-coordinate certificates give:
| Scope | Necessary inequalities |
| --- | --- |
| Entire rank 38 | M+32n≥58196; M+100n≥58318; M+400n≥58732; M+1400n≥59034. Also B+2T+31n≥69004 and 11B+H+60T+280n≥745473. |
| No genuine 018 | M≥62051; B+2T≥76801; 11B+H+60T≥844801. |
| No genuine 026 | B+45n≥69094; B+125n≥69608; B+400n≥70320; B+1600n≥70578. |

In particular n=0 formerly required M≥60375, so 1,676 additional integer M values are excluded; when n=T=0 the new necessary bound is B≥76801. These are neither upper bounds nor contradictions.

There is also a direct **rank-42** consequence not using the rank-38 certificates. In the [anisotropic plane for rank 42](../../unpublished-neighbor-sieve/norm16-packing.md), choose coordinates with form diag(2,2). The four unoriented norm-two residue directions have representatives (1,0),(0,1),(2,2),(2,−2) in F7². Choose one consistent orientation per direction. Within one direction the real Gram matrix for m fields is 14I+2J and hence has full rank m. In each of the pairs of *distinct* orthogonal residue directions ((1,0),(0,1)) and ((2,2),(2,−2)), all real products are 0: the only alternatives in residue 0 would have absolute value at least seven; seven is forbidden and larger multiples are impossible. Therefore the fields in each pair of buckets are linearly independent over the reals. Their number is at most the multiplicity 44 of the eigenvalue −4, and thus initially D≤88. In fact **D≤86**. If a pair of buckets with sizes m,n has m+n=44, their fields span the whole real −4 eigenspace. Its orthogonal projector is (3I−A+J/9)/7, with diagonal 4/9. At a vertex let s,t be the absolute values of the signed coordinate sums in the two buckets and h the number of fields nonzero there. The inverse of 14I+2J on a bucket of size m is (I−J/(m+7))/14. Matching the projector diagonal gives h=56/9+s²/(m+7)+t²/(n+7), with s+t≤h≤44 and h≡s+t (mod 2). The exact 23-size enumeration in rank42.py leaves only (m,n)=(15,29), up to order, and then s=0 at every vertex. But the sum of those 15 fields has squared norm 15(14+2·15)=660. So neither orthogonal pair can exceed 43. This does not assume a restricted marking palette or prove that the bound is attained.

To replay the 13 rational certificates, use the same four inputs as in the previous atlas certificate:

    python3 -IBu verify.py ATLAS_DIRECTORY BASE_PY SOURCE_TAR_GZ ATLAS_PYTHON

Every equality and nonnegative inequality combination is multiplied in the original 221 coordinates, using rational arithmetic. The checker enumerates the 8,428 projective sphere and its partition counts and reconstructs each actual physical domain, without an optimizer.
