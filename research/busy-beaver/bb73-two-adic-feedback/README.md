# A seven-state, three-symbol Busy Beaver construction with a 2-adic countdown

**Construction: mxym.** This machine modifies the three-symbol construction [attributed to roromachine14](https://bbchallenge.org/1RB2RC2RE_2LC2RB2LF_1LD1RC2RC_2LD1LD1LA_2LD1RE0RE_1RZ0LA1LB) in the [BusyBeaverWiki table](https://wiki.bbchallenge.org/wiki/Champions#3-Symbol_TMs). The result below is a proved lower bound for an explicit machine, not a claim of leaderboard acceptance or a comparison to any other machine's exact runtime.

## Machine and result

Start in state A on a doubly infinite zero tape. Each instruction writes, moves one cell and enters its next state; Z halts. The columns are 0, 1, 2, and the rows are A through G.

~~~text
2LG1RC0RE_1LA2RB2LF_1LD1RC2RC_2LD1LD1LG_2LD1RE0RE_1RZ0LG1LB_1RB2RC2RE
~~~

The machine halts. Put \(W=10\uparrow\uparrow\uparrow\uparrow 6\) in Knuth's notation. Its runtime \(S\) and number \(\Sigma\) of nonzero cells at halt satisfy
\[
 S\ge\Sigma> f_{\omega+1}(W).
\]
Use the [BusyBeaverWiki hierarchy convention](https://wiki.bbchallenge.org/wiki/Fast-Growing_Hierarchy): \(f_0(x)=x+1\), \(f_{j+1}(x)=f_j^x(x)\), \(f_\omega(x)=f_x(x)\), and \(f_{\omega+1}(x)=f_\omega^x(x)\). Exponents on functions denote iteration. The bound stated here does not require the larger seed suggested in the original draft.

## 1. Boot and core rewrites

The blank-tape replay reaches \(2\,1^5\,2\,1\,2^4\,1^2[E0]\) at step 129. Unshown cells are zero. The head is at coordinate 11 if the initial coordinate is 0; there are six twos.

Let \(X\) be an unchanged left context. To process \(X1\,2^k1^n[E0]\), apply the following sweep. In a tape with suffix \(2^t1^b0^p[E0]\), E0 writes 2; D0 turns the \(p\) padding zeros into twos; D1 crosses the bank of ones; D2 changes the rightmost of the \(t\) twos to 1. If \(t>1\), G2 leaves the next 2 unchanged and enters E just to its right. E1 crosses the enlarged bank; E2 erases the \(p+1\) terminal twos, returning to E0 with suffix \(2^{t-1}1^{b+1}0^{p+1}[E0]\). For the last sweep, \(t=1\), the initial 1 to the left is instead read in G. At that point the suffix is \(X[G1]1^{n+k}2^k\).

G1 writes 2 and C scans to the right blank, where C0 writes 1. D2 converts the last 2 to 1. For \(k\ge2\), G2 preserves the penultimate 2, and E1 crosses the two new ones, giving
\[
 X1\,2^k1^n[E0]\ \longrightarrow\ X2\,1^{n+k}\,2^{k-1}1^2[E0].
\]
For \(k=1\), the first C0/D2 turnaround leaves \(X2\) followed by \(n+1\) ones, with G at the last of those ones and two ones to its right. A G1/C1/C0/D1/D2 shuttle trades one of the ones from the left of the moving boundary for two ones to its right. After \(n+1\) shuttles G reads the fixed 2, and G2/E1 return to E0. Thus
\[
 X1\,2\,1^n[E0]\ \longrightarrow\ X2\,1^{2n+4}[E0].
\]
Neither rewrite accesses a cell of \(X\).

Define \(L_j(n)\) by the fully cleared result \(X1\,2^j1^n[E0]\to X2^j1^{L_j(n)}[E0]\). The two rewrites give
\[
 L_1(n)=2n+4,\qquad L_j(n)=L_{j-1}^{n+j}(2)\quad(j\ge2).
\]
This is an induction on \(j\). A finite nonzero word with \(k\) twos, ending in a bank of ones, is cleared by repeatedly taking the rightmost 1 that has a 2 to its right and applying the fully cleared rewrite. Each such operation reduces the number of ones lying before the last 2 by exactly one. Normalization is therefore finite and preserves \(k\). In particular the boot normalizes to \(2^6 1^{N_0}[E0]\), with
\[
 N_0=L_5^5(L_4(2)).
\]

## 2. Feedback and exact terminal score

From \(2^k1^N[E0]\) with \(N\) positive and even, the same sweep reaches \([G0]1^{N+k}2^k\). G0 writes 1; B1 turns the \(N+k\) ones into twos, and B2 turns left onto the final converted cell in F. There are \(N+k-1\) twos to the left of this head, preceded by the initial 1, and \(k\) twos on the right.

F2/B2 perform the local two-step rewrite \(x2[F2]U\to[F\,x]21U\), affecting nothing else. If \(k\) is odd, this reaches the left window \(1[F2]2U\). The seven transitions F2, B1, B1, B2, F2, B2, F0 halt, adding exactly one nonzero cell and preserving the suffix beyond the displayed 2. The halt score is \(N+2k+2\).

If \(k\) is even, the loop reaches the left window \([F1]U\), where \(U=(21)^{(N+k)/2}2^k\). F1, G0, B0, A1, C1 give \(11[C\,u]U'\) where \(U=uU'\). C then scans this suffix without changing it. At the right edge, C0/D2/G2/E1/E1 turn the last two twos and blank into \(211[E0]\). The next word and its twos count are
\[
 11(21)^{(N+k)/2}2^{k-1}11[E0],\qquad k'=\frac N2+\frac{3k}{2}-1 .
\]
The next clearing retains \(k'\). All the displayed phases thus apply uniformly, not just to the tested small examples.

## 3. Countdown along the actual trajectory

Write \(N_i\) for the bank after clearing round \(i\), \(k_i\) for its number of twos, and \(V_i=v_2(N_i+4)\). All \(N_i\) are even. Since \(L_2(n)=3\cdot2^{n+3}-4\), one has \(v_2(L_2(n)+4)=n+3\). In general \(L_j(y)\ge y+2\); for \(j>2\), the argument of the last inner call in \(L_j(n)\) is at least \(n\). Induction therefore gives \(v_2(L_j(n)+4)\ge n+3\) for \(j\ge2\).

For \(i\ge1\) the feedback word starts with \(11\). Once the inner ones have cleared, those two leftmost ones are processed successively by \(L_{k_i}\). Thus \(N_i\ge L_{k_i}^2(2)\), and the argument of the last \(L_{k_i}\) is at least \(L_{k_i}(2)\ge k_i\). Consequently \(V_i\ge k_i+3\). In particular this is a bound for the real tape orbit, not an assumption about the sequence \(N_i\).

Because \(k_0=6\), \(k_1-6=(N_0+4)/2\) and \(v_2(k_1-6)=V_0-1\). Here \(k_1>V_0\); subsequent \(k_i\) increase whenever feedback occurs, since \(N_i\ge L_{k_i}^2(2)\). For an even \(k_i>6\) the feedback law reads
\[
 k_{i+1}-6=\frac{N_i+4}{2}+\frac{3(k_i-6)}2 .
\]
The first summand has valuation \(V_i-1\ge k_i+2>V_0\), while the second has valuation \(v_2(k_i-6)-1\). They cannot cancel at the lower valuation. Thus \(v_2(k_i-6)=V_0-i\) for \(1\le i\le V_0\). The first odd parameter is \(k_{V_0}\); after clearing that round, F0 halts.

## 4. Quantitative bound

For all \(j\ge1\), \(L_j(2x)\ge2f_j(x)\). The base is \(L_1(2x)=4x+4\). In the induction step \(L_{j+1}(2x)\) has at least \(2x\) inner calls: the first \(x\) reach \(2x\), and the next \(x\) dominate the \(x\) iterates of \(f_j\) with the factor of two preserved. Since \(j\ge3\) leaves at least \(2x\) calls *before* the final inner call in \(L_j(2x)\), this also proves \(v_2(L_j(2x)+4)\ge 2f_j(x)+3\) for \(j\ge3\), using the valuation bound on the final call's argument.

All \(L_j\) are increasing. In particular \(L_4(2)=L_3^6(2)\ge14\), so the input to the final \(L_5\) in \(N_0\) is at least 12. It follows that \(V_0\ge2f_5(6)+3>2W\). For the last comparison, \(f_3(x)>10\uparrow\uparrow x\) for \(x\ge4\), so its iteration implies \(f_4(x)>10\uparrow\uparrow\uparrow x\) for \(x\ge4\); iterating \(f_4\) in turn gives \(f_5(6)>10\uparrow\uparrow\uparrow\uparrow6\). Indeed \(f_2(x)=x2^x\ge64>4\cdot10\) for \(x\ge4\); the remaining \(x-1\) iterates preserve a factor-4 lead over base-10 tetration because \(f_2(z)\ge2^z\) and \(2^{4y}>4\cdot10^y\) for \(y\ge3\). Knuth recursion and an initial iterate exceeding 10 then give the next two comparisons.

Put \(x_i=\lfloor k_i/2\rfloor\) for \(i\ge1\). Then \(x_1\ge 2^{V_0-2}\ge W\). In each later clearing \(L_{k_i}(2)\) first reaches \(2x_i\) in at most \(x_i\) inner calls and then reaches at least \(2 f_{k_i-1}(x_i)\ge2 f_\omega(x_i)\) in one more. The second \(L_{k_i}\) call implies \(N_i\ge4f_\omega(x_i)+4\) because \(L_j(y)\ge2y+4\) for all \(j\ge1\) (for \(j\ge2\), apply the lower increment 2 to each inner iteration from 2). Thus \(x_{i+1}> f_\omega(x_i)\) at every feedback; the terminal score also exceeds \(f_\omega(x_{V_0})\). There are more than \(W\) such iterates available. This proves the stated lower bound on \(\Sigma\); the inequality \(S\ge\Sigma\) holds because at most one blank cell can be filled per step.

## Reproduction

Run `node verify_bb73.mjs` (Node.js 18+). This independent finite verifier checks the exact boot, 1,740 core windows, 480 outer cases (including the terminal counts), and five small valuation examples. The general sweep, valuation and growth arguments above are what prove the unbounded result; the script does not attempt to simulate the full orbit.
