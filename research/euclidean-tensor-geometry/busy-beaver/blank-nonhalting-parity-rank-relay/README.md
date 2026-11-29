# A blank-start eight-state machine that feeds its own output into unbounded recursion ranks

**This machine does not halt from the standard all-zero tape.** The table has a genuine halt edge, but its blank trajectory instead completes an infinite sequence of finite recursive computations. A block of M ones is converted into width M+1 for the next computation, without an external program or further seed. The large counts below are **ones physically present at an intermediate time**, never a halting score. This proves no lower bound for either BB(8) function.

```text
1RG1RB_0LE0RD_1LB1LH_0RC0RB_0LF1RA_1LF1LA_1LC0RG_1RD1RZ
```

Rows are A through H, input 0 then 1. A transition writes, moves, and changes state; Z halts. The machine starts in A at position zero, on the two-way infinite all-zero tape. The mathematical evaluator uses state **G**; it is not the start state. Write `G(m,p;w)` for m consecutive ones at positions `−p−m,…,−p−1`, then p zeros immediately left of the head, followed by the word w starting at the head and padded with zeros. Unmentioned cells are zero, except where extra left marks are expressly listed. Coordinates in a rule are relative to its incoming head.

## 1. A parity switch in the evaluator

G1 erases a one, moves right and stays G. A pair `11` therefore raises the width by two. A zero has two different one-step *expansions*:

| Incoming configuration, m≥1 | State and word after expansion | Change in head | Literal steps |
|---|---|---:|---:|
| G(m,2;0t) | G(m+1,2;t) | +1 | 7 |
| G(m,p;0t), even p≥4 | G(1,p−2; 0^(m+1) 11 t) | −m−2 | (2p−1)m+2 |
| G(m,p;0t), odd p≥3 | G(1,p−2; 00 1^(m+1) t) | −m−2 | (2p+1)m |

Thus odd width turns the output block into **returns** (ones) rather than **calls** (zeros). This distinction is responsible for the rank feedback below. The base row reads G0 C0 B0 E1 A0 G1 G1. For the other two, first execute G0 C0 B0 E0 and put k=p−3. F scans the k zeros immediately preceding a bank mark, writing temporary ones. After `F0^k F1`, state A distinguishes a remaining adjacent mark (A1) from the end of the bank (A0).

On a nonfinal mark, A1 starts B on a run of k+1 temporary ones. B1 and D1 clear them while moving right and alternating states. For even p the run ends in B on zero; B0 E0 restarts F one cell left of its previous starting position. For odd p it ends in D. D0 looks one cell farther right: that cell is zero, since it was the reserved B0 cell on the first pass and the preceding cleared frontier on every later pass. C0 writes a **one** there, then B0 E0 restarts the same F scan one cell left. The new receipt is never overwritten by a later pass. Nonfinal passes cost 2p−1 and 2p+1, respectively. The final mark uses `F0^k F1 A0 G1^(k+1)`, costing 2p−3. The original two reserved ones join the m−1 newly written receipts in the odd case. This proves the entire tape rules, including the clocks and tail preservation.

At width `p=2s+2`, a *complete* zero call ends one cell right in G, restores p, and replaces m by
```text
G₀(m)=m+1,       Gₛ₊₁(m)=Gₛ iterated m+1 times at 1.
```
This follows by rank induction: the even expansion emits m+1 lower-rank calls followed by the width-restoring pair. Each such call is a finite computation. For s≥2, if `A_j(x)=2↑^j x` with `A_0(x)=2x`, then `G_s(m)+3=A_(s−2)(m+3)`. The base is `G₂(m)=2m+3`; the induction uses `A_j(2)=4`.

## 2. Transferring a computed bank to rank

For odd M≥1 and r≥1, the following is **one and the same physical table**:
```text
G(M,2r;1000t) → G(1,P;001t),   P=M+1,   Δhead=+1.
```
There are also r−1 isolated old receipt marks in the output, at positions `1−P−3k` for k=1,…,r−1. The new single bank mark is at `−P`. The exact cost is `(4r+6)M + 2r²+6r+9`.

