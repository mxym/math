# Fourth-power windows for holes in Hofstadter's consecutive-sum sequence

Research note, 2026-12-01. Author-side proof checks and integer checks below; not externally refereed.

Let $a_1=1,a_2=2$, and for $j\ge3$ let $a_j$ be the least integer greater than $a_{j-1}$ that is a sum of at least two consecutive earlier terms. Put $\mathcal A=\{a_j:j\ge1\}$ and $H(X)=\#([1,X]\cap(\mathbb Z\setminus\mathcal A))$. All logarithms without a displayed base are natural.

**Theorem 1.** For every integer $T\ge3$, the interval $[T,2T^4]$ contains an integer outside $\mathcal A$. In particular,
$$
H(X)\ge \frac{\log\log X}{\log 4}-O(1)
\quad\text{and}\quad
a_j-j\ge \frac{\log\log j}{\log 4}-O(1).
$$
This strengthens the $\log20$ denominator in Quanyu Tang's published lower bound and uses only the gap between integer squares. It does not determine the order of $a_j-j$.

**Theorem 2.** For every sufficiently large integer $T$, there is a set $F\subseteq[3,T-1]\cap\mathbb Z$ with $|F|=O(\log T)$ such that **every** power of two in
$$
[\,1250T^2,\ T^4/1280000\,]
$$
is a sum of at least two consecutive members of $\mathbb N\setminus F$, in its increasing order. Both parities of the exponent are covered. This is an obstruction for tests based just on representing powers of two with an arbitrary prefix below $T$. The constructed set is not required to be the Hofstadter sequence. In particular Theorem 2 is not a matching lower bound for the gap between actual holes, and does not rule out using the greedy constraints or markers outside the displayed range.

## 1. An elementary square obstruction

A sum of $\ell\ge2$ consecutive positive integers starting at $u$ equals $\ell(2u+\ell-1)/2$ and cannot be a power of two: if $\ell$ is odd then $\ell\ge3$ is an odd divisor, and if $\ell$ is even the odd factor $2u+\ell-1\ge3$ divides the sum.

Suppose all the integers of $[T,2T^4]$ are in $\mathcal A$. Choose the smallest power $M=2^r>T^4/2$ with $r$ odd. Consecutive such powers have ratio $4$, so $M\le2T^4$. Thus $M\in\mathcal A$. Its representation as a sum of consecutive terms cannot start at or beyond $T$: up to its last summand, which is less than $M$, the terms would be consecutive positive integers. It cannot finish before $T$, since even the sum of all positive integers below $T$ is $T(T-1)/2<M$.

Consequently the representation is a suffix of the terms below $T$, with sum $C$, followed by the interval $[T,v]$ for some integer $v$. We have $0\le C\le T(T-1)/2$, and
$$
M=C+\frac{v(v+1)-T(T-1)}2,\qquad
(2v+1)^2-8M=4T(T-1)+1-8C\in[1,4T(T-1)+1].
$$
Because $r$ is odd, $W=\sqrt{8M}=2^{(r+3)/2}$ is an integer. A positive difference between $(2v+1)^2$ and $W^2$ is at least $2W+1>4T^2+1$, contrary to the displayed bound.

List the missing integers in increasing order as $h_1<h_2<\cdots$; they are infinite by the window result. Here $h_1=4$. Apply the window result to $T=h_i+1$ to get $h_{i+1}\le2(h_i+1)^4$. For $x_i=h_i+1$ this implies $x_{i+1}\le3x_i^4$, so $\log x_i\le(\log x_1+\frac13\log 3)4^{i-1}$. If $j=H(X)$, use $X<h_{j+1}$ to get the first claimed inequality. The second follows from $a_j-j=H(a_j)$ and $a_j\ge j$.

## 2. A prefix that admits all powers in the intermediate window

For a power $w=2^r$ in the stated window, set
$$
U=(80000w)^{1/4},\qquad V=\sqrt{2w}=U^2/200,\qquad v=\lfloor V\rfloor+100.
$$
Thus $100\sqrt T\le U\le T/2$, and $v>T$. Neighboring values of $U$ have ratio $2^{1/4}$, regardless of the parity of $r$. Process the powers in decreasing order of $U$; at each step we choose at most nine new holes. Write $S$ for the sum of all previously chosen holes, and
$$
M=\binom{v+1}{2}-w,\qquad R=M-S.
$$
The new block will start at a positive integer $x$, and the new holes will all be strictly above $x$. The needed equation is
$$
\binom{x}{2}+\text{(sum of new holes)}=R. \tag{1}
$$

