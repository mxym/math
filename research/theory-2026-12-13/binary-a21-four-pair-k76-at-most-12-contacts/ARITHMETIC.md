# Conditional arithmetic and the three paths of length five

**Implication.** In a length-21 even binary code of size 44 and minimum distance at least ten, assume exactly four pairs have distance twenty and the column energy is 76. Delete the eight paired endpoints to obtain $Z$. Subject to the two local exclusions in LOCAL.md, the number $E$ of **unordered** pairs in $Z$ at distance twelve is at most **12**. Neither energy 76 nor size 44 is excluded by this statement.

The argument below may be checked separately from those searches. The column energy is $K=\sum_{i<j}P_{ij}^2$ for $U^\top U=44I+2P$ where $U$ consists of the sign rows with a constant positive column adjoined.

## 1. Inputs and scope

Call distances 12, 14, 16, 18 in $Z$ contacts, marks, arms and H-pairs respectively. Write $q_v,p_v,\delta_v,\eta_v$ for the corresponding degrees. The H-pairs form a matching, with $h$ endpoints in $H$. Write $W=Z\setminus H$, $w=36-h$. On $W$ the numbers of rows with arm degree 0 through 4 are $i,j,k,t,f$. Call rows of degrees one, two and three leaves, K-rows and cubic rows; the last form $T$. A TT root is a K-row with two cubic neighbours. At cubic $v$ let $l_v$ count arm neighbours of lower degree and $l=\sum_Tl_v$. For $H,T,W\setminus T$ the total mark degrees are $A,x,B$, and total contact degrees $y,u,R$, respectively.

Use **Active slots of five-mark rows: at most 19 contacts at energy 76**, commit 2bf1fae, archive SHA-256 b6e3629b20e116c962215357b28613dca63ba12863d9956a1c484a4c824ec131, with its stated earlier inputs, for the bound $E\le19$ and standard degree and norm preliminaries. In particular $A\le4h$, $p_v\le l_v$ for cubics, and the arm girth is at least six. Each degree-four vertex is unmarked and forms an isolated star, so $j\ge4f$. In ordinary signs, put $a=\frac12\sum_Zv$ and $e=\|a\|^2$. Then
$$
\begin{aligned}
 b&=3i+2j+k-f,\qquad q=2E=y+u+R,\qquad e=92-3b-h-q,\\
 P_*&=A+x+B=44+3b+3h,\qquad b,e\text{ even},\\
 d_v&=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le\|a\|_1\le e .
\end{aligned}
$$
A K-row has at most six marks, a TT root at most five.

Here is the dependency split, since the energies in the earlier papers differ.

* **$E=19,18,17$:** no cubic star tests from the 84-energy lower bound are used. For TT roots with exactly four marks, the clean and single-contact test of Four84 Section 2.2 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc is independent of column energy. With $z$ root contacts and $c$ contacts in the eleven anchors, delete those $z$ exterior neighbours to give $n=25-z,\ Q=E-z-c$. If $z\le22-E$ then $n-Q\ge5+c,\ 2n-Q\ge28+c$. These are the two required thresholds, with the 23-word truncation as in that proof. The original 36 rows supply the completion (the deleted neighbours can be restored). A TT4 root therefore requires $z\ge z_4=23-E$. A TT5 root requires $z\ge z_5=27-E$ by the same energy-independent deletion argument used at dbbb44c, Section 1 (twelve anchors, $n-Q\ge c-2,\ 2n-Q\ge22+c$). Both conclusions also apply at smaller $E$.
* **$E=16,15,14$:** also use the local tests of **Four distance-20 pairs at energy 84: the remaining words need at least 19 contacts**, 79704e48c0362e6cb909b9407c01e3787bf8878d, archive SHA-256 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5, Sections 2.1–2.3 only. There is no transfer of its arithmetic screen, profiles or energy-specific conclusion. Mode 0 there, excluding an unmarked cubic with three cubic neighbours, uses only $E\le16$ and four deleted pairs; the two star84 exclusions, for the degree triples $(2,2,2)$ with three marks and $(3,2,2)$ with two marks, likewise use only $E\le16$. Hence $l_v\ge1$, and $2p_v\le1+l_v$ when no neighbour is a leaf. Thus $l\ge t,\ 2x\le t+l+2j$. For $E\le15$ also use mode 1 there, excluding one mark at a cubic with two cubic neighbours and a third neighbour of degree one or two. Thus with no leaf neighbour $p_v\le l_v-1$. At most $j-4f$ cubic vertices have a leaf neighbour, so $x\le l-t+j-4f$.
* **$E=13$:** the very same inputs continue to apply. The new four inequalities for the 14 rows in Section 4 below use neither the old 84-energy screen nor any unstated 44-word enumeration.

The two local exclusions of LOCAL.md can be used throughout. In fact for $E\le15$ the earlier low tests in Section 2.2 of the cited archive 52061eef… already suffice: six marks with both neighbours of degrees at least two, or five marks with one cubic and the other of degree at least two, were independently excluded on that range.

