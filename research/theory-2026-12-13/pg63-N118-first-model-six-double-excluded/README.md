# Six doubled sites cannot lift in the first marked model

Author: Zhang, Yongxian.

## Conclusion

Assume the hypotheses of mxym/math 4d5446ff6f6871970a3d6f380334201a91a547c9. A hypothetical 118-cap in PG(6,3) has every four-space of size at most 19. Its 46-point section H at infinity has the specified marked form (0,21201328,55) or a verified transport of it. For the 72 other points (x,1), apply the projection R with rows 000001, 000110, 012122, 101002 and kernel spanned by a=010120, b=122000. The first and second moments of Rx vanish over F₃, and the eight 19-cuts of H each have their three companions of size 43.

**Exactly six doubled sites in this projection are impossible.** Under the stronger earlier hypotheses for this first case (all 19-pencils of widths 46,43,43,43; exterior sum a and exterior second moment zero; companions of 18-cuts in H nonzero on a all of width at most 43), the exclusions through d=5 in 035e99a and its antecedents now imply **at least seven doubles**. No global bound is changed here.

The preceding coarse list is required. Its full.log is included without modification, SHA256 756c1112a7d6116a0ded1df9014762cbe5a6c322d12a86ef97f75d347b14be24. That classification gives 16,220 pairs with six double sites D and fifteen omissions E, before re-expanding the orientations. Each E line contains the six D labels then a slash and the fifteen E labels. Labels 0–80 encode four trits in lexicographic order.

Read METHODS.md for the symmetry proof, branch rules, pilot and direct control. The full native check intentionally uses only affine cap constraints after the coarse list. In particular it needs no further width or moment pruning.

## Full results

Each ROW line of physical.log records the zero-based line index (among E lines), cumulative number of expanded records, then the totals for that row: attempted site choices, branches stopped for a residual double, branches stopped for a residual single, and recursive nodes with all six doubles selected. All sixteen orientations must complete before the line can be written. TEST lines record a new maximum depth, with label:code entries from a real prefix. No unresolved branch, completed 66-site assignment, or budget overrun is accepted.

* 16,220 input pairs, 259,520 expanded records. These are coverage counts, not counts of inequivalent configurations.
* 177,847,626 attempted choices. Of these, 6,413,229 led immediately to an unavailable double and 134,794,708 to an unavailable single. All other attempts led to recursive calls.
* 265,657 nodes with all six doubles assigned, all remaining singles individually supported. All branches fail by depth 13 (in sites). No complete assignment.

## Verification

Use Python 3.10+ with assertions enabled and g++ with C++17 support. From the extracted directory:

    sha256sum -c SHA256SUMS
    python3 -B verify.py --full

Omitting --full still checks all row totals and every saved positive prefix directly in physical coordinates, rederives the physical maps, reruns direct.py and the three pilot searches, and matches the output in verified.log. It does not replay the large search. The full option additionally regenerates physical.log and compares every byte. The native input has SHA256 b5e81abd37e154ba1e0e5b4b53a33caf1fa9436797f5199ace6529ed96798581. The original full run used argv 1 1 16220 120 (stride, mode, input count, CPU time guard in seconds); the replay permits twice that time. It is an error to reach the guard. There is also a per-record guard of twenty million attempted choices.

To inspect any one retained row use, for example:

    python3 -B verify.py --row 614 > details && cmp details row614.log

This takes the unchanged physical recurrence from native.cpp followed by the alternative outer loop detail.inc. It shows the actual D and E labels and counts for each of the sixteen maps and checks the sum against physical.log.
