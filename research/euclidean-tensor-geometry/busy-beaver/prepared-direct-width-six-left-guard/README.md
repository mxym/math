# A prepared width-six call with a stationary left stop guard

This is a **prepared-input result, not a standard all-zero halter or a Busy Beaver bound**. One eight-state, two-symbol table directly opens a width-four child from width six without a supplied right control word. A fixed mark to the left can force the same table to stop after a prescribed number of complete width-four batches, retaining the computed bank. The unchanged table's all-zero starts are proved to enter sweeps rather than this interface.

The table is listed by row A–H, with the instruction for 0 preceding the instruction for 1:

```text
0LB1LA_1LH1LH_0LF1LA_0RG0LE_1LC1RH_0LE1RH_0RD0RD_1RD1RZ
```

Here a positive width-`p` entry is D on 1 at `h`, with `p` zeroes followed to the left by a dense bank of `m` ones. Its lower endpoint is `x = h-p-m`. The left working region must be blank except for the specified guard, if one is used. The right tail is arbitrary unless a second program bit is explicitly used.

## Width two, width four, and the direct width-six call

An ordinary three-step staple D1, E1, H0 on a positive cell with a marked left neighbor restores the positive and advances D one cell. At width two, D1, E0, C0, F1, H0 first fill the gap at `h-2,h-1` and enter D at the second mark. One staple, then D0 and G0 or G1, advances D to `h+2`. The bank is now `m+2`; both second bits work and the ten steps never read beyond that second bit.

At width four, D1, E0, C0, F0, E0, C1 stamp `h-1,h-4` and send A left into the original bank. A1 scans the remaining `m-1` marks. A0, B0, H0 put two fresh marks at `x-2,x-3`; a staple and D0, G1 clear the old lowest mark and reach D at `x+1`. This took `m+13` steps and made a width-two input of mass 2. The original `m-1` marks from `x+1` through `h-5` and the mark at `h-4` supply `m` consecutive positive bits:

- If `m` is odd, there are `(m+1)/2` width-two calls, the last with a zero second bit. A last D0, G1 removes the mark at `h-1`. After `6m+20` steps the table returns D on zero at `h` with `m+3` marks ending at `h-5`. There are no scratch marks.
- If `m` is even, there are `m/2` ordinary width-two calls. The last D0, G0 reaches the positive at `h-1`. After `6m+15` steps this is another width-four entry, with bank `m+2` and lower boundary `x-3`. No cell farther left than `x-3` or right of `h` has been read.

At width six with mass `M`, D1, E0, C0, F0, E0, C0, F0, E1, H0 produce two right stamps and extend the original bank into `h-6`. The pairs D0/G1 and D0/G0 clear the redundant stamp and cross the remaining blank pair. After **13 steps** D is on the positive at `h-1`, with a real width-four bank of `M+1`, the same lower endpoint, and an untouched right tail. No right-side program is needed. For even `M`, this child is odd and returns without stopping in a total of `6M+39` steps with `M+4` marks ending at `h-6).

## Keeping a static left mark for true stopping

For a width-six input of odd mass `M`, put `m=M+1`, `x=h-6-M`. Place a single guard mark at `g=x-3s`, for an integer `s≥1`; the intervening exterior is zero. Data strictly left of `g` and right of `h` may be arbitrary.

The width-six opening now reaches an even width-four child. In each complete even batch the leftmost visit is the allocation at its own `x-3`; the lower endpoint drops by exactly three between batches. Thus the first `s-1` batches finish while the guard is still untouched. In batch `s`, H sees the guard's 1 and takes H1 to Z. The old computed bank remains whole. Alongside it remain the two new right stamps, the allocation mark just to the right of the guard, and the guard itself. The terminal head is at `g+1`; the clock and complete count of active ones (not including untouched exterior data) are:

```text
clock = 13 + sum(6*(m+2i)+15 for i=0,...,s-2) + m+2*(s-1)+8
ones  = m+2s+2
```

For `s≥2` an actual complete width-four child runs before the final guard is read. For example `M=1,s=2` gives 52 steps and 8 terminal ones with no other marks on the input. The guard is not a claim about what the blank machine can produce.

## Standard blank starts

A, B, D, G and H reach a right-blank D/G state after respectively 6, 5, 0, 0 and 1 moves. Then D0/G0 advance right forever without writing. C, E and F reach E over a left-blank half-line after 2, 0 and 1 moves. The E0/C0/F0 cycle leaves one mark every three cells and advances left by three forever. These are exact recurrences, not timeouts. Thus none of the blank starts produces the prepared input or halts.

Run `python3 verify.py`: 444 translated replays at each of widths two, four and six, 693 complete guard stops, and literal checks of all blank prefixes and the two sweep recurrences. The direct bank handoff is different from the previously prepared [right-word compiler](../prepared-width-six-clean-return/). The two tables are not being spliced.
