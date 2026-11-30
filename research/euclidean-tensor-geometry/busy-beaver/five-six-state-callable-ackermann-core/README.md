# A callable binary Ackermann evaluator in five and six working states

**A finite prepared input of linear length drives genuine Ackermann evaluation, using one deterministic two-symbol table on a tape blank outside finitely many marks.** The same table returns with its entire continuation intact after each call and supports a sequence of calls without an external controller. We give a five-working-state core and an explicit six-working-state implementation that uses the extra state on every positive call.

This is a callable-core result. The computing family does not halt globally, and this is not a claim about a standard all-zero start, a Busy Beaver lower bound, or a record.

## Literal machine and call interface

Each entry gives the bit to write, direction to move, and next state. The six-state implementation is:

| Working state | Read 0 | Read 1 |
|:--|:--|:--|
| A | `1RF` | `1RB` |
| B | `0LD` | `0RB` |
| C | `0LD` | `1RZ` |
| D | `0LE` | `1RA` |
| E | `1LE` | `1LA` |
| F | `1LC` | `0RF` |

The command state is F. Let `F(m,p;w)` mean F at head `h`, with a consecutive bank of `m≥1` marks ending at `h−p−1`, a gap of `p≥1` zeros from that bank to the head, and the word `w` beginning **under the head**. All tape to the left of the bank is blank. Arbitrary finite right continuations are allowed. Return statements identify the configuration before reading the new head cell.

A positive command begins with 0. A 1 in command position is a one-step rank increment: F erases it, moves one cell right, and the gap increases by one. In the five-state version remove C and replace `F0=1LC` with `F0=1LB`. At a legal positive entry the next cell, `h−1`, is a zero. Hence in the six-state table `C0=0LD` does exactly what `B0=0LD` would do in the five-state table. This is a literal one-step substitution, not an additional state outside the given table. On a width `p≥2`, bank `m≥2) call all six states execute. `C1` is never used by a legal call. It could be programmed differently without changing this proof.

## The lower-rank compiler

For `p=1`, the executed sequence is F0, C0, D1, A0, F1. F marks the input cell `h`; D preserves the old bank tip and takes A to `h−1`; A adds that mark; F then clears the temporary mark at `h`. Thus it returns in five steps to `F(m+1,1;t)` at head `h+1`, with the old tail `t` intact.

For `p≥2` put `k=p−2` and let the original bank start at `x=h−p−m`. Initial F0,C0,D0 leave a return mark at `h` and put E at `h−3`, just before a run of `k` blanks on its way left to the bank tip. A full raw pass works as follows:

1. E fills the `k` blanks with E0, then its E1 crosses the true tip and takes A to the cell to its left. If this is another bank mark, A1 preserves it and takes B right to the tip. Exactly `k+1` B1 steps clear the old tip and the scratch marks. B0,D0 move E to the next starting cell, one to the left of the old starting cell. The bank tip has also moved one left, so the same length-`k` interval is ready. This pass takes `2k+5=2p+1` steps.
2. After `m−1` such passes the remaining true tip is at `x`. E again fills the `k` blanks and crosses that tip. A is now at the virgin zero `x−1`; A0 marks it and turns F right. The `k+1` F1 steps clear the old tip and the just-filled scratch strip. They stop with head `h−m−1` on the first new child command. This last pass takes `2k+3=2p−1` steps.

The initial three steps and the passes therefore implement the exact rewrite

    F(m,p;0 t) → F(1,p−1; 0^(m+1) 1 t)

in `(2p+1)m+1` steps, with the new head at `h−m−1`. The singleton bank is at `x−1`, and the return mark remains at the original `h`. No raw step inspects any cell to the right of `h`.

## Complete call, uniform proof, and the Ackermann identification

Induct on `p`. The width-one trace is the base. In the raw width-`p` result, execute the `m+1` consecutive zero commands from left to right at width `p−1`, starting with bank 1. The induction says each such child returns at the next cell at the same lower width, with its entire continuation intact. Each child's initial head is no greater than `h−1`, so no child reads the original return mark or anything beyond it before its designated return. After the last child, F1 at `h` consumes the single return mark and restores width `p`. Thus the complete call ends at **F at `h+1`**, with output bank length `J_(p−1)(m)` and the original tail `t` untouched and unread.

The exact numerical recurrence and clock are:

    J_0(m) = m+1
    J_(r+1)(m) = J_r^[m+1](1)

    T_1(m) = 5
    a_0 = 1,  a_(i+1) = J_(p−2)(a_i)
    T_p(m) = (2p+1)m+2 + Σ_(i=0)^m T_(p−1)(a_i),   p≥2.

The bracketed exponent denotes repeated application. With the Ackermann–Péter convention `A(0,m)=m+1`, `A(r+1,0)=A(r,1)`, and `A(r+1,m+1)=A(r,A(r+1,m))`, the entire recurrence is **exactly** `J_r(m)=A(r,m)`. In particular there is no fixed bound on the recursive rank. Equivalently, for `r≥2`, `J_r(m)+3=2↑^(r−2)(m+3)`, treating zero arrows as multiplication. To see this, the case `r=2` is doubling after shifting by 3, and the conjugated iterator at rank `r` sends 2 to 4. Iterating it `m+1` times from 4 is therefore the same as iterating it `m+2` times from 2, which is the next arrow rule. For example width 5 with a singleton bank returns a bank of 65,533 ones in 14,314,854,511 steps; these are recurrence values, not a claim of having literally simulated that many steps.

## One linear-size family and repeated exact returns

For each integer `n≥1`, start F at coordinate 0. The input bank has `n+1` marks, ends at `−n−4`, and is separated from the head by `n+3` zeros. The word beginning at coordinate 0 is `(01)^n`, followed by blanks. All unmentioned cells are blank. Both the number of initially marked cells and the length of the input interval are linear in `n`.

The first call already has arbitrary rank `n+2) and returns bank length `A(n+2,n+1)`. Between calls the one-step positive return marker increments the width, and the next zero starts the next complete call. On the same table, without any externally performed transition, the `n`th call returns **at F at coordinate `2n−1`**, on the last supplied marker. Its entire computed bank is intact, and that last marker and the virgin tail beyond it have not been read at this return. This is a finite, repeatable and explicitly designated completion boundary, not a run stopped by a simulation limit. If the tape is allowed to keep running past it, F consumes the marker and keeps calling on virgin zeros. None of these computing inputs uses `Z`.

## Scope, relations, and replay

The [unary width-compression note](../unary-width-two-state-compression/README.md) studies related all-rank warm arithmetic in a larger table and a separate native fixed-width orbit. Here the reduction is to five working states, or to a table with six actually executed states, and the input family has unbounded rank while keeping a genuine, exact continuation boundary. This makes no claim of universality or minimality. In particular the published [six-state/two-symbol weakly universal machines of Neary and Woods](https://arxiv.org/abs/0707.4489) assume an infinite background pattern on each side; the present call uses only finitely many input marks.

Run `python3 verify.py` (standard library only). The verifier uses separate binary bitmasks for the tape's two halves and compares the five- and six-state tables directly. It checks raw calls and the exact scratch geometry on 3,120 inputs, 48 complete literal calls and 14 returns in repeated words. Those replays are finite checks; the unbounded statement comes from the raw rewrite and rank induction above.
