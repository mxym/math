# A finite, programmable rank-promotion relay on one eight-state binary table (prepared input)

Nine prewritten ones suffice for **this machine** to promote its own recursively computed output to the rank of the next call three times, then halt with more than `f_ω³(13)` ones. Its actual blank start instead runs left forever. This is a construction about a prepared-input interface, **not** an improvement to either eight-state Busy Beaver function, nor a comparison of literal running times. The unlimited finite-stage statement below concerns a family of finite programs for the **same** transition table.

## Machine and result

```text
1LC0RB_0LE0RA_1LB1RZ_1RC0RH_0LF1RG_1LF1LG_1RH1RB_1LC0RD
```

Rows are A through H; each row lists read-0 then read-1. A transition writes, moves, and enters its third character; Z is the only halt. The two-way infinite tape has physical blank 0. Write `q(m,p;w)` for a block of `m≥1` ones at positions `−p−m,…,−p−1`, then `p` zero cells left of the head at 0, with the physical word `w` from the head rightwards and zero padding. Coordinates of output configurations are translated with the stated head movement. An arbitrary suffix is never silently discarded.

* At even width `p=2r+2`, a zero in mode A or H computes `G_r(m)` at the **same width** and ends in H one cell right. Here `G_0(m)=m+1` and `G_(r+1)(m)=G_r^(m+1)(1)`, where the superscript denotes iteration.
* **Promotion.** If `p≡2 (mod 4)`, `M` is odd, and `M≥(p+2)/2+1`, then `H(M,p;10001t) → A(1,Q;t)`, head five cells right, with **`Q=M+3p/2+6`**. This turns a computed unary output into a unary rank. In either mode each optional `11` adds two to the width; a subsequent zero then makes a fresh genuinely higher-order call whenever Q is large enough.
* **Terminal.** `H(M,p;101)` halts in three steps with `M+2` ones. The tail need not be blank for the gate to work: marks strictly beyond the three-bit gate are preserved.
* **Nine-mark example.** In `A(1,10; 0 (100010)^3 101)` spaces are for readability and the exponent repeats a string. This halts with more than the upper score bracket for the published blank-start M8. It is not a competing blank-start input. With no prewritten marks at all, A instead takes four steps into F on the fresh left side; F0 writes one, moves left, and stays F forever.

## The physical ordinary evaluator

A pair `11` takes two steps, A1 B1 or H1 D1, clearing its two cells and staying in the same mode. A0 and H0 have identical actions. At width two, the state/read sequence is A0 (or H0), C0, B0, E1, G0, H1, D1. It gives the base call directly.

At even `p≥4`, the single expansion is
```text
q(m,p;0t) → H(1,p−2; 0^(m+1) 11 t),   Δhead=−m−2,   time=(2p−1)m+2.
```
The first four moves are q0 C0 B0 E0. Put `k=p−3` (odd). F is now on the rightmost of k zeros just to the right of the bank. For each nonfinal bank mark the loop is
```text
F0^k F1 G1 B1 (A1 B1)^((k−1)/2) A1 B0 E0 .
```
It consumes one bank mark and shifts this same k-zero scan one cell left: F0 writes the temporarily marked cells, and the right sweep clears them. The single mark remaining is instead followed by G0, not G1: the finish is `F0^k F1 G0 (H1 D1)^((k+1)/2)`. This leaves the stated one-mark bank, zeros and reserved pair, with the old tail untouched. By induction on rank, the new zeros issue exactly m+1 calls at the lower rank and the reserved pair restores the original rank, proving termination of every ordinary call.

## Why the output can become a rank

The mode distinction matters for a single unmatched `1`. Here are the literal rules in A; the table also specifies their clocks.

| Input | Output | Head change | Steps |
|---|---|---:|---:|
| A(m,b;10t), b even ≥2, m≥2 | A(m−1,b+1;00t) | 0 | 2b+6 |
| A(m,w;0t), w odd ≥3, m≥2 | A(m−1,w−2;0011t) | −3 | 2w+1 |
| A(m,1;0t), m≥1 | A(m−1,3;t) | +1 | 5 |
| A(1,3;0t) | A(1,4;1t) | 0 | 12 |
| A(1,b;10t), b even ≥2 | A(1,b+2;1t) | +1 | 2b+9 |

In the width-one rule the result can have bank zero if m=1; only positive results are used below. To verify the first row, the prefix A1 B0 E0 reaches F; run F0 b times, then F1 G1 B1 and b alternating A1/B1 instructions. For the second row the prefix A0 C0 B0 E0 has exactly w−3 intervening F0 moves, then F1 G1 B1 and w−3 alternating instructions. The third row is A0 C0 B1 A1 B1. The fourth is A0 C0 B0 E0 F1 G0 H1 D0 C0 B1 A1 B1. In the last row use A1 B0 E0, b copies of F0, F1 G0, b+1 alternating H1/D1 starting and ending in H1, and D0 C0 B1. These traces identify the adjacent marks as well as the unchanged suffix.