## 2. A single charge per lower incidence

Put $N=j+2k-4f$ and $r=N-l$. Outside the four-stars, $r$ is the number of incidences on arms joining noncubic rows. Begin the K-row charge at three marks per row. A K-row with one cubic and one K-neighbour has at most four marks by the two local exclusions, and one with two K-neighbours at most five. Their excess can be paid by one unit for each noncubic neighbour.

For any K-row incident with a leaf, use two units on that arm: its own incidence and the leaf incidence. This suffices for a five-mark row. A six-mark row touching a leaf needs at most one extra unit. There are at most $\min(j,r/2)$ such rows, none at $e<8$ by the formula for $d_v$. Only arms of these exceptional rows spend the leaf incidence; no unit is spent twice. Thus the total non-TT excess is at most $r+\min(j,r/2)[e\ge8]$.

For TT roots, a fourth mark costs at least $z_4$ contacts, and a fifth requires at least $z_5$ for the two excess marks together. These options are impossible respectively if $e<2z_4$ or $e<4+2z_5$. With at most $R$ available contact incidences bound the total TT excess by
$$
 J(R)=\max\{0,\lfloor R/z_4\rfloor[e\ge2z_4],\lfloor2R/z_5\rfloor[e\ge4+2z_5]\}.
$$
This follows by using the better of the two rates and then rounding down. With
$$
 L=i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor),
$$
we therefore have
$$
 B\le L+\min\left\{k\min(6,\lfloor(16+e)/4\rfloor),\
 3k+r+\min(j,r/2)[e\ge8]+J(R)\right\}.
$$
Use $J(q)$ before $R$ is known.

### 2.1. Small integer screen

File screen.py tries $E=19,\ldots,13$, all even $h$, all nonnegative class sizes summing to $w$, and $0\le l\le\min(N,3t)$ of the parity of $N$. It uses the preceding totals, upper bounds, and nonnegativity. The only further tests are the following elementary norms. For $m$ rows with product sum $d$ against $a$ and squared row-sum norm bounded above by $U$, require $U\ge0,\ |d|\le me,\ d^2\le eU$. The baseline $m(m+20)$ loses $8D$ per internal pair of defect $D=(\operatorname{dist}-10)/2$. For a degree sum $s$ for one kind of pair in a class and total degree sum $S$ in $Z$, at least $(s-S/2)_+$ pairs are internal. This gives the contact and mark deductions in the script. For $H$ subtract also $16h$ for its pairs, for $W$ use $(3w-b)/2$ arms, for $T$ use $(3t-l)/2$, and for $W\setminus T$ use $(j+2k+4f-l)/2$. Norms for $W$ and $W\setminus T$ use $\sum_Zd_v=2e$ to find their product sums.

There are **54** remaining rows, with no isolates, leaves or degree-four vertices. TABLE.txt lists all of them. The screen here is intentionally different from any larger intermediate test.

|$E$|$h$|$e$|$k$|$t$|$l$|Rows|
|---:|---:|---:|---:|---:|---:|---:|
|17|20|2|12|4|12|5|
|17|16|0|14|6|14|1|
|15|22|4|12|2|6|1|
|14|22|6|12|2|6|10|
|13|22|8|12|2|6|21|
|13|22|8|12|2|4|6|
|13|20|4|14|2|6|10|

## 3. Unit slots and heavy K-rows

**$E=17$.** At $e=0$ each cubic has at most two marks by $d_v=0$, whereas $x=14>2t$. At $e=2$ we have $x=l=12,B=48$, so every cubic has three marks, every K-row four (its cap), and $a$ has two unit slots. In these slots, with signs relative to $a$, each cubic is negative twice by $d_v\le-2$. Each K-row has $d_v\le0$, so is negative in at least one of the two slots. But three K-neighbours of a cubic cannot agree with it on disjoint subsets of these slots.

**$E=13,14,15$.** No K-row can have six marks; a K-row with five, called heavy, has **two K-neighbours** by the local exclusions and the absence of leaves. Thus the heavy count $m\ge B-4k$. There are $s=(2k-l)/2$ K-K arms and at least $(2m-s)_+$ of them are internal to the heavy rows, by counting the $2m$ heavy incidences.

When $e=4$, we have $m\ge6$ and $s\le11$, giving an internal heavy arm. This contradicts the energy-four argument of 2bf1fae, Section 2 (four common negative unit slots; a third heavy row has product at least three with the arm half-sum). When $e=6$, we have $m\ge6$ and $s=9$, giving at least three internal heavy arms. No two can share an endpoint: with six unit slots, each such arm agrees negatively on at least four of them, and with absolute values $2,1,1$ every such arm agrees on all three, whereas incident arm agreement blocks are disjoint. Two disjoint heavy arms and a fifth heavy row contradict the energy-six argument of the same section. These two arguments are local sign facts, independent of the contact count once the listed heavy rows exist.

