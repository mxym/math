# Any fifteen negative sites recover a true 125; at most three completions from fourteen on the fourth branch

Zhang, Yongxian

At **all ranks and all palettes**, any fifteen of the eighteen negative sites of a genuine 125 determine its entire field. Thus all negative shores form a constant-weight 18 code of minimum Hamming distance at least eight. This is different from [five-to-seven positive reconstruction](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c). A set of fourteen prescribed negative sites has at most seven owners at every rank; in the rank-38 fourth branch (no 018 or true 026) it has at most **three** owners, at most **two** if it contains any edge, and at most **one** if it contains five edges. There is no clean-root, common-square, exclusivity, or positive-edge-count assumption.

## Single- and multiple-double shifts

If $Y,V$ are distinct 125s containing our negative pins, let $b$ be each number of private negatives, $t$ its number of private positives, $x,y$ the numbers of positive/negative doubles in $F=Y-V$, $o=x+y$, $d=\|F\|^2=2(t+b+o)$. Always $t\le7$, $x,y\le\min(t,b)$. A single double at $p$ gives, up to sign, $d_p-F$ of charge one and square $d-5$, so $d\ge26$. Here $d_p=(3I-A)e_p$ has square 23, $d_p\cdot F=7F(p)$, and $d_p\cdot d_q=2-7[p\sim q]$ for $p\ne q$. If two same-sign doubles are adjacent their two-station shift of absolute charge two has square $d-20\ge22$. If they are nonadjacent, the shift of charge two (orient positively) has square $d-6$ and value $+1$ at both pivots, forcing $d-6\ge26$. Three same-sign doubles give $d\ge42$: either two are adjacent or three independent stations have sum square 81, and the three-station shift has charge three, square $d-3$, and is positive at all three, requiring $d-3\ge39$. We use $\|L\|^2=11c+\sum_v L_v(L_v+1)$ for an integral field of charge $c\ge0$.

