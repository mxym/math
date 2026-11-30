# Two blank-start width-four evaluators with a genuine halt edge

Both machines below are eight-state, two-symbol deterministic machines on a two-way tape. **Both run forever from the standard all-zero tape. Neither improves either Busy Beaver lower bound.** Unlike the [earlier native width-four evaluator](../native-width-four-and-receipt-termination/README.md), each table itself contains a genuine halt transition and retains the width-four nonlinear operation on its blank orbit. We prove exactly what prevents each blank trajectory from using its halt edge. Prepared halts below are separate inputs, not stages of the blank run.

Rows show state A through H, zero instruction then one instruction. An instruction writes, moves, then changes state; Z halts. On blank, the start state is A and the head starts at zero. At `G(m,p;w)` with head $h$, a bank of $m$ adjacent ones ends at $h-p-1$, there are $p$ zeros immediately left of $h$, and $w$ begins at $h$. All other cells are zero except explicitly specified exterior marks.

## 1. A backward sweep leaves three slots outside the evaluator

```text
1RH1RB_0LE0RB_0RD1RG_1RF1RZ_0LF0RA_1LF1LA_1LB0RG_1RC1LH
```

For $p\ge2$, start with G0 B0 E0. Set $k=p-2$. F fills $k$ zeros before the bank. Each nonfinal stripe
`F0^k F1 A1 B1^(k+1) B0 E0` removes one old mark and moves the start of F one cell left in $2p+1$ steps. The last stripe proceeds
`F0^k F1 A0 H1^2 H0 C1 G1^(k+1)`.
If the leftmost old mark is $x$, A writes $x-1$. H crosses the two marked cells $x,x-1$ leftward and writes $x-2$. C preserves $x-1$, and G erases the old tip and scratch. Consequently
```text
G(m,p; 0t) -> G(2,p-1; 0^(m+1) 1t)
head change -m-1; literal steps (2p+1)m+5.
```
The suffix $t$ is untouched. At $p=1$, G0 B0 E1 A0 temporarily clears the old tip and adds the next bank mark. H1 twice, H0 and C1 restore the old tip and start G on the right-hand reserve. G1 erases that reserve and the following $a$ marks. Thus a complete width-one input `0 1^a 0t` adds one to the bank, restores width $1+a$, and advances $a+1$ in $9+a$ ticks. Neither operation reads C0, D0 or D1.

**Native entry.** The first seventeen read slots are
```text
A0 H0 C0 D0 F0 F1 A0 H1 H1 H1 H1 H0 C1 G1 G1 G1 G1.
```
At the resulting G, $h=5$ and support is exactly $\{-1,0\}$, hence $m=2,p=4$. The first complete call ends at tick 36,758 with head 6 and support $[-117,1]$.

**Why the halt is isolated.** D1 is genuine; from A at 0 and the single preloaded mark at 3, A0 H0 C0 D1 really halts in four ticks. But keeping the other fourteen slots fixed, changing C0 or D0 cannot make C0 or D reachable *after an F1* in any trajectory so started. To see this, suppose a first later C0 occurs. The only entry to C in that segment is H0. If H0 followed H1, H0 steps right onto the mark just preserved by H1, yielding C1. Otherwise H0 followed A0 on its right neighbor, and that bit would have to be zero. In the segment A is entered only from F1 or E1. F1 preserves the bit to A's right. E1 is preceded by B0, which wrote the zero A reads. Entry to that B0 from B1 is impossible because B1 erased E's bit. Entry from A1 is impossible because A1 itself must have followed F1 (following E1 would read the zero written by B0), and then B reads the preserved mark. Thus the B0 in question must follow G0, which placed the reserve just to A's right. This again gives H1 rather than a fresh H0. The alleged C0 is impossible. This is an obstruction to patching the two cold slots alone, not to changing the evaluator.

## 2. A forward eraser leaves a different, left-hand guard

```text
1LD1RB_0LE0RB_0LH0RG_1RE1RZ_0LF1RC_1LF1LA_1LB0RG_0RF0RH
```

The nonfinal stripes are identical. The final stripe instead is
`F0^k F1 A0 D0 E1 C1 G1^k`. A0/D0 create $x-1,x-2$ and C1/G1 erase the previous tip and scratch. The same raw tape map takes $(2p+1)m+3$ ticks. At width one the fixed prefix
`G0 B0 E1 C0 H1 H0 F1 A0 D0 E1 C1` adds a bank mark and clears the reserve; G1 erases the next $a$ ones. Warm F1 inspects the reserve; on the startup path the corresponding bit is still zero. Width-one cost is $11+a$.

**Native entry.** The first seventeen read slots are
```text
A0 D0 E1 C0 H1 H0 F0 F0 F0 F1 A0 D0 E1 C1 G1 G1 G1.
```
They leave G at head 3 with support $\{-3,-2\}$ and width 4. The first complete call ends at tick 41,826 with head 4 and support $[-119,-1]$.

**Left guard.** With a separate mark at $x-2$ on entering a high raw step, D1 replaces D0 on its final stripe and really halts after $(2p+1)m-p+3$ ticks, head $x-1$. It retains the $p+2$ marks of the guard, new mark, still-filled scratch and right reserve, plus all untouched right-tail marks. In particular this is not a mechanism for retaining the entire incoming bank. In a prepared input one may place the mark at $x-2N$: before the $N$-th high raw expansion the active left edge is moved left two per expansion and never moved by the width-one leaf. If at least $N$ expansions are executed, the guard first fires at the $N$-th. With clean width four and bank 2, the first complete call makes exactly 58 high raw expansions. Indeed the counts at widths 2 and 3 are $1$ and $m+2$; at width 4 with $m=2$ the three lower call inputs are $2,11,38$, giving $1+(2+2)+(11+2)+(38+2)=58$. So any aligned marker within 116 cells of the first bank's left edge would fire during the first complete call, rather than allow that call to finish. The actual blank startup leaves no such marker, and all subsequent stages are canonical.

## 3. Exact growth and clocks

In both tables the $m+1$ child calls descend by one width. Only the last child has the caller's adjoining receipt; its absorption restores width $p+a$ on an input `0 1^a 0t`, while the first $m$ give $a=0$. The bank output is $J_{p-1}(m)$, with $J_0(m)=m+1$ and $J_{r+1}(m)$ obtained by iterating $J_r$ exactly $m+1$ times from 2. In particular,
```text
J1(m)=m+3,  J2(m)=3m+5,  J3(m)=(9*3^(m+1)-5)/2.
```
At width $p$ the time is $U_p(m)+a$. $U_1$ is 9 or 11 respectively; $U_p$ sums the $m+1$ child clocks, then adds $(2p+1)m+6$ or $(2p+1)m+4$ respectively (the raw overhead and one additional erased receipt). These formulas give the two exact tick counts above. Thereafter, each complete blank call is finite, advances one cell and stays at width four. Induction proves infinite iteration of $J_3$ in both machines. Their intermediate tape marks and clock times are not halt scores or halting runtimes.

Run the independent literal replay:
```sh
python3 verify_backward.py
python3 verify_forward.py
```
