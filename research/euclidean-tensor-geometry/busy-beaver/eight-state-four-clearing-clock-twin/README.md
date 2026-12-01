# Slower-clock twin of the four-clearing eight-state blank halter

This is a separate corollary of [mxym’s four-clearing machine and proof](https://github.com/mxym/math/tree/96e4d6f92b67727c0320af8943bd4337d154704d/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter). It does not add another complete clearing. Both binary Turing machines use standard initial A on a blank two-way tape, and unique explicit H0=1RZ. In the physical standard labeling the twin is

```
0RD1RH_1LC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_1LA0RC_1RZ0LE
```

Swap A and C in every state row and destination to obtain the logical table, initial C:

```
1RC1RA_1LA0RG_0RD1RH_0LE0LD_0LF1LE_1RB1LF_1LC0RA_1RZ0LE
```

Start from the linked four-clearing machine (same notation). The logical B0 change 1RA→1LA and logical G0 change 0LD→1LC are the only differences. In standard labels the destinations read B0: 1RC→1LC and G0: 0LD→1LA. The latter logical trick is the existing champ_232 twin of champ_231, not a new original discovery: see [BB7 upstream, champ_231 and champ_232](https://github.com/jeff87654/busy-beaver/tree/main/BB7). No originality assertion for the elementary B0 detour either.

In both tables logical B can only be entered by F0=1RB. Therefore when B0 is about to run at x, the cell x−1 is 1. The new instruction writes 1 at x and moves left into A. A1=1RA at x−1 and then at x recover the very same A at x+1 and the same whole tape as the original B0, after three rather than one tick. Likewise G is only entered by B1=0RG, so x−1 is 0 at any G0 read. The new G0 writes 1 and takes state C left onto that zero; C0=0RD returns D to the 1, D1=0LD restores the zero and leaves D at x−1, precisely the original endpoint after three rather than one tick. These two added paths never invoke B0 or G0. All other instructions are unchanged. An induction over every tick of the proven finite original run gives the identical entire configuration subsequence, including the terminal tape after H0. Let M_B and M_G be the numbers of corresponding original logical instructions over the standard blank-to-halt trajectory. Then the exact twin runtime is T+2(M_B+M_G). Among the first 211 original ticks alone, M_B=3 and M_G=7; the twin reaches the identical E(-9) with identical tape at tick 231. Hence the full runtime exceeds the original by at least 20 ticks already in that short prefix; the included 50,000-step comparison improves this explicit difference to at least 424 ticks. The final population is exactly equal; four complete large ranks and the previous J4 lower bound are inherited, not strengthened in growth order. No comparison beyond this specific pair is claimed here except inheritance of the original verified comparator.

Independently recounted the two trigger slots in the 211-step starting prefix and simulated each physical update in the twin through tick 231; finite-support tapes, control state and head position agreed. The all-time equality and strict inequality are proved by the local identities above, not by this short simulation.

Run `python3 verify.py` (no dependencies). In addition to the startup count, it checks both local identities on all seven-cell windows satisfying the marker condition and compares 50,000 successive full standard configurations to their twin endpoints. [Machine](machine.txt) · [expected output](verification-output.txt).
