# A symmetric 99-station neighbour-domain test on the two-square chart

Zhang, Yongxian

**Scope.** 323 specified single-ended, partially known labelled graphs which
survived the preceding signed projection/row checks admit no completion to an
SRG(99,14,1,2) carrying their four indicated 226 and four indicated 121
fields. This does not exclude a whole double-edge key, an opposite orientation, two
active squares in general, or either remaining no-127 palette. Its use is a
necessary filter independent of the discovery programs.

At each station y write L_y,H_y for its mandatory/possible neighbour masks.
Both are symmetric, disjoint from the diagonal, and L_y is contained in H_y.
For a complete neighbour mask V at y, |V|=14 and L_y ⊆ V ⊆ H_y. A marked field
f of charge q satisfies (A f)(y)=-4 f(y)-2q. For h different from y,
the intersection |V ∩ N(h)| equals 2-1_{h∈V}; if N(h) is only bounded,
its intersection with L_h and H_h brackets this integer. These tests use each
physical vertex once and never assume that incompatible partial masks can be
realized at different stages.

A short certificate at y lists a necessary set S of masks V. To check it, independently
branch on a whole group in one of the above integer equalities, prescribing
its selected subset (or branch both ways on one entry when the group is
large). Negative terms are converted to complementary selection. For a mask
not in S, either a previous necessary list at y already ruled it out or a
previous list at some h admits no mask U with both y∈U iff h∈V and
|U∩V|=2-1_{h∈V}. If S is nonempty, its intersection is mandatory and its
union exhaustive at y; impose each fact symmetrically in the opposite row.
An empty list or inconsistent opposite assignment certifies exclusion. The
checker never prunes because of a node or solution cap. The fast discovery
pass treats any capped domain as unknown.

Files are gzip-compressed integer text, stored as split base64 ASCII files to permit direct repository transport; the verifier joins the numbered parts before decoding. In each board header the five numbers
after the board counter name the H39 key; the final four numbers distinguish
the two active sites and the two chosen neighbor rows. The next 99 lines give
L_y and H_y (each as high/low unsigned words); the four following lines each
give two signed fields by their positive and negative masks. The two files
contain respectively 247,33 and 43 distinct records for keys

    38896 10272413970 19487859300 79 15
    2328   36713076876 35606533284 1030 503
    38896 10272413970 19487859300 194 22

Snapshots correspond to signed side-zero boards, line masks before row
deductions. The verifier binds each implication sequence to its given board
and checks all 1,111 implications, the declared interval consistency and
distinct labels. It checks the concrete boards directly, without assuming a
full H39 catalogue or importing a floating-point solver.

    python3 -IB verify.py