Now let `b≥2` be even, `j=(b−2)/2`, and `m−b/2=2u+1≥1`. The first row and j odd-width descents give
```text
A(m,b;10t) → A(2u+1,3;0 (011)^j 0t).
```
At width 3 the second and third rows together remove two bank marks, insert `11` just after the first zero and move two cells left. After u such rounds the fourth row leaves `A(1,4;1^(2u+1)(011)^j 0t)`. Consume the first 2u ones in pairs. At suffix `1(011)^i 0t`, i>0, the last table row followed by an ordinary pair consumes the first three cells and raises the width by four. Doing this j times restores the **original head and original suffix 10t**, but now with bank one and width
```text
P=4+2u+4j=m+3b/2−1.
```
This restoration, rather than treating the receipts as disposable, is the key to cascading finite promotions. Finally `H1 D0 C0 B1` on `H(M,p;1000 1t)` gives `A(M,p+2;101t)`, head +2. Apply the restoration with b=p+2, then one singleton row and one ordinary pair. The output is A at head +5, rank width P+4=Q, as claimed. The distinct terminal uses H1 D0 C1; C1 is the real Z edge.

## Finiteness and the score comparison

Let `A_j(x)=2↑^j x` with `A_0(x)=2x`, `A_(j+1)(x)=A_j^(x−1)(2)` for positive x. All `A_j(2)=4`. The call recurrence gives exactly `G_r(m)+3=A_(r−2)(m+3)` for r≥2: r=2 is direct, and iteration at the next rank starts at 4 after translation by three. In particular, for r≥3, G_r(1)≡1 modulo 4. Finite programs for arbitrarily many stages exist: start p=10, compute G_r(1), issue the promotion, insert a pair `11` or none as needed to put the next even width at 2 modulo 4, then compute again. The mass is always large enough (for p≥10, G_(p/2−1)(1)>p), and the process ends whenever the program specifies `101` instead of another promotion.

For the displayed nine-mark program no padding pair is needed. The first call at p=10 gives G₄(1)=65533, hence p₁=65554 and r₁=32776. Since p₁/2≡1 modulo 4 and the next mass is 1 modulo 4, p₂≡2 modulo 4 again. The third output width need only be even for its final ordinary call. Consequently there are precisely three promotions and four complete calls before the physical terminal. None was inferred from a bounded simulation.

For clarity on scales, use `f_0(x)=x+1`, `f_(n+1)(x)=f_n^x(x)`, and `f_ω(x)=f_x(x)`. For x≥2,
```text
f_n(x)+1 ≤ A_(2n)(x+1),       f_ω(x)+1 ≤ A_(2x+2)(3).
```
For the first inequality, the base is immediate. Set j=2n; iterating the inductive bound gives `A_j^x(x+1)≤A_j^(2x−1)(2)=A_(j+1)(2x)≤A_(j+2)(x+1)`. The first and last estimates use `A_j(y)≥2y` for y≥2, hence `A_j^(x−1)(2)≥2^x≥2x`. For the second inequality, `A_(2x)(4)≥x+1`, so `A_(2x)(x+1)≤A_(2x+1)(4)=A_(2x+2)(3)`. The elementary bound on A_(2x)(4) follows, for instance, from `A_(j+1)(3)=A_j(4)≥2A_j(3)` for j≥1 (the defining iteration).

For r≥2x+7 and x≥13, these three extra levels give `G_r(1)≥8(f_ω(x)+1)−3`. After promotion the next rank is at least `G_r(1)/2+2≥2f_ω(x)+7`. Beginning at r₁≥2·13+7, two such promotions put r₃≥2f_ω²(13)+7. The last call therefore returns strictly more than f_ω³(13) ones, and the terminal retains that bank.

The external reference concerns scores, not times: [Ketchersid's M8 overview](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/README.md) and its [Coq definitions](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/verify_m8/Defs.v) and [statements](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/verify_m8/Statement.v) give `f_ω³(12)<σ(M8)<f_ω³(13)` **from blank**. Only the hierarchy convention and comparison target are used here; the table and relay above do not use M8's transition program or its Coq code.

## Reproduce

Run `python3 verify.py` from this directory (standard library). It checks whole physical tapes, head and state on 516 ordinary expansion/return cases, 297 analytic folds, 336 full promotion gates, 108 terminal gates and 15 small calls run through halt. It checks the blank drift and the concrete seed's mark count and first width. The enormous final score is proved by induction above, not produced or timed by the script.