Here are the quantitative invariants. Put $b=\lfloor (57/50)U\rfloor$. We will choose our new holes in $[x+1,b]$, with $x\ge0.99U$. This will ensure that all holes are below $T$ and every earlier start is strictly above the new holes: for an earlier scale $U'\ge2^{1/4}U$ we have $0.99U'>(57/50)U$. It also puts all earlier holes above the current chosen interval, because every earlier hole is above its own start. The sum of previously chosen holes is bounded by
$$
S\le \frac{9(57/50)(T/2)}{1-2^{-1/4}}<34T.
$$
Writing $c=v-V\in(99,100]$, we have $2M=(2c+1)V+c(c+1)$. Therefore
$$
(199/200)U^2\le 2M\le (201/200)U^2+10100,\qquad
2R\ge 0.9882 U^2
$$
by $U^2\ge10000T$. In particular $R$ is positive. Let $z$ be the largest integer with $\binom z2\le R$, and set $x=z-9$. The inequalities $\sqrt{2R}-1\le z\le\sqrt{2R}+1$ give $x\ge0.99U$, $z\le1.01U$ for all sufficiently large $T$, uniformly over the window. Thus the proposed interval is long enough, and the separation invariant is satisfied.

It remains to solve (1) with distinct hole values. The required sum $D=R-\binom{x}{2}$ satisfies
$$
9z-45\le D\le10z-46,
$$
since $\binom z2-\binom{z-9}2=9z-45$ and $0\le R-\binom z2\le z-1$. The sums of $k$ distinct integers of $[x+1,b]$ fill the entire interval from the sum of the smallest $k$ to the sum of the largest $k$. Indeed, starting from the smallest $k$, distribute an increment as evenly as possible across them, giving the one-unit surplus increments to the largest entries.

For $k=8,9$ those intervals are
$$
[8z-36,\,8b-28]\qquad\text{and}\qquad[9z-36,\,9b-36].
$$
Their union covers $[9z-45,10z-46]$ for large $T$. The first lower endpoint is at most $9z-45$; its upper endpoint is at least $9.12U-36$, which exceeds the second lower endpoint $9z-36\le9.09U-36$. The second upper endpoint is at least $10.26U-45>10z-46$. Choose $8$ or $9$ distinct new holes giving sum $D$.

All prior holes are between $x$ and $v$, and the new holes are too. Later holes lie strictly below $x$ by the scale separation. Neither $x$ nor $v$ is deleted, and the block has at least two terms because it contains $[T,v]$ with $v>T$. Consequently the consecutive block of remaining integers from $x$ to $v$ has sum $\binom{v+1}{2}-\binom{x}{2}-S-D=w$, as required. Deleting at most nine integers per displayed power and using the geometric spacing gives the stated $O(\log T)$ bound.

## 3. Attribution and checks

The sequence is attributed to Douglas Hofstadter in [Erdős, *Problems and results on combinatorial number theory III* (1977), p. 71](https://www.renyi.hu/~p_erdos/1977-27.pdf); it is [OEIS A005243](https://oeis.org/A005243) and the subject of [Erdős problem #423](https://www.erdosproblems.com/423). In [Tang, *The Hofstadter Consecutive-Sum Sequence Omits Infinitely Many Positive Integers*, J. Integer Sequences 29 (2026), Article 26.6.1, arXiv v3](https://arxiv.org/pdf/2603.09939v3), Theorem 4 proves that infinitely many numbers are omitted, and Theorem 5 uses a Beukers bound and exponent $20$ to quantify the result. Tang's Lemma 14 supplies the same cross-plateau square reduction. Here restricting the test powers to odd $r$ in Theorem 1 turns the main term into an exact square; no external Diophantine estimate is needed. [Bolan's separate note](https://github.com/mjtb49/HofstaderUlam/blob/main/HofstaderUlamSequence.pdf) also proves infinitely many omissions using many powers of two; the bibliographic [account of that argument](https://erdosproblems.ai/wiki/problems/integer_sequences/E0423/claims/2026_01_15_bolan) records the exponential window $[N,2^{3N+2}]$.

As finite side checks, the greedy membership relation was enumerated through $20000$, including all eight fourth-power windows with starting integer $T\ge3$ lying inside that bound. Theorem 2 was also checked with integer square roots and triangular-number differences at 134 values of $T$ (decimal powers from $10^5$ through $10^{50}$, and $2^j+2j+1$ for $16\le j\le103$), verifying 14,743 represented powers against the final sets of holes. These checks are not needed in either proof.
