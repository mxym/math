# An eight-state mass-preserving stop: one prepared mark, not a blank-tape bound

This binary machine does **not** halt on its standard all-zero tape. With just one prepared 1 at position `−2r−2`, however, it executes two genuine rank-`r−1` calls and halts with **exactly four more ones than the enormous bank produced by those calls** (`r ≥ 2`). The final stop takes only a quadratic number of steps in the width, independent of that bank's mass. This is an interface result, **not** an improvement to either Busy Beaver measure. In particular, it is not the earlier two-prepared-mark construction or a claim that an ordinary short one-mark input exceeds an existing eight-state record.

## Machine and theorem

Tape cells are integers, blank = 0, initial head = 0. In conventional first-state (`A`) notation, the entire machine is

```text
1LB1RE_0LE0RD_1LA0RC_1RF0RB_0LF1RC_1LF1LG_1LH1RB_0RE1RZ
```

For a shorter proof, interchange the **names** `A` and `C`. In the table below **C is the start state and A the evaluator**. Each entry writes a bit, moves, and then enters the indicated state; entry to Z is the final actual transition.

| Proof role | 0 | 1 |
|:--:|:--:|:--:|
| A | 1LC | 0RA |
| B | 0LE | 0RD |
| C | 1LB | 1RE |
| D | 1RF | 0RB |
| E | 0LF | 1RA |
| F | 1LF | 1LG |
| G | 1LH | 1RB |
| H | 0RE | 1RZ |

Write `A(m,p;w)` at head `h` for a solid bank of `m ≥ 1` ones ending at `h−p−1`, then `p` zeros, then word `w` starting at the head. Unspecified exterior is zero unless an older bank or a suffix is specified. Define `G₀(x)=x+1` and `Gⱼ₊₁(x)=Gⱼ iterated x+1 times on 1`. Superscript 2 below means **two compositions**, not a square.

**Theorem.** For every integer `r ≥ 2`, the initial C tape with just one 1 at `−2r−2` halts with `Gᵣ₋₁²(1)+4` ones. More generally, start the evaluator at `A(M,2r;1000…)`, for **any** `M ≥ 2`. It halts after precisely

```text
64r² − 130r + 79
```

literal transitions, with `M+4` ones. No modulus or upper bound on M is needed. For example, the single mark at −10 gives `G₃(G₃(1))+4 = 65,537` after exactly **22,904,003,707** transitions. Input distance is part of the preparation, not a free resource on a blank tape.

## 1. Positive calls and the physical contact test

At head 0, a zero instruction of width 2 increments the bank, advances to head 1 at unchanged width, and leaves the suffix untouched. The nine steps have source roles `A,C,B,E,A,C,E,A,A`: E sends the head to the unfilled cell on its right, and the short A/C/E detour fills it before clearing the two return marks.

At even width `p ≥ 4`, with fresh space to the left, the exact expansion is

```text
A(m,p;0t) → A(1,p−2; 0^(m+1) 11 t)   at head −m−2,
time (2p−1)m + 4.
```

Here is the literal loop proving the rule. A0/C0 put ones at −1,0 and leave B at `x=−2`; the current bank ends at `y=x−p+1`. B0/E0 send F left. It writes `p−3` ones, then F1 moves to G at `y−1`. If the remaining bank has another mark, G1 sends B to `y`; alternating B1/D1 clear the `p−2` temporary ones, arriving as B at `x−1`. This peels one bank mark in `2p−1` steps; the same description now holds one position to the left. On the final peel, G0 instead puts a 1 at `y−1` and H inspects `y−2`. If this is blank, H0/E1 return A to `y` and A clears the same `p−2` temporary ones. That last peel takes two steps more. Together with the two reservation steps this proves the expansion, including its clock and suffix.

