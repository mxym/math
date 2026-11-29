# An endogenous copy-and-spend clock in a blank-tape eight-state machine

This is a nonhalting eight-state, two-symbol machine on the standard all-zero tape. It is not a Busy Beaver lower-bound improvement. No number of marks on its tape is a halting score. The point is the self-generated timer: a reset turns the complete output of one copy phase into a sparse clock, and the machine subsequently spends exactly one token per doubling phase. Unlike the [prepared five-mark feedback construction](../five-mark-nonhalting-feedback-and-finite-left-wall/README.md), the clock here is generated from blank. Unlike the [blank parity-rank relay](../blank-nonhalting-parity-rank-relay/README.md), resetting and counting here reuse isolated bits of the copy ledger rather than the recursion width of a rank evaluator. No priority claim is made.

The start state is A and the initial head position is 0. Each instruction writes the first symbol, moves one cell in the indicated direction, and enters the indicated state.

| State | 0 | 1 |
| --- | --- | --- |
| A | 1LE | 1RB |
| S | 0RX | 1RX |
| E | 0LX | 1LY |
| X | 0RS | 1RP |
| Y | 0LE | 0RP |
| P | 1RB | 1RQ |
| B | 1RA | 0RB |
| Q | 0RP | 0RB |

For even $n\ge2$, $k\ge0$, and integer $L$, the configuration $K(n,k,L)$ consists of:

- a dense interval of $n$ marks ending at $L$;
- a cap `11` at $L+2,L+3$;
- $k$ additional, evenly spaced marks $L-n-1-2j$, $0\le j<k$, and no other marks;
- state Y scanning $L-1$.

**Transition theorem.** Put $m=n/2$. The following are exact whole-tape maps, with all moves counted individually:
$$
\begin{array}{rcll}
K(n,k,L)&\longrightarrow&K(2n+4,k-1,L+n+2)&4m^2+14m+10\quad(k>0),\\
K(n,0,L)&\longrightarrow&K(10,n-1,L+n+9)&4m^2+14m+53.
\end{array}
$$

**Copy stage.** On debit $j=0,\ldots,m-1$, Y erases the earlier of the next pair and places P on the retained anchor $L-2j$. P1/Q0 scan $2j+1$ isolated anchors, then P1/Q1 see the double cap and erase its second mark. B0/A0 append a new double cap two cells farther right. The older cap's first mark is now a new isolated anchor. E1/Y0 repeat to walk back across the new left cap mark and all $2j+2$ isolated anchors. For a nonfinal debit E1 now picks the next pair; on the final debit E0 instead backs to X. The number of moves on debit $j$ is $1+(4j+2)+2+2+(4j+6)+1=8j+14$. The copy phase therefore costs $4m^2+10m$. Write $c=L-n+2$ and $R=L+n+3$. It finishes with isolated marks $c,c+2,\ldots,R-3$, the new cap at $R-1,R$, all old clock marks unchanged, and X at $c-3$.

**Spending.** If $k>0$, the nearest old clock bit is precisely at $c-3$. X1 moves right; P0 and B0 paint both zero cells before the first raw anchor. A1/B0 fills every subsequent spacer, ending at B scanning $R$. This takes $2n+4$ moves from the start of X1. B1 now clears $R$, B0/A0 write the new cap at $R+1,R+2$, and E1/Y0/E1 reach Y at $R-2$, in six moves. The new dense bank includes the nearest clock bit, and only that clock bit is spent. Thus the first map holds.

**Reset.** If $k=0$, X0/S0/X0 cross the three left blanks. S1/X0 read the entire isolated trail without writing any marks. The second cap bit $R$ is scanned in X after $2n+4$ moves. Following this X1 creates a short, more distant dense group and invokes two debits. The exact 33 moves, with positions relative to $R$, are:
```text
X1@0 P0@1 B0@2 A0@3 E1@2 Y1@1 P1@2 Q1@3 B0@4 A0@5
E1@4 Y0@3 E1@2 Y0@1 E1@0 Y1@-1 P1@0 Q0@1 P1@2 Q0@3
P1@4 Q1@5 B0@6 A0@7 E1@6 Y0@5 E1@4 Y0@3 E1@2 Y0@1
E1@0 Y0@-1 E0@-2
```
The last move arrives at X on the existing mark $R-3$. The $n$ original isolated marks are still in place, and the active raw word now has marks at $R,R+2,R+4,R+6,R+7$. X1 accesses the nearest original isolated mark as a clock bit, completing a chain of ten right steps that fills through $R+7$. The usual six-move rearm then results in a dense bank of length 10 ending at $R+6$, with the other $n-1$ original isolated marks as a new left clock. This proves the second map, including its cost $4m^2+10m+(2n+4)+33+10+6$.

**Blank start.** Literal simulation reaches $K(10,1,11)$ at time 78, then $K(24,0,23)$ at time 258. These short starting facts can be verified directly using the table. The theorem applies forever. In particular, composing the reset with all $n-1$ spending phases gives
$$
  n\longmapsto14\cdot2^{n-1}-4
$$
between successive zero-credit configurations; the first post-24 width is 117,440,508. This describes growth without termination, not a score or an exact busy-beaver running time.

**Scope of the left guard.** One spending step reduces $L-n$ by 2. Composing reset with every subsequent spending step increases $L-n$ by 1. In a full zero-credit epoch the leftmost scanned cell is $L-n-1$, reached by the initial copy phase at X; the paid phases do not scan as far left. Hence a fixed marker strictly left of the first such scanned cell cannot suddenly trigger a later epoch without changing these transition rules.

Run `python3 verify_bb8_endogenous_copy_spend.py` to check the entire blank-start configurations, the common raw phase, all 33 reset guard reads, and both full exact maps at 198 translated configurations. The update for all $n,k,L$ rests on the argument above, not the finite checks.
