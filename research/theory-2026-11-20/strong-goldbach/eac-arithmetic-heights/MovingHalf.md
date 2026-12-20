# A uniform lower bound on the middle labels of Goldbach factorization components

**Research draft.** All implications involving $abc$ below assume [OpenAI, *The abc conjecture*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138). We need only the rational inequality. The graph arguments are included here. No restriction on the number of mixed rows, the multiplicities, or the size of a component in terms of the center is imposed.

At an even center $N$, write $C=\{p_1<\cdots<p_k\}$ for a nontrivial exceptional autonomous component of [Bożek's graph](https://arxiv.org/pdf/1909.09900). Use the reversed arrows $x\to q$ whenever $q\mid U_x=N-x$. The labels are distinct odd primes coprime to $N$, every $U_x$ is composite and supported on $C$, and the graph on $C$ is strongly connected. In particular no label divides its own row. Every label occurs as a factor of some row, so $x<N/3$ and $2N/3<U_x<N$.

Take the smallest $s$ labels as $P$, write $t=k-s$, $B=p_s$, $F=\prod_{p\in P}p$, and set
$$
 b_x=\prod_{\substack{q\in P\\ q\mid U_x}}q,\qquad
 J_i=\max_{\substack{S\subseteq C\\1\le |S|\le i}}
       \operatorname{lcm}_{x\in S} b_x\le F.
$$
An empty product is 1. A smooth integer in this note has all its prime factors in $P$.

## 1. A quantitative separation estimate

For $\epsilon>0$ let $H_\epsilon=T_6(10^{15}(1+\lceil 1/\epsilon\rceil))$, where $T_0(u)=u$ and $T_{i+1}(u)=2^{T_i(u)}$. For distinct positive integers $a,b\le N^d$ set
$$
 \delta(a,b)=\frac{|a-b|}{\max(a,b)},\qquad
 L_d=\max(H_\epsilon,N^{d\epsilon/(1+\epsilon)}).
$$
Then
$$
 1\le L_d\,\operatorname{rad}(ab)\,\delta(a,b).                      \tag{1}
$$
In fact let $g=\gcd(a,b)$ and $c=\max(a,b)/g$. If $c\le H_\epsilon$, then $\delta\ge 1/c$. Otherwise apply Theorem A after dividing the two integers and their difference by $g$. It gives $c^{1/(1+\epsilon)}\le \operatorname{rad}(ab)c\delta$. This proves (1) even with large common factors.

## 2. Strict majority

**Theorem 3.** For every $s>t$, put $L=L_2$. Then
$$
 N \le 4 L^2 J_2 J_3 B\le 4 L^2 F^2 B.                              \tag{2}
$$
If $s\ge t+2$ the stronger $N\le 2LJ_2B$ holds. For each $\eta>0$, uniformly in $k$ and $s>t$ at all sufficiently large $N$,
$$
 J_2 J_3 B\ge N^{1-\eta},\qquad
 p_s\ge N^{(1-\eta)/(2s+1)}.                                        \tag{3}
$$
In particular one can take $s=\lfloor k/2\rfloor+1$. At least $\lceil k/2\rceil$ labels meet this last power bound. If every row uses at most $D$ distinct primes from $P$, the denominator $2s+1$ may be replaced by $\min(2s,5D)+1$. The bounds via $J_i$ also detect reuse of the same primes.

**Proof.** An outside prime cannot occur in two rows with sources in $P$, as it would divide a nonzero difference of magnitude smaller than itself. At least $s-t$ small sources have smooth rows. If two such rows exist, (1) applied to them gives $N\le 2LJ_2B$. This includes $t=0$.

Otherwise $s=t+1$ and exactly one small source $y$ has a smooth row. Counting forces the other $t$ rows to use exactly one distinct outside prime each, exhausting the outside primes. Here $t\ge1$. Write $r=\min(C\setminus P)$. Every outside prime dividing $U_r$ would also divide a small source's row, hence a positive difference less than $r$. So $U_r$ is smooth. Comparing $U_y,U_r$ gives
$$
 N\le 2LJ_2r.                                                        \tag{4}
$$
If $r\le\sqrt N$ this gives (2). Otherwise the small source $x$ assigned to $r$ has $U_x=vr$, with $v\ge3$ smooth and $v<N/r\le 2LJ_2$. Now
$$
 vU_r-(v-1)U_y=x+(v-1)y>0.
$$
The left terms have maximum at least $2vN/3$ and relative difference at most $2B/N$. Their joint radical is at most $J_3(v-1)$ because $v$ is supported on the small part of $U_x$ and the two other rows are smooth. Applying (1) gives $N\le 2LJ_3vB\le 4L^2J_2J_3B$ as claimed.

Choose a rational $\epsilon>0$ with $4\epsilon/(1+\epsilon)<\eta$. For sufficiently large $N$ we have $4L^2\le N^\eta$. Use $J_i\le F\le B^s$, or $J_i\le B^{iD}$, for the other assertions. No constant here depends on the number of labels. $\square$

For fixed $k$ this moves the threshold in the repository's [large-majority theorem](../EACLargeMajority.md) from a stretched exponential to a power of $N$, conditionally on Theorem A. The numerical strength of (3) decreases with $s$ and the estimate can become vacuous compared with the elementary bound $p_s\ge 2s+1$. The previous unconditional estimates retain their uses.

## 3. Exact balance with a moving alphabet

**Theorem 4.** Take $s=t\ge1$, $H=H_{1/1000}$, $N\ge H^{200}$, $Q=N^{1/20}$. Suppose
$$
                 b_x\le Q \quad\text{for every }x\in C.              \tag{5}
$$
For instance, $F\le Q$ suffices. Then $s\ge2$, all outside primes exceed $Q^{14}$, and there is a positive even integer $h$ such that
$$
 W=hN+1,\qquad \operatorname{rad}(W)=F,\qquad
 v_p=hp+1\mid W,\qquad R_p=\frac{W/v_p-1}{h}\quad(p\in P).             \tag{6}
$$
The $R_p$ are precisely the outside primes, occurring once each among the small rows. All their own rows are smooth. In particular
$$
 F\le Q^2,\qquad U_p=v_pR_p,\qquad U_{R_p}=p\, W/v_p.
$$
Conversely, given $s\ge2$ and even $N$, (6) with the $R_p$ all prime and $>B$ produces an EAC on these $2s$ labels, without any height hypothesis. The converse constructs a component. It does not guarantee (5).

This extends the necessity direction of the [fixed-alphabet result](../EACBalancedCores.md) to sets $P$ that may vary in both size and membership, using a stronger arithmetic input. In particular choosing $s=t$ and $B\le N^{1/(20D)}$ suffices if each row uses at most $D$ distinct primes in $P$. In that case $s\le 2D$ by (6) since $v_p$ and $W/v_p$ together cover $P$.

**Consequence for mixed rows.** Under the hypotheses of Theorem 4, at least $k-1$ rows are mixed. Any two or three outside sources have a common prime divisor of their rows. The proof is given after the matching argument.

**Proof.** In the rest of this proof (1) gives
$$
  \delta(a,b)\operatorname{rad}(ab)\ge Q^{-1/10}
  \quad(1\le a,b\le N^4,\ a\ne b),                                  \tag{7}
$$
because $4/1001<1/200$. In particular $Q>10^{100}$. Every small label appears in a row, so (5) implies $B\le Q$.

Let $r=\min(C\setminus P)$. Among the $s+1$ rows with sources in $P\cup\{r\}$, each of the $s$ outside primes occurs in at most one row by the difference argument. At least two rows use only primes in $P\cup\{r\}$ since there are only $s-1$ primes larger than $r$. Their joint radical is at most $Q^2r$ and their relative difference is at most $2r/N$. Thus
$$
 r^2\ge N/(2Q^{2.1}),\qquad r>Q^{8.9}.                              \tag{8}
$$
There is at least one smooth row among the $s+1$. If there are at least two, (7) gives $r\ge N/(2Q^{2.1})>Q^{14}$.

### 3a. Excluding $r\le Q^{14}$ when the smooth source is $r$

Suppose $r\le Q^{14}$. There is exactly one smooth row among the $s+1$. Every other one of these rows uses just one distinct outside prime and they exhaust the outside primes, which may so far occur with multiplicity. Each such exponent is at most 2 by (8).

If $U_r$ is smooth, write $U_x=d r^a$ for the small source $x$ assigned to $r$, with $d$ smooth. If $a=2$, then $d\le Q^{2.2}$ and
$$
 4dU_r-(2dr-1)^2=4dx-1>0.
$$
The relative difference is at most $2Q/N$. The joint radical is at most $2Q^2(2dr-1)\le4 Q^{13.1}$ since $dr\le N/r$. This violates (7). Thus $a=1$. If $s=1$ this is impossible because $d\ge3$ has no available prime factor other than $x$.

Let $j$ be the second smallest outside prime, with $U_p=vj^b$ for $p\in P$, $v$ smooth and $b\in\{1,2\}$. If $U_j$ uses any outside prime, that prime $R$ divides a small source's row. Hence $j$ is congruent to that source modulo $R$ and is larger than the source, so $R<j$. Necessarily $R=r$, giving $j=x+Dr$ with $D\ge1$. Now
$$
 r\mid v x^b+p-x,\qquad v x^b+p-x>0.
$$
Consequently $v\ge (r-Q)/Q^2>Q^{6.8}$. So $b=1$, $j<Q^{13.2}$ and $D<Q^{4.3}$. Substitution gives
$$
 d-Dv=(vx+p-x)/r>0.
$$
Here $\delta(d,Dv)\le 2Q/r$, and $\operatorname{rad}(dDv)\le Q^2D$. Their product is at most $2Q^{-1.6}$, contradicting (7).

Thus $U_j$ is smooth. The pair $U_r,U_j$ gives $j\ge N/(2Q^{2.1})>Q^{17.8}$. Hence $b=1$ and $3\le v<Q^{2.2}$. But
$$
 vU_j-(v-1)U_r=p+(v-1)r>0
$$
has relative difference at most $2r/N\le 2Q^{-6}$ and joint radical at most $Q^3(v-1)<Q^{5.2}$, again violating (7).

### 3b. Excluding $r\le Q^{14}$ when the smooth source is small

Write $A=U_y$ for the unique smooth row with $y\in P$, and $U_r=c z^a$ with $z$ outside, $z\ne r$ and $c$ smooth. Every other outside prime $R$ is assigned to a small source $x\ne y$. It has exponent 1 there. Indeed $U_x=vR^2$ would give $\operatorname{rad}(AU_x)\le Q^2 R\le Q^{12}$ and $\delta(A,U_x)\le 2Q/N$, contrary to (7).

The row of $z$ cannot use $z$. Write it as
$$
 U_z=w\prod_{i=1}^{e}R_i,\qquad U_{x_i}=v_i R_i,\qquad 0\le e\le2,
$$
where $w,v_i$ are smooth. The list counts multiplicity, so $R_1=R_2$ is allowed and then $x_1=x_2$. The bound on $e$ follows from (8). Set
$$
 M=A\prod_i v_i,\qquad K=w A^e,\qquad
 E=\prod_i (U_{x_i}/A).
$$
The exact cancellation
$$
                  \frac{M}{K}=\frac{A}{U_z}E                       \tag{9}
$$
is the reason to compare several rows together. Both $M,K$ are at most $N^3$ and $\operatorname{rad}(MK)\le Q^{e+2}\le Q^4$. We have $|E-1|\le 5Q/N$ by multiplying at most two factors within $2Q/N$ of 1. As $z\ge r>Q^{8.9}$, $1-U_z/A=(z-y)/A>5Q/N$. Thus $M>K$ and
$$
 \delta(M,K)\le 4 z/N.
$$
By (7), $z\ge N/(4Q^{4.1})>Q^{15.8}$. It follows that $a=1$ and $3\le c<Q^{4.2}$. Substituting $cz=N-r$ into (9) gives
$$
 \frac{(c-1)M}{cK}=\frac{E}{1+u},\qquad
 u=\frac{r+(c-1)y}{(c-1)A}.
$$
Since $r/(c-1)>Q^{4.7}$, we have $u>5Q/N$, so the two integers are unequal. Also $u\le 3r/((c-1)N)$ and $5Q/N\le r/((c-1)N)$. The relative difference is therefore at most $4r/((c-1)N)$. Their joint radical is at most $Q^5(c-1)$, counting $c$ through $U_r$. The product is at most $4Q^{-1}$ because $r\le Q^{14}$, contradicting (7). All integers in the comparison are at most $N^4$.

### 3c. When $r>Q^{14}$, the paths have bounded length

Each row using an outside prime has the form $U_u=vR$ with $R$ outside, $3\le v<Q^6$ smooth. The exponent is necessarily 1. At most one small source has a smooth row by (7), since two would have joint radical at most $Q^2$ and relative difference at most $2Q/N$. Thus at least $s-1$ outside primes are direct targets of small sources. They are distinct by the difference argument.

Start at a small $p$ and follow outside targets $x_1,x_2,\ldots$ as long as they exist. Define $x_0=p$, $v_i x_i=N-x_{i-1}$. An outside target reached on the second or third step cannot also be a direct target of a small $p'$. In fact, if $x_2$ is direct, substitution and reduction modulo $x_2$ give
$$
 x_2\mid(v_1-1)p'+p.
$$
The right side is positive and smaller than $x_2$. If $x_3$ is direct the analogous divisibility is
$$
 x_3\mid(v_1v_2-v_1+1)p'-p.
$$
Again the right side has magnitude less than $x_3$ since $v_1v_2<Q^{12}$ and $B\le Q$. It is nonzero as a nontrivial multiple of a prime cannot be a prime. Because there is at most one outside prime without a direct small source, a third step would repeat the second target, a forbidden loop. Every such path terminates after at most two steps.

Suppose a small source $y$ has a smooth row. If $s=1$ this row has no available factor. Otherwise choose $p\in P\setminus\{y\}$. Its terminal row $U_{x_i}$ is smooth with $i=1$ or 2. Write
$$
 V_i U_{x_i}=D_i N+(-1)^{i+1}p,\qquad
 (V_1,D_1)=(v_1,v_1-1),\quad
 (V_2,D_2)=(v_1v_2,v_1v_2-v_1+1).
$$
This differs from $D_i U_y$ by $D_i y+(-1)^{i+1}p\ne0$. The relative difference is at most $3Q/N$, and the joint radical is at most $Q^{i+2}D_i<Q^{16}$, contrary to (7).

Consequently all $s$ small sources are matched bijectively with the $s$ outside primes. The obstruction at the second step forces *all* outside rows to be smooth. Also $s\ge2$ because a single small label cannot supply the cofactor in its own row.

### 3d. The common parameter and the converse

Write $U_p=v_p R_p$. For distinct $p,q\in P$,
$$
 (v_q-1)v_p U_{R_p}-(v_p-1)v_q U_{R_q}
             =(v_q-1)p-(v_p-1)q.                                    \tag{10}
$$
The relative difference on the left is at most $2Q/N$, since each term is at least $(v_p-1)(v_q-1)N$. The joint radical is at most $Q^4(v_p-1)(v_q-1)<Q^{16}$. By (7) the difference must vanish. Thus $(v_p-1)/p$ is independent of $p$. Its denominator divides all the distinct primes of $P$, so it is an integer $h$. It is positive and even because the $v_p$ are odd and at least 3.

Rearrangement gives $W=hN+1=v_p(hR_p+1)$ and $U_{R_p}=p(hR_p+1)$. Hence $W$ is smooth. If some $q\in P$ did not divide $W$, every pair $\{p,R_p\}$ with $p\ne q$ could only reach other such pairs, violating strong connectivity. This proves $\operatorname{rad}(W)=F$. For any $p$, the primes of $W$ occur in $v_p$ or $W/v_p$, so $F\le b_p b_{R_p}\le Q^2$.

Every small source has a mixed row since $v_p\ge3$ is smooth and $R_p>B$. For $I\subseteq P$ of size two or three, $\operatorname{lcm}_{p\in I}v_p\le\prod_{p\in I}v_p<Q^{18}<W$. Therefore $W/\operatorname{lcm}_{p\in I}v_p>1$ divides every $U_{R_p}$ for $p\in I$. Two pure rows among these would have to be powers of their respective distinct primes $p$, which cannot share a prime. This proves the mixed-row consequence.

Conversely, given (6), the $R_p$ are distinct since the $v_p$ are distinct. The two row identities show compositeness and closure. No $p$ divides $v_p R_p$, and $R_p$ divides neither $p$ nor $hR_p+1$, giving coprimality to $N$. From $p$ one reaches $R_p$ directly and $R_p$ leads back to $p$. Together their two rows reach every prime in $P$ because $v_p(W/v_p)=W$. This proves strong connectivity. $\square$

## 4. Scope

For $P$ equal to the first $\lceil k/2\rceil$ labels of the component, at $N\ge H^{200}$ the following dichotomy holds uniformly. Either some row has $b_x>N^{1/20}$, or $k$ is even and (6) holds. Indeed for odd $k$ condition (5) would give $J_2\le Q^2$, $J_3\le Q^3$, $B\le Q$, and (2) would give $Q^{20}\le 4Q^{6.2}$.

Both alternatives still require work. Many distinct small factors can make $b_x$ large. In (6) the unresolved step is simultaneous primality of the $R_p$. Even the fixed small alphabet in the repository's [eight surviving families](../EACBalancedEscape.md) defeats every fixed finite list of trial divisors. That result neither supplies the primes nor rules them out. The threshold here is far beyond feasible enumeration. A component is only a necessary condition for a failure of strong Goldbach, as discussed in [the simultaneous comparison note](Simultaneous.md).
