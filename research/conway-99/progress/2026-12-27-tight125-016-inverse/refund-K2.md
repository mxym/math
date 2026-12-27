# The double-opposition stock survives the Fano refund

Zhang, Yongxian

Under the same two no-230, +125 fourth-entry supports as all-K2.md, **each actual 125 receiving either rooted output from a K2 pair has B′(Y)≥3**, where B′ counts the distinct keys remaining after all established same-key Fano deletions from tight donors. Thus

    2K2 − 4C ≤ #{Y with B′(Y)≥3} ≤ Σ(B′−2).

Unlike the preceding unrefunded K1+2K2 inequality, this can be used in the retained-key ledger. Do not silently retain K1 here. The count of 2K2−4C distinct recipients follows from the edge-quartet inverses: a two-root field has a positive edge between its roots, hence both roots give the double-opposition class, and these are the only repetitions. The base bound Σ(B′−2)≥Δ cannot be added to the entire new quantity. If M_ah denotes the number of actual 125 sources of type (a,h), an immediate legitimate combined inequality is

    Σ(B′−2) ≥ Δ + max(0, 2K2−4C−M11−M21−M12−M22).

Indeed each K2 output contains the positive edge wt, so only h-positive sources in the listed classes might already be covered by the individual Δ surcharge; all h=0 receipts pay one above their own retained base two.

## Proof

The full-path refund theorem gives B′≥4 on h>0. Work only with h=0. A K2 receipt cannot have original B=2 by all-K2.md. If B≥3 and the field has no same-key Fano donor, B′=B already. For actual donors the complete canonical receiver census (371 physical tight source templates; 18,672 abstract recipient types) already provides an upper bound q on the number of distinct removable keys, using **all** allowed choices for each donor marking, with only necessary pairwise compatibility filtering. Hence only classes with B>2 and B−q≤2 need attention. Regeneration gives exactly 507: 499 have no positive edge (impossible here), 8 have one, none two. Every one of the eight has B=3, q=1. On them use the exact double-opposition rooted scan in all-K2.md, including all orientations of the positive edge. The stage counts are **19200 → 216 → 31651 → 422 → 0**. The final zero occurs already at the two-field signed wing-count test, before the complete wing enumeration. No realizability of the 507 abstract types is assumed.

Run `node verify-refunded-double.cjs` in the same directory as `verify-double.cjs`, with the whole progress tree present (or pass the progress-tree directory as the argument). It uses Node standard library only, regenerates all 371 source families serially, verifies both pinned Git blobs, independently computes the deletion upper bound on each qualifying class, and runs the complete physical scan on the eight remaining receiver representatives. The certified census definition, orientation, pairwise compatibility bound and the original all-371 donor coverage are those of the published all-tight-Fano refund. No post-refund statement about single-opposition payments follows until their own remaining cases are checked.