Here is the full boundary calculation. The initial G1 leaves odd width 2r+1. Use the odd expansion r times, first on a bank of M, then r−1 times on a bank of one. The width-one evaluator now has a single bank mark, and sees
```text
0 (011)^(r−1) 0 1^(M+1) 00t .
```
Its first five moves, G0 C0 B1 D1 B1, clear the old singleton and both reservations. D is now on the first symbol after the leading zero, with no marks still to its left. Each short `011` takes `D0 C1 H0 D1 B1`: it leaves just its leading cell marked and returns D immediately after the triple. On the long `0 1^(M+1)`, D0 C1 H0 D1 first leaves a mark at the zero; the remaining M ones are erased by alternating B1/D1. Since M is odd, this ends in D at the first of the two following zeros (position +2 in the original coordinates). There are r marks to its left spaced three apart, nearest at distance M+2.

D0 C0 creates a fresh mark at +3 and returns B to +2. B0 E0 starts F two cells to the left of B's position. F crosses P−1 zeros, and `F1 A0 G1^P` processes the nearest mark alone. That bank moves one cell left; the older r−1 marks are untouched. This gives the advertised state, head, tail and complete support. Summing the r expansion clocks, 5 steps at width one, 5(r−1) short-receipt steps, M+4 long-receipt steps and 2P+5 final steps, plus the initial G1, gives the claimed time.

## 3. Why old marks do not interrupt the next two calls

An even-width call with extra marks strictly to the left of its *maximal contiguous* bank still terminates, restores its width and tail, and produces a bank **at least as long** as the clean value. To see this, apply the preceding scan to the contiguous bank. Its final A0 writes one cell to the left of the old left end. If that new bank touches earlier marks, they simply form a longer contiguous bank; nothing to the right changes. The base case adds one to the right end. Rank induction and monotonicity of Gₛ give the assertion for each of the finitely many emitted lower calls. A disjoint left mark is never skipped over by the left frontier.

At the transfer output the farthest remaining dot lies only 3(r−1)−1 cells left of the new bank (for r≥2). In the first of the two pending calls, follow the first pending child down through the `(P−2)/2=(M−1)/2` nonbase ranks. Each such expansion pushes the left end of the active bank left by at least one, and merges any mark it touches. Thus if M≥6r+1, **all** older dots are consumed before that first call finishes. The second zero now makes a clean call, followed by the newly generated solitary one and blank space. The next stage therefore has width `2r'=P=M+1` and an odd bank M' at least `G_(r'−1)(1)`. At the ranks used below this is larger than 6r'+1: already at r'=6 the inequality is immediate from the displayed hyperoperation formula, and its lower bound more than doubles with each further rank. The preconditions renew without any prewritten tickets.

## 4. The actual all-zero orbit

Literal simulation of the table for **1,636** transitions gives state G at the original head 0, with exactly these ones:
```text
−12, −11, 2, 3, 6, 7, 9, 10, 12.
```
This is `G(2,10;0011001101101)`. Reading its pairs and zeros gives complete ordinary calls at widths **10, 10, 12, 12, 14, 16**, followed by a solitary one. The *first* call alone returns `G₄(2)=2^65536−3`. The bank at the solitary one is odd and larger still, with r=8, so the transfer and renewal hypotheses apply forever. Each stage takes finite positive time; the infinite sequence of certified stages proves nonhalting from blank despite the table's real H1→Z edge.

In particular this orbit displays arbitrarily many ones at finite times, which by itself is easy for a nonhalting machine. The content is the explicit **output-to-rank mechanism**, not merely the divergence of the count. For a quantitative comparison, the published M8 bounds concern *final* ones: [M8 source and Coq certificates](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/README.md). Write `f_ω(x)=f_x(x)` in those conventions. The [elementary comparison lemma](https://github.com/mxym/math/blob/6bc9bedb210d91500a0d24920ccd5a305375caf9/research/euclidean-tensor-geometry/busy-beaver/eight-state-prepared-diagonal-relay/README.md#finiteness-and-the-score-comparison) gives `G_s(1)≥8(f_ω(x)+1)−3` if s≥2x+7, x≥13. The first new index `s₁=(M−1)/2` is already above 33. At every later stage `M_i≥G_(s_i)(1)` and `s_(i+1)=(M_i−1)/2`. Thus three such stage outputs suffice for a bank exceeding `f_ω³(13)`. **This is an intermediate bank on an infinite run; it is not a halting-score or runtime record.**

## Reproduce

Run `python3 verify.py` (standard library). It checks the literal blank bootstrap, 640 base/even and 640 odd whole-tape expansions, 300 complete rank transfers with their exact clocks and older dots, 36 small complete calls with left reservoirs, and the first-stage program parse. It does not try to enumerate the huge bank or to infer nonhalting from a time cutoff.
