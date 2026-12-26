# Two-field support separation and a joint 121/024 price remove three endpoints of the seven-field layer

Zhang, Yongxian

Rank 38 on the fourth entry without genuine 125 (both supports). Denote by N, D, E, g, L24, b4 and k the actual quantities defined in 1e9f5fa383f18cfc6641d31db78ea02e006e4488 and the parity-cut proof c95f87f161ed4949d8da30169813ee506eb34d3f. At N=7 the E=0 and zero-illumination facts apply; k=7 means 016 real rank 37, and by 628610c16d35291227a70b88b42783dc541d797f the finite bucket excess e=0 and formerly allowed D=404 through 407. The following excludes the last three values; it does not exclude N=7 or D=404.

**Cut separation for two fields.** Each native true 123 Y in question has six positive sites of degree six within its support S and seventeen negatives of induced degree two, except the two ends of the unique negative-negative edge, of induced degree four. Every |δS| is 248. This follows by AY=−4Y−2*1. Compare two supports S,T and let h=|S minus T|=|T minus S|. If their ordinary product is t=2 or −5, the number of common support locations bearing opposite signs is (23−h−t)/2. Of these flips, at most four are exceptional in the field in which they are negative. Any other flip, positive in the first field and ordinary negative in the second, needs at least four neighbors in S minus T (its induced degrees drop from 6 to 2). The reverse flip needs at least four neighbors in T minus S.

For t=2 the integer h is odd; h≤5 would give at least eight flips and at least four ordinary flips. Where h≤5, two ordinary flips in the same direction would both see at least four of at most five sites, hence share at least three neighbors, impossible. At most two ordinary flips over both directions therefore cannot explain this case, proving h≥7. For t=−5 the integer h is even. The two positive shores each have only six sites, giving at most 12 flips, hence h≥4. At h=4 or 6 there are at least 11 flips, so at least seven ordinary ones. For each direction, on at most six sites there are at most three subsets of four neighbors having pairwise intersections ≤2: with six sites the complements of the four-subsets have size two and must be disjoint. The same follows on fewer sites by embedding into six. Therefore h≥8. Finally t=9 gives h=14 by the unit difference already explained in the N=8 cut proof. This exhausts the three possible angular values in the no125/H0 native class.

Thus 14≤|S△T|≤46. The expansion 11m(1−m/99) is increasing on this interval, giving cut size ≥134 (even, and the lower bound at 14 is 13090/99>132). Consequently |δS∪δT|≥(248+248+134)/2=315. For the −5 angle the same reasoning gives ≥322; at angle 9 it gives ≥359. The main inequality needs only 315.

**Joint original-coordinate payment, valid affinely on both supports.** On the whole same chart,

    g/2 - L24 >= -3920139/182 + (1804/91)(D-405) - (7255/182)(N-7) + (238/13)E.

The rational price checks all 221 coordinates against 33 positive and 59 signed multipliers. It does not independently bound L24 and g. As in c95f87f161ed4949d8da30169813ee506eb34d3f, with U distinct edges crossing at least one support of a native 123 perpendicular to the 016s, any double 121 edge in this union supplies an unoriented 024 companion not payable by a 016 sum/difference; its unique inverse root prevents duplication. There are ≥g/2−693 double edges. Consequently b4≤L24−g/2+1386−U, even when this improves the stand-alone shelf bound only in combination with the joint price.

At N=7, E=0, k=7, substitute U≥315, e=0 in the finite shell inequality Q≤448D+(60/43)D²+32b4 and Q≥(16D)²/37. Exact arithmetic contradicts D=405,406 and 407; D=404 is not eliminated by this particular two-field bound. The entire k=7 stratum now requires D=404. This is not an exclusion of lower k, nor the entire rank.

Reproduce as in 1e9f5fa383f18cfc6641d31db78ea02e006e4488:

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory nine-verify.py