If $b\le4$, initially $d\le38$, so each sign has at most two doubles, giving $d\le30$. The two-station bound then leaves at most one double on either side, so $d\le26$. A crossed pair can only have $(b,t,x,y,d)=(4,7,1,1,26)$. Its two positive shores are independent: in the [joint integral transfer](https://github.com/mxym/math/commit/a622a43e0f88dbecc677c733e1e539627d2ab51c) put $j=11$, $r=2,t=7$. The field $z$ has charge $-1$ and square $29-14e$, so its nonnegative integer weighted internal edge term $e$ vanishes; all positives of each 125 lie on one independent weighted shore.

For $b\le3$ the difference is consequently unit. For half-size $j=t+b$ the neutral minimum is seven. A [Fano difference](https://github.com/mxym/math/commit/5f7b2739de2be6fb02cd50c6b195b894c07077da) has $t=2$ or 3; an ordinary 016 difference has $2\le t\le4$ by the same joint transfer. For $j=9$ its $z$ has charge one and square $101-14(t+e)\ge21$, giving $t\le5$. None can occur with $b\le3$. Only $j=10,t=7,b=3$ remains. Now $z$ has charge zero, square $18-14e$; the neutral minimum forces $e=0$ and $z$ is a true 018 (a double at this norm is impossible). The 020 shores $I,J$ are both independent. On them the positive sets are respectively $I\setminus I_0,J\setminus J_0$ with $|I_0|=|J_0|=3$. The first field’s negative shore consists of $J_0$ and the fifteen common negatives $C$, with exactly three edges since its positive shore is independent. Write $v=e(I_0,J_0)$. Each point in $J_0$ sees four of $I$, and as a negative sees two more positives than negatives. Thus $e(C,J_0)=12-v-6=6-v$ and $3=e(C)+6-v$, so $v\ge3$. But $z=-1$ throughout $I_0\cup J_0$ (on the support the transfer is $z=d_{\rm same}+b_i-1$, with $b_i=0$ at these sites). A true 018 has at most one edge on **each** shore, from its [two-height moment inequality](https://github.com/mxym/math/commit/80fd6797d19270676a11b4aef7adac916893458f). This contradiction proves the fifteen-negative theorem even when true 018 exists.

## Fourteen negatives: physical distances

Fix $C$ of size 14 and $n$ distinct owners $Y_i$. Their four residual negative sets $Q_i$ are pairwise disjoint. Every distance is 14,16,18,20,22, or the unique crossed box 26 above; in particular 24 is impossible even when 018 is present. An edge of distance 14 gives a Fano with the four sites $Q_i$ all negative as viewed from $i$. Two distinct Fanos cannot contain four sites of one common signed shore by the [full Fano pair table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md): support overlaps of size four are a square or one point of each of the four sign cells. Two incident edges using the same line would have the same signed field, since all four sites have sign minus. Thus the distance-14 edges form a **matching at all ranks**.

In the fourth branch the distance-14 and distance-16 edges *together* form a matching. For two incident 016s the inner product would be $(32-d_{jk})/2$, which is at least five or equals three at 26; these values are excluded by the [physical 016 angle restrictions](https://github.com/mxym/math/commit/896dec9c2d4678501ccedda564ccb2cc8e802cb5). Repeated directions again cannot occur. For one Fano and one 016 the same four negatives would be on one 016 shore inside the Fano support. The two physical 016 shores' overlaps with that support differ by at most one and their combined size is at most six, by the necessary [mixed Fano–016 color census](https://github.com/mxym/math/commit/9f2ea1c4745b26af1e49a47b70924bf818c019cf); four on either shore would require seven altogether. Every other distance is at least 20.

## Population and exact integral height prices

Put $a=e(C)$, $h(v)=|N(v)\cap C|$ on the 85 exterior sites, and let $s(v)=\sum_i\eta_i(v)$ for $\eta_i=1_{P_i}-1_{Q_i}$ ($P_i$ the positive shore). Then
$$
\sum h=196-2a,\quad \sum h^2\le560-4a,\quad
\sum s=3n,\quad \sum hs=(28+2a)n,\quad
\sum s^2=11n^2-\sum_{i<j}d_{ij}.
$$
Indeed the global squared height is $560-2a$ by $A^2=12I-A+2J$; deleting $C$ removes at least $2a$. At each $v\in C$, $A\eta_i(v)=2+\deg_C(v)$. The disjoint $Q_i$ imply $s\ge-1$ and when $s=-1$ we have $h\le2$ (the [genuine-source negative-shore classification](../2026-12-27-125-exact-nonunit-triple/) gives components only as isolates, edges or three-vertex paths, so a negative site in a true 125 has at most two negative neighbors).

At any rank the 14-edges are a matching and all other distances are at least 16. Projection on $1,h$ and the distance bound give
$$
\frac9{85}+\frac{(28+2a-3(196-2a)/85)^2}{560-4a-(196-2a)^2/85}
\ \le\ \|s/n\|^2\ \le\ 3+8/n+2\lfloor n/2\rfloor/n^2 .
$$
For $a=0,1,2,3,4,5$ this gives respectively **7,4,3,2,2,1** as upper bounds (a larger family contains a forbidden subfamily). Larger $a$ cannot occur since the full negative shore has at most five edges.

For the stronger fourth-branch result, four sources give $\sum s^2\le68$ by the joint matching and the other distances at least 20. Yet $(s-h+2)(s-h+3)\ge0$ at each integer site gives $\sum s^2\ge74+10a$. Thus there are never four sources. For three, the same distance bound gives $\sum s^2\le45$. The sitewise integer inequality
$$6s^2\ge-10+9h-2h^2-16s+7hs$$
gives $6\sum s^2\ge238+32a$. Any crossed source pair would contribute 26 and the other two distances would sum to at least $14+20$, giving $\sum s^2\le39$. Hence in a triple there is no crossing, and all twelve private negatives have $s=-1$. The stronger sitewise price
$$13s^2\ge-22+21h-5h^2-33s+16hs+2[s=-1]$$
now gives $13\sum s^2\ge517+74a$. For $a\ge1$ this exceeds $13\cdot45$, so every three-owner set $C$ is independent. The first price also forces its distance sum to be at most 58; in particular it really has a 14 or 16 short edge. Both three-source prices are checked directly for all integers $0\le h\le14$, $-1\le s\le3$, omitting only $s=-1,h>2$ as justified above.

Run `python3 -IB verify.py`. No statistical or asymptotic bound is used. This is an actual negative-set list bound; it does not exclude an entire support.