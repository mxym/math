# A right-growing, paired-zero recursive tape compiler

**Prepared arithmetic interfaces only.** One binary eight-state table compiles a positive call into lower-rank calls followed by a pair of zero returns. This note proves the arithmetic, exact clock and one-sided footprint for every positive register at every odd width. The literal halt slot in this table is unreachable from a canonical entrance or any blank start. No Busy Beaver bound is improved.

This is a different encoding from the two tables in [the native width-four note](../native-width-four-with-halt-slot/README.md) and from [the blank parity-rank relay](../blank-nonhalting-parity-rank-relay/README.md). It uses positive calls, a rank drop by **two**, a bank reset to two marks, and an explicit width-one basis within the same table. In particular, no later trace is taken from either of those other machines.

## Table and entrance

The table is shown in the proof's indexing direction. To implement a **right-growing** work bank, reflect every left and right move. The equations then have all spatial signs reversed, and the protected tape is on the physical left.

| State | Read 0 | Read 1 |
|---|---|---|
| A | `1RE` | `1RB` |
| B | `1LE` | `0RB` |
| C | `0LE` | `1RZ` |
| D | `1LH` | `0RD` |
| E | `0LF` | `1RD` |
| F | `1LF` | `1LA` |
| G | `0RH` | `0LC` |
| H | `0RG` | `1RH` |

Here `Z` is a real write-one halting transition. At the entrance the head is at $h$ in G reading $1$. There are $p$ zeros immediately on the work side, then $m$ consecutive ones at $[x,h-p-1]$, where $p$ is positive and odd, $m\ge1$ and $x=h-p-m$. The rest of that half-tape is blank; the tape strictly to the right of $h$ is arbitrary. We stop each macro at its indicated head and state *before* reading the cell on which it lands.

## Literal arithmetic

**Width one.** The path is `G1 C0 E1 D0 H1 H1 H0`. G1 clears the call, then C0 takes E to the existing marked tip $h-2$. E1 takes D to $h-1$; D0 fills that old zero and sends H left onto the tip. Two H1 steps cross the tip and new mark without modifying either. H0 reads the cleared call and crosses it. This gives G at $h+1$ with $m+1$ contiguous marks and unchanged width one, in seven transitions.

**Odd $p\ge3$.** The first three steps `G1 C0 E0` clear $h$ and $h-1$ and place F at $h-3$. At each pass, $p-2$ consecutive F0 steps fill the strip immediately before it touches the next old bank tip in F1. While a further old mark exists, `A1 B1^(p−1) B0 E0` erases that tip and the strip, writes a child call at the next available control cell using B0 and shifts the next strip one cell toward the work bank. A nonfinal pass from F to F costs $2p+1$ steps.

At the last tip $x$, A0 adds $x-1$ and sends E onto the tip itself. E1 retains the mark $x$ and sends D one cell right; D1 erases the remaining $p-2$ strip marks. At $y=h-m-1$, D0 writes the first child call and moves left to the erased cell $y-1$; H0 moves back to $y$ in G. Thus the raw result has bank $\{x-1,x\}$, width $p-2$, and the control word $1^m00$ at $y,\ldots,h$. The raw clock is $(2p+1)m+3$. No raw step reads any cell greater than $h$.

The complete call makes exactly $m$ successive lower-width calls and then consumes the two zeros through G0, H0. Its bank size $F_p(m)$ and clock $T_p(m)$ are

$$
F_1(m)=m+1,\qquad T_1(m)=7.
$$

$$
F_p(m)=m_m,\qquad T_p(m)=(2p+1)m+5+\sum_{i=0}^{m-1}T_{p-2}(m_i),\qquad
m_0=2,\quad m_{i+1}=F_{p-2}(m_i).
$$

The two zero steps restore the original width, and the full call arrives in G at $h+1$, with its entire output bank still present. Induction on width proves both the formula and the untouched exterior: every child reads only through its own call position, and both zeros lie inside the parent's original footprint. For example $F_3(m)=m+2$, $F_5(m)=2m+2$, and $F_7(m)=2^{m+2}-2$.

## The halt edge does not make a machine stop

The only entrance to C is G1, one step to the work side of its positive call position. The only transition entering G is H0, which passes a zero and leaves it zero. Thus every G reached via a transition has a zero immediately on its work side, and the next G1 can only read C0. The same is true at the prepared G entrance. Merely assigning a halting instruction to C1 cannot distinguish the outermost return.

From blank A the exact nine-step prefix reaches G at 3 with marks $\{-1,0,1\}$; from blank G or H the head starts, or enters G after one step, at the edge of the same virgin right half-line. In every case G0/H0 preserve it and move monotonically right forever. Starting blank in B, C, D, E or F reaches F on the opposite virgin half-line after $2,2,5,1,0$ steps, respectively; F0 then sweeps left forever. These are proofs for the table as shown, not deductions from a step cap. Reflection preserves these facts.

The next design requirement is a transition that brings an actual exterior guard to the halt branch without violating the read-footprint invariant; the prepared arithmetic and the inactive halt slot alone do not give one.

Run the independent literal replay with `python3 verify_paired_zero.py`. It checks both orientations, several untouched tails, complete nested calls and all blank prefixes. The tested finite range illustrates the word formulas; the induction above is what covers arbitrary $p,m$.
