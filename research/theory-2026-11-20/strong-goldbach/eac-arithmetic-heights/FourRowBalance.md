# A four-row bound for balanced components of arbitrary size

**Theorem 14 (conditional).** Assume the rational $abc$ inequality, for instance [OpenAI, *The abc conjecture*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138). Fix $\eta>0$. Use the notation for an EAC from [MovingHalf](MovingHalf.md), taking the smallest $s=\lceil k/2\rceil$ of its $k$ labels as $P$. In particular, $U_x=N-x$, $B=\max P$, $F=\prod_{p\in P}p$, and
$$
 b_x=\prod_{\substack{p\in P\\p\mid U_x}}p,\qquad
 J_t=\max_{1\le |I|\le t}\operatorname{lcm}_{x\in I}b_x .
$$
Each distinct prime in a union of rows is counted only once. Suppose
$$
                      B J_3^2 J_4\le N^{1-\eta}.                \tag{1}
$$
For all sufficiently large $N$ depending only on $\eta$, necessarily $k=2s$, $s\ge2$. There is a positive even integer $h$ such that, writing $W=hN+1$ and $v_p=hp+1$,
$$
 \operatorname{rad}(W)=F,\quad v_p\mid W,\quad
 R_p=\frac{W/v_p-1}{h},\quad U_p=v_pR_p,\quad U_{R_p}=pW/v_p.     \tag{2}
$$
The $R_p$ are exactly the other $s$ prime labels, each larger than $\sqrt N$. Every $U_{R_p}$ uses only $P$. Any set of at most four such rows has a common prime divisor. At least $k-1$ rows are mixed, and $J_2=J_3=J_4=F$.

Two convenient sufficient conditions for (1), each with an arbitrary fixed $\epsilon>0$, are
$$
   F\le N^{1/4-\epsilon}
   \qquad\text{or}\qquad
   \max_x b_x\le N^{1/11-\epsilon}.                              \tag{3}
$$
Indeed $B\le J_1$ since every label occurs, $J_4\le F$, and $J_t\le J_1^t$. This improves the exponent $1/20$ of [Theorem 4](MovingHalf.md) for sufficiently large centers. The earlier result supplies its own explicit cutoff.

**Consequence for the score.** For the [formal systems](CoprimeModels.md) use pairwise coprime odd labels greater than 1, unit conditions, closed monomial rows of degree at least two, and strong connectivity. Define $b_x$ using each small label occurring in the row once, regardless of its multiplicity. If (1) holds at sufficiently large $N$ and *any* necessary condition above on row structure or sizes fails, some label is composite. With [the local functional rules of Theorem 6](PrimeTensor.md), this implies $S\ge1$. This is a restricted lower bound. The test leaves open the case of (2) with all $R_p$ prime, and the range where (1) fails.

## 1. Height bookkeeping

Assume there is a sequence of violations with $N\to\infty$. Neither $k$ nor the sets of labels need be fixed. Write $w(T)=\lim\log T/\log N$ using further subsequences for the bounded number of quantities in any argument. Universal estimates on a varying set follow by choosing an offending element on each member of a subsequence. Put
$$
 \beta=w(B),\quad A=w(J_2),\quad L=w(J_3),\quad M=w(J_4).
$$
Then
$$
        0\le\beta\le A\le L\le M,\qquad M+2L+\beta<1.           \tag{4}
$$
In particular $A<1/3$, $2(A+\beta)<1$, $3L+\beta<1$ and $1-M-L>L+\beta$.

We use [rational separation, equation (1)](MovingHalf.md) as follows. For a positive rational quotient $T\ne1$ with numerator and denominator bounded by $N^{O(1)}$, let $D$ be the radical of their product after cancellation. Then
$$
       0\le\limsup\frac{\log(D|1-T|)}{\log N}.                  \tag{5}
$$
The estimate follows by letting the arbitrary fixed height error go to zero. In particular, if all surviving primes are from the small parts of $t$ rows, then $D\le J_t$. Extra integer factors are accounted for explicitly. All powers applied to quotients below have bounded exponents.

