# A finite two-level countdown on one eight-state table (prepared input)

On a tape bearing one specified contiguous run of ones, the machine below grows a left block, reuses that output as a new right countdown, and **halts without erasing the resulting large bank**. For a right countdown of length `2m+3`, `m≥1`, the final number of ones is exactly `10·2^((a+7)·2^(m−1)−3)`, where `a` is the initial left block length. Growth, feedback and halt are instructions of **the same table**. With the standard all-zero tape, this table simply halts in one move with one mark. This is a construction on prepared inputs, not a Busy Beaver lower-bound improvement or a priority claim.

Run `python3 verify.py` (standard library). It replays individual transitions, compares complete tapes and clocks for all four branches, and checks representative end-to-end cases against the closed scores.

## Machine and exact macros

The tape extends in both directions. Initially the state is A, the head is at `h`, and precisely the cells from `h−a` through `h+b−1` inclusive are marked; write this configuration as `C_h(a,b)`. Thus `a≥0` counts ones strictly left of the head and `b≥1` counts from the head to the right. A row contains the instructions for reading 0 then 1. Z is a halt after the specified write and move.

```text
1RZ1RB_1RA1RD_0LG0LD_1LC1RE_0RD0RH_1LF0LD_0RB0RG_1LF0RH
```

| Input | Entire next configuration or halt outcome | Moves |
|---|---|---:|
| `b≥4` | `C_(h+a+5)(2a+7,b−2)` | `(a+2)(2a+2b+3)+2a+2b+9` |
| `b=3` | `C_(h+3−a)(3,a+3)` | `7a+31` |
| `b=2` | Halt at `h+8`; marks `[h−a,h] ∪ [h+2,h+7]` | 24 |
| `b=1` | Halt at `h+3`; marks `[h−a,h+2]` | 3 |

Intervals here contain all integers between their endpoints. The small right remainders 2 and 3 are deliberately different: one terminates, the other transfers the result into the next countdown.

### Positive copy with a movable unary pulse

Notation such as D1 means “use state D's read-1 instruction.” Place D on the rightmost one of a bank followed by `(01)^d 1^c 0`, where `d≥0` and the pulse length `c≥1`. One unit of bank becomes one new pair. The head moves one cell left in state D and the right word there is now `(01)^(d+1) 1^c`; the old trailing zero is the pulse's new last one. The exterior is unchanged. The instruction string is

```text
D1 (E0 D1)^d E1 H1^(c−1) H0 F0^c F1 (D0 C1)^d .
```

D and E cross the alternating pairs. E1 and the H1 steps clear the original pulse; H0 appends a mark, the F0 steps restore its cleared cells, and F1 clears the preceding mark. On the inward leg D0 C1 shifts each pair one place left. This accounts for all writes and costs `4d+2c+3` moves. In particular the pulse can itself carry an arbitrary counter; it is not a single marker.

### The three exits from the growth loop

Translate the initial head to 0. For `b≥4`, the prefix `A1 B1 D1 E1 H1^(b−4) H0 F0^(b−3) F1` takes `2b−1` moves. It leaves D at 1 with bank size `a+2`, one alternating pair and pulse length `b−3`. Apply the positive copy exactly `a+2` times. The costs sum to `(a+2)(2a+2b+3)`. D now reads zero at `x=−a−1`, followed on its right by `(01)^s 1^(b−3)`, where `s=a+3`. The reset `D0 C0 G0 B0` leaves a one at `x−1` and A at `x` on `(10)^s 1^(b−2)`. Exactly `s` repetitions of `A1 B0` flatten the pairs. This gives the first row including its head, bank and clock.

For `b=3` the path starts `A1 B1 D1 E0 D0 C0`. G is at `z=2`, the rightmost one of the original run, with an isolated one at `z+2`. More generally let G be on the rightmost bank cell `z`, with an isolated one at `z+2` and a block of length `v≥0` starting at `z+4`, all other right cells blank. The seven instructions
```text
G1 G0 B1 D0 C1 D0 C0
```
remove the ones at `z,z+2`, set `z+1,z+3`, and put G at `z−1`. Thus the same form holds there with block length `v+1`. Repeat `a+3` times, ending on zero at `z=−a−1`. Now `G0 B0 A1 B0` places A at `z+4`, preceded by three ones and followed (starting at the head) by the transferred `a+3` ones. This proves the second row without a preset gap or a second machine.

For `b=2` the complete final trace is independent of `a`:
```text
A1 B1 D0 C1 D1 E0 D1 E0 D0 C0 G1 G0
B1 D0 C1 D0 C0 G0 B0 A1 B0 A1 B0 A0 .
```
It does not read left of 0. Cell 1 ends blank, cells 2 through 7 end marked, and the mark at 0 survives. For `b=1` the trace is simply `A1 B0 A0`.

## Why all the specified inputs halt, and what they score

Let `S(a,b)` count the final ones. For even `b=2m≥2`, the first row is used `m−1` times. Since each application doubles `a+7`, the terminal row gives
`S(a,2m)=(a+7)·2^(m−1)`.

For odd `b=2m+3≥5`, the first row is used `m` times, producing the odd bank `A=(a+7)2^m−7`. The transfer row turns this into `(3,A+3)`. Its new countdown is even, so the even formula applies and gives
`S(a,2m+3)=10·2^((a+7)·2^(m−1)−3)`.

Finally, `S(a,1)=a+3`. For `b=3` apply the second row once: if `a` is odd, the next countdown is even; if `a≥2` is even, the next countdown is odd and at least five, already covered. The only remaining case is `(0,3)→(3,3)→(3,6)`, which scores 40. These are finite **halting scores**, not counts at an intermediate checkpoint. For example, six prepared marks with `(a,b)=(1,5)` finish with 320 ones. Neither that input nor the general family is a standard blank start.