## 4. The last case: $E=13,\ h=22,\ e=8$

Let $J$ now denote the sum of the heavy rows, not the earlier charging function. Then
$$
 16m^2\le(J\cdot a)^2\le8\|J\|^2
 \le8\{m(m+20)-24(2m-s)_+\}.
$$
For $l=4$ we have $s=10,m\ge8$ since $B=56$, impossible by this inequality. For $l=6$ we have $s=9,m\ge6$ since $B=54$, so necessarily $m=6$. Each of the six other K-rows has exactly four marks. The inequality bounds the internal heavy arm count by three; it is therefore exactly three. Consequently all nine K-K arms touch the heavy set.

Put $V=J+3a$. We have $\|J\|^2\le84$, and with $q_J$ the sum of the contact degrees of the heavy rows,
$$
 \|V\|^2\le84+72+6(-24-2q_J)=12-12q_J .
$$
If $q_J=1$, equality is necessary and all heavy pairs except the three arms are at distance ten. On a heavy row incident with no contact the product with $V$ is then $26-12s_v-12$ where $s_v$ counts heavy neighbours, never zero. Hence $q_J=0$. There is also no internal heavy mark, which would cost sixteen. Thus $\|V\|^2=12$. Since $J$ has even coordinates, at most eight entries of $V$ are odd. The integer inequality $2|n|\le n^2+[n\text{ odd}]$ gives $\|V\|_1\le10$.

A heavy row with no heavy neighbour would have product fourteen with $V$. Hence the three internal heavy arms are a matching. Each heavy has one other neighbour, a four-mark K-row. No four-mark K-row can be TT by Section 1, and all K-K arms touch heavy rows. Thus each of the six four-mark rows has exactly one heavy neighbour and one cubic neighbour. The arm graph is three paths of length five between the two cubics: a path returning to the same cubic would be a pentagon.

Let $L$ be the sum of the six four-mark K-rows. On such a row $v$ with $p'_v$ marks to the heavy set,
$$
 v\cdot V=6-12-8p'_v-6q_v .
$$
The bound ten forces $p'_v=q_v=0$. Hence all nonarm distances within the K-rows involving a heavy row are ten, and $L\cdot V=-36$.

### 4.1. Four short integer certificates

Label the cubic ends 0 and 1. The three paths use the internal labels $(2,3,4,5)$, $(6,7,8,9)$ and $(10,11,12,13)$ in this order from 0. In each group the middle two are heavy. File theta.py enumerates all binary columns on the fourteen rows up to complement with equal-value arm edges a matching; there are 242. Write $z$ for the 91 separation indicators for such a column, in lexicographic pair order, followed by a final one. Summing $z$ over all columns gives the distances followed by 21. Let $b$ be the vector with entries 16 on arms, 10 on nonarms, and final entry 21.

For each objective $F$ below the script supplies integral $w,\lambda$ with $\lambda>0$. It verifies $\lambda F(z)\ge w\cdot z$ on every column. All distance coefficients of $w$ are nonnegative except possibly on the fixed entries (arms and the fixed K-row distances above). Thus $\lambda F(\sum z)\ge w\cdot b$.

|$F$|$\lambda$|$w\cdot b$|
|---|---:|---:|
|Sum of all 92 entries|2|2058|
|Negative distance 01|12|−156|
|Negative distance 04|1|−12|
|Negative distance 05|1|−12|

The first bound is eight above the baseline 1021 after division by two. Hence the internal defect off the arms is at least four. The other three bounds give distances at most 13, 12 and 12, respectively. By path permutations and simultaneous reversal, these cover the cubic-to-cubic, cubic-to-far-heavy and cubic-to-far-four-mark distances. The near heavy row is already at distance ten by the common arm neighbour. Thus no mark is incident within $W$ with either cubic end. Only the two cubics could be in contact within $W$. It follows that at least two marks lie inside the six four-mark K-rows, so $\|L\|^2\le6\cdot26-32=124$.

### 4.2. Final norm contradiction

Write $C$ for the sum of the two cubic rows. Each has exactly two marks by $x=4$ and the star84 cap. Its product with $V$ is $6+3(2-2q_v)=12-6q_v$, so each $q_v\ge1$ and $u\ge2$. We have
$$
 \|L+3V\|^2\le124-216+108=16,\qquad
 (L+3V)\cdot V=0,\qquad \|C\|^2\le44,
$$
$$
 C\cdot V=24-6u,\quad C\cdot L=12-72=-60,\quad
 C\cdot(L+3V)=12-18u .
$$
For $u\ge3$ the absolute value is at least 42, exceeding $\sqrt{44\cdot16}$. For $u=2$ it is 24, while the squared norm of $C$ after projecting off $V$ is at most $44-12^2/12=32$, and $24^2>32\cdot16$. This final contradiction proves the implication.