By [Theorem 3](MovingHalf.md) odd $k$ would require $1\le A+L+\beta$, impossible. The case $k=2$ is covered by [Bożek, Theorem 3.7](https://arxiv.org/pdf/1909.09900). Thus $k=2s$ and $s\ge2$.

Call a row smooth if it uses only $P$. Call an outside prime direct if it occurs in a row with source in $P$. It has a unique such source, since otherwise it divides a nonzero difference of absolute value less than itself. Let $r$ be the smallest outside prime, $\rho=w(r)$. The row $U_r$ cannot use a direct prime, by the same difference argument.

## 2. Ruling out a smooth row at a small source

At most one $y\in P$ has a smooth row, since comparison of two would give $1\le A+\beta$ by (5). Suppose there is such a $y$. At least $s-1$ outside primes are direct, so at most one is not.

If $U_r$ is smooth, comparison with $U_y$ gives $\rho\ge1-A$. Otherwise $U_r$ uses the unique indirect prime $Z$, and $r$ itself is direct. Counting now shows that the $s-1$ nonsmooth rows at small sources each use one distinct outside prime. Let $x$ be the small source using $r$. Comparing $U_x,U_y$ gives $1\le A+\rho+\beta$. In either case $\rho\ge1-A-\beta>1/2$. Thus **all** outside factors occur singly in any row using one, and all such rows have the form $vT$, with $T$ outside and $v\ge3$ smooth.

In the nonsmooth case write $U_r=vZ$. If $U_Z$ is smooth choose $t=y$. Otherwise $U_Z$ uses a direct prime $T$, and choose $t\in P$ with $T\mid U_t$. In either case $U_Z/U_t$ is supported on $P$ after cancellation. Since $Z>t$, comparison gives $w(Z)\ge1-A$ and $w(v)\le A$. Now
$$
                vU_Z-(v-1)U_t=r+(v-1)t>0.
$$
The ratio of the two left terms has radical at most $J_3(v-1)$ after cancellation. Their relative difference is $O((r+vB)/(vN))$. By (5),
$$
                 1\le L+\max(\rho,A+\beta).
$$
Since $L+A+\beta<1$, this gives $\rho\ge1-L$. The smooth case gives this bound as well.

All outside cofactors now have weight at most $L$. Start at any $p\in P$ other than $y$, and follow outside factors $x_1,x_2,\ldots$ until a smooth row is reached. Put $x_0=p$ and $U_{x_{i-1}}=v_i x_i$. If $x_2$ or $x_3$ is direct with small source $t$, substitution modulo the target gives, respectively,
$$
      x_2\mid(v_1-1)t+p,\qquad
      x_3\mid(v_1v_2-v_1+1)t-p.
$$
Each right side is nonzero, the second because $p$ is prime and $v_1v_2-v_1+1>1$. Both have absolute value at most $N^{2L+\beta+o(1)}$, too small since $1-L>2L+\beta$. Two successive indirect targets are impossible because only one exists and self-loops are excluded. Thus a smooth terminal row occurs at step $i=1$ or 2.

Write $(V_1,D_1)=(v_1,v_1-1)$ and $(V_2,D_2)=(v_1v_2,v_1v_2-v_1+1)$. Then
$$
 V_i U_{x_i}-D_i U_y=D_i y+(-1)^{i+1}p\ne0 .
$$
The radical is at most $J_4D_i$ as there are at most two parent rows, one terminal row and the anchor $U_y$. The relative difference is $O(B/N)$. Hence $1\le M+2L+\beta$, contradicting (4).

## 3. Cancelling the smallest outside prime

Every small source now has an outside factor. Counting gives a bijection and, provisionally, arbitrary positive outside exponents. The row $U_r$ is smooth. Write $U_x=d r^a$ with $x\in P$ and $d$ smooth. By (5) on $U_x,U_r$ the radical is at most $J_2 r$ and the relative difference is $O(r/N)$, so
$$
                  \rho\ge (1-A)/2>1/3.
$$
Thus $a\in\{1,2\}$, and at most two outside factors counted with multiplicity occur in any row. We have $r/B\to\infty$ by (4).

Let $Y$ be the second smallest outside prime. Its row can only use $r$ as an outside factor. Indeed any outside factor must divide $Y-t$ for its small source $t$. Write $U_Y=w_0 r^m$ with $w_0$ smooth and $0\le m\le2$. The quotient
$$
             T=\left(\frac{U_Y}{U_r}\right)^a
                 \left(\frac{U_r}{U_x}\right)^m                 \tag{6}
$$
is strictly below 1. After cancellation its radical is at most $J_3$. Since $1-T=O(Y/N)$, (5) gives $w(Y)\ge1-L>1/2$. Write $U_q=vY$ for $q\in P$ with $v$ smooth, $3\le v\le N^{L+o(1)}$.

The second comparison needs an explicit check that its quotient differs from 1. Put
$$
 T'=\left(\frac{v U_Y}{(v-1)U_r}\right)^a
                      \left(\frac{U_r}{U_x}\right)^m.
$$
The first base equals $1+(r+q/(v-1))/U_r$, and $U_x/U_r=1+(r-x)/U_r$. If $a=m$ then $T'>1$ exactly. Otherwise, along any subsequence with $\rho<1$, the logarithms of these two bases are both asymptotic to $r/N$ as $r/B\to\infty$, so $\log T'=(a-m+o(1))r/N$. Thus $T'\ne1$ eventually and $|T'-1|=O(r/N)$. Its radical is at most $J_4(v-1)$, since (6) already cancelled $r$ and $v$ comes from one more row. Hence
$$
               \rho\ge1-M-L>L+\beta .                           \tag{7}
$$
If $\rho=1$ this conclusion holds directly.

Now $a=2$ would give
$$
           4d U_r-(2dr-1)^2=4dx-1>0.
$$
The radical is at most $2J_2(2dr-1)$ with $dr<N/r$, and the relative difference is $O(B/N)$. This would give $\rho\le A+\beta$, contradicting (7). Therefore $a=1$ and all outside factors in the small-source rows occur to the first power.

For any outside $Z>r$ write $U_p=v_p Z$ with $p\in P$. We have $w(v_p)\le L$ by the estimate on $Y$. If an outside prime $T$ divides $U_Z$ and $U_t$ for $t\in P$, then $T\mid(v_p-1)t+p$. Its weight would be at most $L+\beta$, contradicting (7). Thus every outside row is smooth.

A final improvement is essential for the next step. Since $U_Y$ is smooth, compare
$$
                     v U_Y-(v-1)U_r=q+(v-1)r>0.
$$
The radical is now at most $J_3(v-1)$. The relative difference is $O(r/N)$ and we get $\rho\ge1-2L$. Consequently every cofactor $v_p$ has weight at most $2L$, and all but possibly the one paired with $r$ have weight at most $L$.

## 4. The shared integer and prime support

Denote by $R_p$ the outside prime paired with $p$. For distinct $p,q\in P$,
$$
  (v_q-1)v_p U_{R_p}-(v_p-1)v_q U_{R_q}
                  =(v_q-1)p-(v_p-1)q.                          \tag{8}
$$
The radical of the two left terms is at most $J_4(v_q-1)(v_p-1)$. Multiplying by the relative difference bounds the product in (5) by $O(J_4 B\max(v_p,v_q)/N)$, which tends to zero with a fixed power saving by (4). Hence the right side vanishes for **all** pairs, since any sequence of offending pairs would give the same contradiction.

Thus $(v_p-1)/p=h$ is constant. Its denominator divides every prime in $P$, so $h$ is a positive even integer. Rearranging gives (2) except for the support assertion. Since $v_p$ and $U_{R_p}$ are smooth, $W=v_p U_{R_p}/p$ is smooth. If any $q\in P$ is missing from $W$, all pairs other than $(q,R_q)$ form a nonempty proper closed subset, violating strong connectivity. Hence $\operatorname{rad}(W)=F$. Already $v_p$ and $U_{R_p}$ together contain every prime in $P$, giving $F=J_2=J_3=J_4$.

For any nonempty set of at most four indices, choose one index $p$ to include the possible exceptional cofactor at $r$. Then $v_p\le2hB$ and the product of the remaining cofactors is at most $N^{3L+o(1)}$. Thus their full product is $o(hN)$ by (4). Their least common multiple divides $W$ and is smaller than $W$, so its complementary divisor in $W$ exceeds 1 and divides all the corresponding outside rows. Two pure outside rows would be powers of their respective distinct small primes by (2), incompatible with the common divisor. Every small-source row is mixed. Finally $s\ge2$ supplies two distinct small primes. For any $p$ choose $q\ne p$ in $P$. Then $qv_p-pv_q=q-p\ne0$, and (5) gives
$$
           w(h)+w(p)+w(q)\le A+\max(w(p),w(q)).
$$
In particular $w(h)\le A$. Since $v_p=hp+1$, this also gives $w(v_p)\le A+\beta<1/2$, proving $R_p>\sqrt N$ even for the smallest outside prime. This proves Theorem 14.

The converse implication in [Theorem 4](MovingHalf.md) applies to (2) at any height when the proposed $R_p$ are primes larger than $B$. The [eight fixed families](../EACBalancedEscape.md) illustrate why simultaneous primality is a separate problem. The [companion checks](check_four_bounds.py) cover the strict weight margins, the row identities and the arithmetic conditions used in this proof. They do not certify the height hypothesis or the asymptotic argument.
