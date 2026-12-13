# No physical lift for the five-double list in the first marked model

Author: Zhang, Yongxian.

## Scope and input

Use precisely the assumptions of mxym/math 354151f. A hypothetical 118-cap in PG(6,3) has every projective four-space of size at most 19. Take its 46-point section H at infinity to be the first marked case (0,21201328,55) or use its eight transported presentations as in 92a692d. Write its other points as (x,1), x in F₃⁶, and let R have rows 000001, 000110, 012122, 101002. Assume both that the projected first and second moments vanish over F₃ and that the companions of each of the eight 19-cuts in H have width 43.

**The projection of the 72 exterior points cannot have exactly five doubled sites.** Thus under the *stronger* earlier assumptions used in ba2b483 and 92a692d for this first case (all 19-pencils of widths 46,43,43,43; exterior sum a and exterior second moment zero; companions of the 18-cuts in H nonzero on a all of width at most 43), at least six projected sites must be doubled, using the earlier exclusions of zero through four. This is not a new global upper bound.

The preceding coarse classification 354151f is a dependency. Its complete output full.log, SHA256 8e0845a682cbf836ab4829653f4cb31c58f5e75752e8c1948c413bcb87a6543c, is included unchanged. There are 72 lines starting with E, each listing the five doubles D and, after the slash, the fourteen omissions E (indices 0–80, base three with most significant trit first). All are processed, including every distinct E for a repeated D. This package tests physical lifts, not the production of that list.

## A necessary test

One may bring the pair (D,E) into the listed orientation: a common quotient translation lifts to a common affine translation in F₃⁶ since R is onto, and a common negation lifts to negating the six coordinates. Both preserve every direction at infinity projectively. The lift test uses only exact occupancies, prohibited differences and actual affine triples, so it need not assume preservation of additional signed moments.

For each pair take just the first layer h·Rx=r with h normalized, hR zero on exactly 16 points of H, having three double sites and three missing sites. Every pair has 24 such layers. The selected one must contain six points at its three doubled sites and one point at each of 21 others. Outside it are two doubled sites and 41 singles. All sites, in order, are recorded in the LAYER line.

The kernel of R is spanned by actual points a=010120 and b=122000 of H. Use the linear section S(y) with first two coordinates zero. Write a lift as S(y)+u₁a+u₂b. Every double is an unordered pair of shifts c±v; its difference must avoid H, leaving exactly v=(1,1) or (1,2) up to sign, as also checked by direct comparison of all 36 shift pairs. A single common kernel translation fixes the centre c of the first double at zero, preserving every site. The next two centres vary independently. Thus there are 2×18×18=648 seeds. No other fibre is separately translated.

A pair x,z in affine coordinates conflicts with infinity precisely when the projective direction x−z is in H. Three distinct affine points are collinear precisely when their vector sum is zero. We first test the six seed points for both conditions. For unassigned singles in the layer we maintain masks of the nine shifts, prohibiting differences to chosen points and the negatives of sums of two chosen points. The projected label of a forbidden third is −y−z. Its shift is likewise the negative sum of the two shifts, by linearity of S. For any further single we enumerate all choices still allowed; when one is fixed the two exclusions are updated for the remaining singles. Choosing a smallest domain only changes the traversal order.

For each occupied site outside the selected layer, independently remove choices conflicting in difference with a selected lift. A single needs a nonempty mask. Each doubled site needs some allowed pair wholly within its mask. The two outside pairs need not have the same direction. This is only a necessary test; no joint compatibility of different outside sites is assumed. Exhaustion of all branches proves impossibility. A surviving whole inner layer would instead print a witness and interrupt, as would exceeding the node budget.

## Receipts and control

Run with Python 3.10 or later, assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B lift.py > check0 && cmp check0 pilot.log
    python3 -B lift.py --rest > check1 && cmp check1 rest.log
    python3 -B direct.py > check2 && cmp check2 direct.log

Each PAIR line records the three pair indices, the six physical points, status, recursive calls and the counts of individual choices pruned by inside and outside tests. DOUBLE means a prohibited seed difference, LINE a seed triple, PRE an empty initial domain or missing required pair, ZERO an exhausted search. The two runs cover case 0 and cases 1–71 respectively. For 46,656 seeds the status totals are DOUBLE 35,792, LINE 0, PRE 6,711, ZERO 4,153; 19,448 recursive calls, 3,540 inner and 6,438 outside prunes, no OPEN.

The independent pilot direct.py enumerates actual six-tuples for h=0011, r=2. It generates the three seed pairs by raw combinations and compares every seed and final status to the recorded set without using pair indices. Its 18 surviving seed trees use a static variable order, no forward propagation or masks, and recompute outside supports from the chosen physical points. These trees take 181 nodes. Its concrete 13-point local prefix and two independent exterior pair witnesses are checked on all physical differences and triples (each pair separately with that prefix). This is a positive control, not a full lift.