If instead there is an older bank ending at `y−2` on this final peel, **H1 is a real halt**: it preserves the intercepted mark, advances to `y−1`, and enters Z. The older bank is untouched; the newly allocated cell and the `p−2` temporary ones survive, as do the two reservations and the original suffix. The time for this contact, from the start of the expansion, is `(2p−1)m+5−p`. This follows by replacing the normal three reset steps and `p−2` clear steps with just G0/H1. Separation by more than one empty cell makes the ordinary peel legal even if older data exist.

By induction on `p/2`, a full fresh-left zero call at width `p=2r` computes `Gᵣ₋₁(m)` and returns to the next cell at its original width: the lower frame executes `m+1` calls and the two ones restore the width. Every finite iteration terminates. At width 4 a collision-free complete call has the particularly simple form `m → m+2`, head +1, left edge −1. Its time is `(7m+4)+9(m+1)+2=16m+15`. Only the first, width-four expansion allocates to the left; the width-two calls do not inspect the older bank.

## 2. A pulse splits off an autonomous width-four counter

Start with head 0, mass `M≥2`, width `p=2r≥4`, and a single pulse at 0. A1 clears the pulse. A0/C0 at positions 1,0 reserve two marks; B0/E0 send F to −3. F fills `p−2` cells, F1/G1 see the top two marks of the existing bank, and the odd-length `p−1` B/D right sweep erases exactly the top mark and the filled cells. It ends as D at −2 after `2p+4` steps. The remainder is the fixed ten-step word `D0 F0 F1 G0 H0 E1 A1 A1 A1 A1`: it installs a new unit bank at −3 and leaves A at 2, with width 4 and blank suffix. The old bank now ends at `−p−2` and still has `M−1` marks. The probe at −4 was legal since `p≥4`. This split cost is `2p+14`, independent of M; the head never scans through the body of M.

There are initially `2r−2` empty cells between the banks. Write `k=2r−3`. Exactly k full width-four calls fit before the gap is one. After i such calls the active mass is `1+2i`, the head is `2+i`, and the passive bank has not moved. At i=k the next width-four call hits the contact test, so it terminates rather than crossing the gap. The passive `M−1` survive together with one new allocation mark, two temporary marks, and two reservations: total `M+4`. The terminal head is at `−2r−1`. Its precise interval support is
```text
[−M−2r, −2r−2]  ∪  [−2r−1, −2r+1]  ∪  {2r−2, 2r−1}.
```
The first two intervals are adjacent; their separate origins explain the count. Summing the costs gives
```text
(4r+14) + Σ_{i=0}^{k−1} (16(1+2i)+15) + (7(1+2k)+1)
= 64r²−130r+79.
```

## 3. One prepared mark and the blank distinction

Set `d=2r+2`. Starting in C with a single mark at `−d`, C0/B0/E0 start a left F scan at −3, leaving a mark at 0. F fills the `d−3` cells down to the original mark; F1/G0/H0/E1 leave A at `−d` and a fresh mark at `−d−1`. A clears the `d−2` ones through −3. At tick `2d+2=4r+6` this is exactly `A(1,2r;001)` at head −2. Two completed zero calls give `A(Gᵣ₋₁²(1),2r;1)` at head 0, and section 2 applies. For the −10 example the two width-eight clocks are 859 and 22,904,002,243. Indeed the complete width-six clock from section 1 is `16m²+58m+37`; a width-eight call sums those clocks on the sequence `z₀=1, zᵢ₊₁=2zᵢ+3` for `i=0,…,m`, with `15m+6` additional steps. Add 22 startup and 583 terminal steps. This is an exact recurrence calculation, not a claimed 22.9-billion-step literal replay.

On a **completely blank** initial C tape, the very first F scan has no mark to find: from step three F moves left forever. It cannot be counted as a halting program. No exact general Busy Beaver score, running-time record, or minimality assertion is made.

Run `python3 verify.py` (ordinary Python, no third-party dependencies) for whole-tape replay of every local component over varied masses, widths and suffixes and small full single-seed instances. The induction, not a clipped enormous simulation, proves the general statement.
