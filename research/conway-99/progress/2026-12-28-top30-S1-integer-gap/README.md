# The remaining top-plane profile (1,0,24) is impossible

Zhang, Yongxian.

Assume rank 38 and the fourth branch with genuine 125 and 230, regardless of the presence of 228. Write S=C123−99, E=693a770 and Z=C339−231−22C222−S−E. The [preceding top-plane integer-cuts proof](https://github.com/mxym/math/commit/91c0e8e6cee1fb8026f0abd2bae99151a03ac896) on the same support, using the rank-38 double-121 edge grid-degree theorem, shows that (S,E,Z)=(1,0,24) requires W−F=344. Here W=C028/2−6S+E counts native unit 028 axes, and F=G014/2 counts Fano axes. We impose just these four equalities for the first two price pairs.

Let L20 count the **unoriented** real neutral cost-20 axes (all are unit), G333 count the **positive-charge** cost-33 fields (all are nonpositive unit fields), and A count actual positive-charge genuine125 fields. They are separate integer counts. The original-coordinate certificates give 5543 < L20 < 5545 and 4 < G333 < 6. Thus L20=5544, G333=5. Adding just those two equalities gives 18155 < A < 18156, a contradiction. For scale, the last two rational bounds are approximately 18155.19652 and 18155.71027, but no decimal enters the check.

No condition on the Fano count, the total double-rooted/centered 121 edges, or the orientation of 228 has been added. Together with the preceding proof, (2,2,16) is now the sole profile still possible when 6S+E+Z=30; this does not eliminate the fourth branch.

Run `python -IB verify.py` using the adjacent earlier repository proof packets. All six nonnegative/signed price combinations are replayed on 221 rational coordinates; respectively the supports have sizes 80+56, 80+56, 76+60, 78+58, 82+54, and 78+58. The loader from the no-230 packet is used only for its general original-coordinate reconstruction, never its no-230 assumption.
