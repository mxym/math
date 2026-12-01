# A framed unary-to-rank splice for the BB(8) search

**Research lemma by mxym. Not a standard Busy Beaver lower bound.** A finite right-hand ticket contains the instruction `0101100`. In one seven-active-state table its first three bits let the machine erase an entire unary operand into index slots. The last four bits supply one genuine nonzero digit at the new high index. What follows the ticket is an *arbitrary protected two-symbol stream*: converting to the high rank does not move the suffix or borrow space from it. This supplies an interface for a prospective finite program, not a blank initializer, a returning interpreter or a halting construction.

```text
1RC1RA_1RA0RG_0RD1RG_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ1RH
```

The A–G actions only target A–G; H is available for future design but unreachable as printed. C1=`1RG` is the only change to the 13 preserved A–G engine actions. This is **not** the [seven-state queue generator](../bb8-seven-active-state-queue-generator): its C1 was `1RE`. One may not mix those two programs' blank and warm proofs.

## Native splice and exact cost

For all natural b≥j≥0 and every binary suffix T, consider the following tape with zeros to the far left. A bracket denotes the head looking to the right, not a tape symbol:

```text
0^∞ 1^(2b+1) 0 [A>] 1^(2j) 010 11 00 T
                        ↓  4j + 2b + 7 single-cell steps
0^∞ [E>0] 1^(2b+1) 0^(2j+4) 11 00 T
```

The old coordinates of `11 00 T` are exactly preserved; none of these cells is read during the splice. There is also a contiguous-band entry, requiring **no prewritten zero splitting the two operands**:

```text
0^∞ 1^(2b) [C>] 1^(2j+2) 010 11 00 T
```

Its first two actions C1=`1RG`, G1=`0RA` create the single separator and give the A form exactly, adding two ticks. Thus C simply has to be positioned inside one run with the right ticket following it, rather than inside a physically supplied pair of counters.

**Proof.** Write p=2b+1, m=2j and locate the initial A head at 0; the left separator is at −1. A1 scans m ones right. A0 writes 1 at m, then C1 writes 1 at m+1, and G0 reads the zero at m+2, moves left and enters D. D1 now erases precisely the m+2 consecutive ones, finishing on the separator −1. D0 moves left into E on the last bit of the retained p-run. E1 scans that entire run to the left and stops on the blank just before it. The m erased operand cells, two erased bridge cells, the untouched G0 cell and the separator are m+4 consecutive zeros. Counting gives m+3+(m+2)+1+p=2m+p+6 ordinary steps. No case distinction at j=0 is needed.

## Why this is a diagonal call rather than just a long row of blanks

Use `KWith(T,ds,a,b)` in the upstream [CoreRules](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean) notation: E scans an initial zero followed by `1^(2b+1) 00 1^(2a) 00`, then one `1^(2d) 00` for each digit d, then T. Therefore the exact native endpoint above is

```text
KWith(T, [0]^j ++ [1], 0, b).
```

The retained 13 actions implement the shared arbitrary-tail clearing lemma `CDP T j` (specialize its unit v=1 and empty list suffix). The standard transfer of this lemma, [including its six finite primitives](https://github.com/mxym/math/tree/f6ffff025f6420bf1763bc7df2f70615dea96aed/research/euclidean-tensor-geometry/busy-beaver/bb8-blank-mod81-odometer), applies until its output: the elementary sweeps and primitive windows execute none of C1, H0, H1. This gives an actual native computation to

```text
KWith(T, [0]^(j+1), 0, U_j(b)).
```

Equivalently, the final right tape after its head is `1^(2U_j(b)+1) 0^(2j+6) T`. By [U_lower](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean), `U_j(b) ≥ 3 ↑^j (b+3−j)`; for j positive and b≥j this is at least `3 ↑^j 3`. One such call from an assigned input does not prove any blank-tape bound. A second call needs the contiguous C band (or the separated A entry) to be physically reconstructed, a subsequent ticket, a genuine cold start and a real stop on exhaustion. In particular, the clearing output's gap of length 2j+6 is not the one-zero A-entry delimiter.

Run `python3 verify.py`. The checker reads the literal machine, validates each of the arbitrary-length run traversals as a legal self-loop, counts the offset and native steps at both framed entries, compares every tape cell in 56 concrete splice tests and replays tiny *native* full evaluations in a protected right frame. The universal clearing is the independent cited induction, not the small examples. The source clearing engine is due to Teruhashisama / Gemini-neon (MIT); no nine-state controller or halting theorem is used.
