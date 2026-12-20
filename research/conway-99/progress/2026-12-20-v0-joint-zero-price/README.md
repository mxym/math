# Joint local accounting for uncovered support and zero cells: the V-free 1641 branch fails

Research progress, 2026-12-20. Zhang, Yongxian.

The [live-diagonal evidence ledger](../2026-12-20-live-diagonal-prices/README.md) uses U (uncovered squares), V (doubly-covered nongrid squares), Z0 (all root zero-flip axial cells), E (U corners whose unsigned axis pair meets every U corner's axis pair at that root), and h_cov. In the V=0 specialization write r=u_x>0 at a support root, y the support size and σ=U−y. Then r is even, r≥4 and s_x=r/4−1≥0 sums to σ. This proof does not assume small σ, flatness, or any graph automorphism.

**Count sides for a sharper zero-cell budget.** One zero-flip cell has four U corners each paired on two sides. A single-flip cell has two U corners each paired on one side. The total paired flags over the graph is 4U+4Z0. On a physical edge e with d U faces, at each end the paired U faces on e form a matching on these d occurrences: the mate of the other neighbour of a face is unique and so is the quadrangle through its two prescribed incident sides. Each end contributes at most 2⌊d/2⌋ flags. At d=2 only one of the two ends can pair, since the same two U faces paired at both would give a covering prism. Relative to the baseline d (summing to 4U), set
    φ(0)=φ(2)=0,  φ(1)=−1,  φ(d)=d−2(d mod 2) (d≥3).
This bounds the excess at e from above, including underfilled even cases. For F_x=Σ_{physical edges incident at x}φ(d_e) one has
    8Z0≤Σ_x F_x.
Outside the U support F_x=0.

**Charge the local marking surplus jointly.** Put E_x for the number of qualifying corners at x and Δ_x=E_x+r−8. In particular ΣΔ_x=E+4U−8y=E−4U+8σ over support points. The key local inequality is
    19F_x−28Δ_x ≤ 152s_x.
For r≥14 use F_x≤2r, Δ_x≥r−8 and so 19F_x−28Δ_x≤10r+224≤38(r−4)=152s_x. Exhaust the remaining r=4,6,8,10,12 on the seven unsigned triangle axes. Explicitly choose z distinct zero cells and o distinct single-flip cells, all different, with 4z+2o=r. Each single-flip chooses its reversed axis, the other being preserved. Its two unmatched U faces are on one sign of the preserved axis and opposite signs of the reversed axis. At an axis with Z incident zero cells, H reversals and P preservations, put w=2Z+H; the two counts are w+2j and w+2(P−j), 0≤j≤P. If w=1,P=0 reject since these two unit sides violate the odd-line thin-cut lemma. Otherwise maximize the sum of the two φ values over j. Independent maximization across axes is at least the actual sum (and no missing compatibility can invalidate an upper bound). For each selected cell its two/four corners are E-marked if and only if its unsigned pair meets *every* selected pair, since there are no V cells. Run `python3 local_price.py`. The attached script quotients unlabeled support sets only by axis relabeling (the adjacent transpositions generate S7), then checks every designation of zeros and every orientation of the one-flip cells. An independent brute-force labeled enumeration gives the same rows. Exact largest F_x at each E_x:
    r=4: 4:0
    r=6: 2:0, 6:4
    r=8: 0:8, 2:4, 4:8, 8:8
    r=10: 0:10, 2:14, 4:12, 6:14, 10:14
    r=12: 0:18, 2:20, 4:24, 6:20, 8:12, 12:24.
Therefore the maxima of 19F_x−28Δ_x are 0,0,152,154,232 (compare 0,76,152,228,304). The high F=24 at r=12 is not given away independently from its simultaneous E_x≥4.

**Consequence.** Combining the two inequalities yields
    152 Z0 −28(E−4U+8σ) ≤152σ.
The global ledger at V=0 requires h_cov+2U+[9E+19 max(0,E−8Z0)]/56≤B, B=9(2n−2772−8g). Its bracket is always at least 28E−152Z0, even if E−8Z0≤0. Hence a necessary condition is
    h_cov+4U−4σ−19σ/7 ≤ B.
This acts like an effective Z budget equal to σ after accounting for surplus marks; it is **not** a proof that the actual Z0≤σ. The previous separate bound Z0≤floor(3σ/2) also follows immediately by ignoring the E subsidy, using F_x≤2r≤12s_x at r≥12 and the small table at r≤10.

Apply this inequality at n=1641 only within the V=0 case. The [overload exclusion at small slack](../2026-12-20-v0-low-defect-no-overload.md) and the [flat endpoint exclusion](../2026-12-20-live-diagonal-prices/README.md) allow us to restrict to σ≥3. Exhaust g from 49 to 60 (U≥0 and B−2U≥0); in particular g=60 means U=102 and is tested. Run `python3 endpoint.py`. The previous root ledger, using the separate floor(3σ/2) improvement, leaves ten necessary rows, all at g=59 with U=93,B=342 (not ten graphs). Ordered as σ,h_cov_lower = (11,56),(12,66),(12,64),(12,65),(12,61),(12,59),(12,54),(13,73),(13,68),(14,82), the sevenfold margins of the new necessary left side above B are 85,108,94,101,73,59,24,110,75,126, all positive. Thus V=0 is excluded at the current endpoint 1641: any hypothetical graph at this endpoint requires at least one doubly covered nongrid square. V>0 branches are not excluded here and no new n3 bound is claimed.
