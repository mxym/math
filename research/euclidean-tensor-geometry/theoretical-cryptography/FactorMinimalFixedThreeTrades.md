# What the all-plus full-bank compiler needs to program

The all-plus programmable construction in [FactorAllPlusRecurrentBanks.md](FactorAllPlusRecurrentBanks.md) uses two kinds of non-clock control:

1. A balanced six-wire phase trade chooses **two different complete first banks** $M,B$ followed by the same compatible bank $C$, or the corresponding reverse-order pairs. It forms $G_{M,C}^{-1}G_{B,C}$ or $G_{C,M}G_{C,B}^{-1}$. The full banks $M,B$ agree on spectators and still share the two internal physical pairs in the local trade $(abc),(a'uv)\leftrightarrow(a'bc),(auv)$. They therefore **cannot both appear** in a pair-linear three-bank cycle; every pair of distinct bank colors in that cycle is adjacent somewhere. The compiler also chooses the active six-wire set differently for each logical gate.
2. At a gadget transition it synthesizes a new pair of bridge matchings using the previous and next bank as constraints. The existence proof does not supply a fixed set of three matching patterns for these bridges.

The first syntactic distinction cannot be avoided on the smallest device simply by making the individual trade a much longer run of the same fixed clock. The following gives a precise operator-norm obstruction to that one adaptation.

## Minimal fixed-three statement

On nine wires, let $A_0,A_1,A_2$ be complete triple matchings, with no common physical pair between any two. Run the single fixed cycle $A_0,A_1,A_2,A_0,\ldots$ continuously, with first phase arbitrary. Each bank is $U_j=KD_{A_j}$, where $K=H^{\otimes9}$. No operations can be inserted and only the start phase and duration can be chosen.

A **bare balanced trade** $V$ chooses any six distinct wires, and on them two distinct perfect matchings into two triples. $V$ is the product of their two cubic phases, either in the physical Z basis (diagonal) or conjugated by $K$ (physical X basis). It is the identity on the other three wires.

For **every** such fixed triple, every bare balanced trade, every start phase and length, and any irrelevant global phase $\omega$, the clock operator $F$ satisfies
\[
 \|V-\omega F\| \ \ge\ \sqrt{167}/32\ >\ 0.4 .
\]
This is a bound for full operators, not just an unsuccessful word search with a length cutoff. It applies also if the length is restricted to even. It does not say that a different encoding cannot realize a useful operation on a *particular reachable input*, or that a larger programmed fixed-three instance cannot encode a computation.

Nine is the first possible width: a triple of one bank must meet three different triples of an adjacent pair-linear bank. At width nine every triple of one bank meets every triple of the other in exactly one wire. Relabel the first two banks as rows and columns of a $3\times3$ grid. The third bank is then precisely the three symbol classes of a Latin square. There is one Latin square of order three up to row, column and symbol permutations: fix the first row and first column to $0,1,2$; the second row must be $1,2,0$, forcing the third. We can therefore take rows, columns, and the three diagonals $i+j$ modulo 3 as the canonical ordered triple. Wire relabeling commutes with $K$ and preserves the trade class.

## The finite exact certificate

For a start phase $p$, let $T=U_{p+2}U_{p+1}U_p$ be its period, indices modulo 3, and $L_r$ the prefix of $r$ banks for $0\le r<3$. Then $F=L_rT^k$ for duration $3k+r$, and $L_r^\top \omega F$ commutes with $T$. Set $A=L_r^\top V$. For the unit computational vector $e_0=|0^9\rangle$,
\[
 \|V-\omega F\|=\|A-\omega T^k\|
 \ \ge\ \tfrac12\|[A,T]e_0\|,
\]
by subtracting the commuting operator and applying the triangle inequality and $\|T\|=1$. In particular this need not inspect any large power of the period. The use of $e_0$ here is just an operator-norm witness; it does **not** assume that $e_0$ can be prepared by the all-plus architecture.

There are $\binom96\binom{10}{2}=3{,}780$ choices of support and trade. In the certificate, each satisfying canonical trade contributes integer Walsh numerators for $L_r^\top V T e_0$ and $T L_r^\top V e_0$. A full raw Walsh has normalization $\sqrt{512}$; if $\epsilon=0,1$ for Z and X trade, the common squared denominator of these two numerators is $512^{3+r+2\epsilon}$. The minima of the resulting exact squared witness norms over all trade choices are:

| Leftover $r$ | Z trade | X trade |
|---:|---:|---:|
| 0 | $167/256$ | $11/16$ |
| 1 | $285/256$ | $39/32$ |
| 2 | $285/256$ | $73/64$ |

The three start phases have the same minima: the permutation $(i,j)\mapsto(-i-j,i)$ cyclically permutes the three matchings and fixes $e_0$. To verify the table with the included zero-dependency script, use the 18 permutations $(i,j)\mapsto(a i+b,a j+c)$ for $a\in\{1,2\}$ and $b,c\in\mathbb F_3$ that preserve the ordered matchings. They also fix $e_0$. The script partitions all 3,780 choices into 228 orbits, computes the six rational minima on representatives, and independently rechecks the minima witnesses with a literal Walsh sum rather than the fast butterfly. One can call option **verify(fast=False)** for the complete enumeration without orbit reduction. The minimum $167/256$ gives the asserted clock distance.

This closes an **exact minimal fixed-three emulation test for the programmable primitive**. It does not lower-bound the error of a final bit on the all-plus state. In particular it rules out replacing the selectable trades by a bare unrestricted operator implemented through timing on the minimum fixed-three device. It does not rule out large fixed-three schedules, gates realized only on an encoded subspace, or a construction where the logical program itself is written into a larger static triple. Neither frozen 15/16 nor 18/10 state is used.
