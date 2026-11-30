# A blank-tape eight-state machine with a finite self-written clock

This is a standard eight-state, two-symbol machine, started in A on an all-zero tape. It **halts in 532,615 transitions with exactly 636 cells marked 1**. It does not improve a known Busy Beaver bound. The point is that the machine itself writes the clock, repeatedly consumes part of it while growing a separate data block, and constructs its own terminal marker on exhaustion. The exact parameterized rules below also apply to prepared tapes; those are not separate blank-tape results.

The tape extends in both directions. Each instruction gives the written bit, direction and next state; Z is a halt after the indicated movement.

| State | Reads 0 | Reads 1 |
| --- | --- | --- |
| A | 1RS | 1RB |
| S | 0RP | 1RZ |
| E | 1LX | 1LY |
| X | 0RQ | 1LQ |
| Y | 0LE | 0RP |
| P | 1LY | 1RS |
| B | 1RA | 1RB |
| Q | 0LA | 1RX |

## Configurations and exact rules

For even $n\ge2$, $k,b\ge0$, denote the following entire configuration by $K(n,k,b,L)$:
- Y scans cell $L-1$; the data block consists of $n$ consecutive ones ending at $L$.
- The $k$ clock marks are at $L-n-1-2j$ for $0\le j<k$.
- There are $b+1$ right-side isolated marks at $L+2+2j$ for $0\le j\le b$. Every unlisted cell is zero.

Put $m=n/2$, $c=L-n+2$ and $R=L+n+2b+2$.

| Incoming clock | Exact outcome | Literal transitions |
| --- | --- | --- |
| $k\ge2$ | $K(2n+2b+8,k-2,0,R+2)$ | $4m^2+(12+4b)m+2b+14$ |
| $k=0$ | $K(2,n+b+1,0,R+1)$ | $4m^2+(12+4b)m+2b+11$ |
| $k=1$ | True halt, head $c-1$, exactly $n+b+4$ ones | $4m^2+(8+4b)m+6$ |

Every configuration in this family halts. A positive clock loses two marks on each growth phase. An empty clock is rebuilt with $n+b+1$ marks; after any growth phase $b=0$, so such a rebuild gives an **odd** clock and the next clock exhaustion reaches $k=1$ rather than zero. An initially empty clock with odd $b$ can require one additional rebuild.

## Proof of the rules

**Common copy phase.** On debit $j=0,\ldots,m-1$, Y1 erases the earlier member of the next data pair, sending P onto the retained mark. P1/S0 scan $2j+b+2$ isolated marks with their intervening spacer cells; P0 detects the second blank and appends one new isolated right mark two cells beyond the old end. Y0 crosses the first spacer backwards, then E1/Y0 cross the same $2j+b+2$ old isolated marks in reverse. The next E1 selects the next data pair, or the final E0 writes a new guard at $c-2$ and moves left to X at $c-3$. Each debit costs $8j+4b+12$ moves, including that last E transition. Thus the common phase takes $4m^2+(8+4b)m$ moves, preserves the old clock, and leaves isolated marks $c,c+2,\ldots,R$ and the new mark $c-2$.

**Spending two marks.** If $k\ge2$, X1 and Q0 go left twice, to A on the second clock mark $c-5$. A1/B0 fill the gap $c-4$, preserving the closest clock mark at $c-3$. The already painted guard at $c-2$ is crossed in B1, then B0 paints $c-1$. This reaches A at $c$ in seven moves from X. A1/B0 fill all subsequent spacers and one final cell $R+1$, arriving at A0 on $R+2$ after another $2n+2b+2$ moves. A0 paints $R+2$, S0 skips $R+3$, and P0 paints $R+4$. Y0/E1 then return Y to $R+1$: five more moves. The data block is now the full interval $[c-5,R+2]$, the old outer clock is unchanged, and only $R+4$ is the right-side mark.

**Rebuilding an empty clock.** If $k=0$, X0/Q1 pass over the isolated raw marks without changing any of them, until Q0 at $R+2$. This takes $2n+2b+5$ moves from X. Q0 takes A to $R+1$, where it paints a mark adjacent to the old last singleton $R$. S0/P0 place the new right cap at $R+3$; Y0/E1 put Y on $R$. These six moves leave a new two-mark data block $[R,R+1]$ and a clock consisting of every old isolated mark before $R$, a total of $n+b+1$. No extra mark is supplied from outside the tape.

**Last mark.** If $k=1$, the two left checks X1/Q0 reach A0 at $c-5$, rather than A1. A0 writes a 1 and moves right; S0 preserves the gap at $c-4$. P1 preserves the last clock mark at $c-3$ and enters S on the guard at $c-2$ that E0 just wrote. These two adjacent marks are a terminal type; S1 really halts. From X this takes exactly six transitions. The final tape consists of the three marks $c-5,c-3,c-2$ and the isolated raw marks $c,c+2,\ldots,R$. In particular the result counts actual retained ones, not an earlier dense population.

## The actual all-zero orbit

Literal initialization reaches $K(2,2,0,3)$ at time 20. The exact subsequent milestones are:

| Time | Data width | Clock marks | Data right edge |
| ---: | ---: | ---: | ---: |
| 20 | 2 | 2 | 3 |
| 50 | 12 | 0 | 9 |
| 277 | 2 | 13 | 24 |
| 307 | 12 | 11 | 30 |
| 537 | 32 | 9 | 46 |
| 1,767 | 72 | 7 | 82 |
| 7,397 | 152 | 5 | 158 |
| 31,427 | 312 | 3 | 314 |
| 130,657 | 632 | 1 | 630 |

The final call takes 401,958 additional transitions and leaves exactly the marks $\{-5,-3,-2\}\cup\{0,2,\ldots,1264\}$, with final head at $-1$.

For a **prepared** starting $K(n,2j+1,0,L)$, the positive phases give the exact final score $(n+8)2^j-4$. This identity does not say that an arbitrary choice of $j$ can be manufactured from a standard blank tape. The blank orbit above has no freely chosen parameters.

This differs from the [blank copy-and-spend clock that renews indefinitely](../endogenous-copy-and-spend-clock/README.md) and the [prepared two-level countdown](../eight-state-finite-two-level-countdown/README.md): the former does not halt, and the latter has its substantial timer on a prepared tape. Here the paired clock and its last-mark terminal are both reached from blank in one table. No priority claim is made.

**Reproduce:** run `python3 verify.py`. The standard-library verifier checks the whole-tape macro outcomes in 1,512 translated finite cases and independently follows all 532,615 individual instructions of the blank run, comparing all checkpoints and the final support.
