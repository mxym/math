# A linear parity cutoff that keeps the mass bank

This is a **prepared-entry stopping interface, not a Busy Beaver lower bound**. Even widths support recursive calls. Odd widths halt on the first contact with the bank, without removing any of its ones. The same table from the standard all-zero tape and state A moves left forever.

This supplements the [mass-preserving scout](../one-mark-mass-preserving-stop/README.md). The scout is triggered by a different geometry; here the parity of the width itself selects the stop, and the exit takes linear rather than quadratic time in the width. Neither mechanism establishes a high blank-tape halt.

## Table and precise statement

Physical blank is 0. Each entry writes, moves, then enters the next state. Entry to Z is the last literal step. Rows are A–H, with the read-0 instruction first:

```text
1LC0RA_0LE0RD_1LB1RB_0RH0RB_0LH1RG_1LH1LG_1RA1RB_1LF1RZ
```

Write `A(m,p;w)` for A with head at $h$, a solid bank of $m$ ones ending at $h-p-1$, then $p$ zeros, then word $w$ starting under the head. The left exterior is blank, and $t$ below is an arbitrary fixed right suffix of finite support.

- For $m\ge1$ and even $p=2r\ge2$, a complete zero call on `A(m,p;0t)` advances the head one cell, restores width $p$, and changes $m$ to $G_{r-1}(m)$, where $G_0(m)=m+1$ and $G_{j+1}(m)$ is $G_j$ iterated $m+1$ times on 1. A return `11` clears both bits in two steps and increases width by two.
- For $m\ge1$ and odd $p\ge3$, `A(m,p;0t)` genuinely halts in **$p+2$ steps** with **$m+p-1$ ones**, plus the ones in $t$. This keeps every old bank mark. Thus an exposed `10t` at an even width $p\ge2$ halts in **$p+4$ steps** with **$m+p$ ones**, plus the ones in $t$. Neither exit clock depends on $m$.

## Why parity selects the exit

Put the initial head at 0, $x=-2$, and $y=-p-1$. A0/C0 reserve ones at 0 and −1. B0 moves to E at $x-1$. If $p=2$, E1 preserves the old top mark and G0 appends one at −2. Two A1 steps clear the reservations, completing the seven-step base call.

For $p\ge3$, E0 sends H to $x-2$. H0 and F0 both write 1 and move left, alternating the state. There are exactly $p-3$ zeros before reaching $y$.

- **Odd width:** The number $p-3$ is even, so H is on the old top mark and H1 is the genuine halt. There are four setup steps, $p-3$ filling steps and the final step. The additional support consists of the stripe and the two reservations. For the `10` exit, A1 first clears the marker and advances to the following zero at odd width $p+1$.
- **Even width:** The scan reaches $y$ in F. F1 preserves that mark and moves left to G. If there is another bank mark, G1 preserves it and sends B right. B1/D1 clear the even stripe of length $p-2$, deleting the old top mark and shifting the frame one cell left at unchanged width. On the last peel, G0 writes the new singleton at $y-1$, and A1 clears the same stripe. The raw expansion is `A(1,p−2;0^(m+1)11t)` at $h=-m-2$, after $(2p-1)m+2$ steps. Induction on half-width, followed by the two-bit return, proves the complete even call. All descendant widths in this induction are even.

On standard blank input, the first four steps put H at −4 with the two reservations to its right. H and F then move left forever on fresh zeros. No blank-tape record, exact Busy Beaver value, or timed benchmark comparison is claimed.

Run `python3 verify.py` for direct whole-tape checks of the even expansions, odd stops, the `10` wrapper, smaller full recursive calls, and the blank prefix. The proof does not depend on clipping large values.
