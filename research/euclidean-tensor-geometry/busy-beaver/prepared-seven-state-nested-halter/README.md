# A seven-state prepared nested halter

This is a **prepared-tape result**, not a Busy Beaver bound. A deterministic seven-state, two-symbol machine executes a width-two subcall, returns to the enclosing call, and then truly halts. The eighth state can be assigned arbitrarily without affecting this prepared computation. On the standard all-zero tape, all seven active start states sweep forever.

## Machine and theorem

Write an instruction as (bit, direction, next state); an instruction ending in Z writes and moves before halting. The active states are A, B, C, E, F, G, H. There is no D row and no instruction targets D.

| State | Reads 0 | Reads 1 |
|---|---|---|
| A | `0RE` | `1LA` |
| B | `0RF` | `0LF` |
| C | `0LC` | `1LA` |
| E | `1LC` | `1RH` |
| F | `0LH` | `1RZ` |
| G | `0RG` | `0LE` |
| H | `1RG` | `1LB` |

Let (p≥4) be even. Start in H at coordinate 0, on a two-sided tape whose only marks in ([-5,p+1]) are at (-4) and (p+1). The computation halts in exactly (6p+31) transitions with head at (-3) and marks inside the region at (-4,-1,0,p-2). All exterior cells are untouched. The statement translates with the input head.

At a positive G, *width* counts the zeros between the head and its nearest left mark, and the *bank* is the consecutive block ending at that mark. The exact checkpoints on the input without exterior marks are:

| Tick | State / read | Head | All 1s |
|---:|---|---:|---|
| (0) | H0 | (0) | (-4,p+1) |
| (p+1) | G1 | (p+1) | (-4,0,p+1) |
| (3p+4) | G1 | (p) | (-4,0,1,p) |
| (4p+13) | G1 | (1) | (-4,-2,1,p-1) |
| (4p+23) | G0 | (1) | (-4,-2,-1,0,p-1) |
| (5p+21) | G1 | (p-1) | (-4,-2,-1,0,p-1) |
| (6p+29) | B0 | (-5) | (-4,-1,0,p-2) |
| (6p+30) | F1 | (-4) | (-4,-1,0,p-2) |
| (6p+31) | Z | (-3) | (-4,-1,0,p-2) |

Thus the width-two child returns at the same head with a bank enlarged by two, and the enclosing width-((p-2)) call returns cleanly before the halt. At (p=6) this is a width-six entrance, width-four call, width-two child, width-four return, and true halt in **67 transitions with four ones** on the prepared tape.

## Proof of the checkpoints

1. H0 stamps the bank at 0, and a rightward G0 scan reaches the ticket (p+1) after (p+1) transitions. G1 clears that ticket and E0 stamps (p). The left C0 scan reaches C1 at 0 after (p+1) further transitions. The four steps C1, A0, E1, H0 add the mark at 1 and return G to 2. Exactly (p-2) more G0 steps reach the new ticket (p), for a stage length of (2p+3).
2. The next positive G clears (p) and stamps (p-1). The left scan reaches C1 at 1 after (p-1) transitions. The ten-step sequence C1, A1, A0, E1, H1, B1, F0, H0, G0, G0 clears 0, makes the bank at (-2), and reaches the positive child at 1. Its ten-step sequence G1, E0, C0, C1, A0, E1, H0, G1, E1, H0 removes the child ticket and keeps both added marks at (-1,0), returning at 1 reading 0. The next (p-2) zero moves reach the enclosing ticket (p-1), with the older guard and the entire bank ([-2,0]) intact.
3. The final positive G stamps (p-2); the left scan reaches C1 at 0 after (p-1) transitions. C1, A1, A1, A0, E1, H1, B1, F0, H1, B0, F1 are the last eleven transitions. The first H1 sees a mark to its left and therefore uses B1, whereas H1 on the old guard sees a blank to its left. That B0 steps right to F1 on the guard, so the earlier calls never reach the halt instruction. All cells read in these paths are within ([-5,p+1]).

On a completely blank tape, A and E enter the C0 left sweep; C already performs it. B, F, and H enter the rightward G0 sweep and G already performs it. Any mark made on approach is behind the outward head, so these are infinite sweeps and not sampled timeouts.

This is a state-budget reduction and different termination interface from the [eight-state, 90-step four-marker fixture](https://github.com/mxym/math/tree/2e9c11befead0cb4a9f2ed90828039802b3bac7d/research/euclidean-tensor-geometry/busy-beaver/prepared-width-six-typed-halt). Neither prepared computation is a standard blank-tape result. Run `python3 verify.py` for the exact replay and checks.
