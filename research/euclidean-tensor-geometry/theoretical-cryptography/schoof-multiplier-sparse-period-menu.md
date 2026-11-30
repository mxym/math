# A sparse short-period multiplier test for an odd Pell cycle

This note concerns deterministic bit complexity on ordinary integers. Its result is a publicly checkable, restricted sufficient condition for a nontrivial **coprime split** of an ordinary odd composite integer with at least two distinct prime divisors. It is not an unconditional guarantee that any of the relevant continued-fraction periods are short.

The underlying use of a real quadratic period and the use of two primes congruent to 3 modulo 4 are not new: they occur in [Schoof, Quadratic fields and factorization (1982), Algorithm 6.5, printed pp. 272–274](https://gkorpal.github.io/files/Schoof1982.pdf). The addition here is a sparse list of multiplier pairs at the same logarithmic-square size cutoff, together with a checkable short-period condition on this sparse list only. The comparison is to the size of the listed pair menu, not to a lower bound on the number of pairs Schoof would actually visit on any fixed input.

## 1. Restricted theorem

Let $N>1$ be an odd composite that is not a perfect power, with $N\equiv1\bmod4$. There are at least two distinct prime divisors. Perfect powers have a separate immediate proper-factor test, not necessarily giving a coprime split. Fix a period cutoff $T\ge1$ and a prime cutoff $B\ge2$, and form the sorted public list
$$
 R_B=\{r\le B:r\text{ is prime},\quad r\equiv3\bmod4,\quad (r/N)=-1\}.
$$
Here $(r/N)$ is the ordinary Jacobi symbol, computed without knowing the factorization of $N$. Write $\ell(D)$ for the ordinary simple continued-fraction period of $\sqrt D$.

* If $\ell(N)$ is even and at most $T$, the classical Pell split already suffices.
* If $\ell(N)$ is odd and at most $T$, put an edge between each two **consecutive** members $r,t$ of $R_B$. Suppose all the $|R_B|-1$ corresponding periods $\ell(rtN)$ are at most $T$. Under the critical-line hypothesis for primitive real Dirichlet $L$-functions (including the Riemann zeta function), there is an absolute $C$ such that $B\ge C\log^2(4N)$ suffices to guarantee that one of these finitely many periods gives a nontrivial coprime split.

The conditions on periods have a deterministic test, by stopping each continued fraction at step $T$. Neither a correct pair, a unit, a regulator, nor any factor of $N$ is supplied. The same conclusion holds more generally if the consecutive path is replaced by any graph on the public list whose tested short edges form a connected subgraph spanning the list. None of the other pair periods need to be checked. There is no assumption on the periods of omitted pairs. In particular for $B=\lceil C\log^2(4N)\rceil$ there are $O(\log^2 N/\log\log N)$ pair tests, not the quadratic **menu** of all pairs with the same prime cutoff. An ordinary bit-cost bound is
$$
 O\bigl(B\,\mathrm{poly}(\log(NB))
       +(1+|R_B|) T\,\mathrm{poly}(\log(NB))\bigr).
 \tag{1}
$$
Thus this is a bit-polynomial implication if $T$ is a fixed polynomial in the bit length of $N$. It does not establish such a $T$ for general inputs.

## 2. What an unsuccessful short edge certifies

Let $m=1$ or let $m=rt$ for distinct primes $r,t$ in $R_B$ and set $D=mN$. For the two-prime twist $D\equiv1\bmod4$, and $x^2-Dy^2=-1$ is impossible modulo $r$; its period is even. The base case also uses an even period. For such an even period let $x,y$ be the least positive norm-one Pell solution furnished by the penultimate convergent, with $x,y>0$. Since $D\equiv1\bmod4$, $x$ is odd and $y$ even: an odd $y$ would give $x^2\equiv2\bmod4$. Consequently
$$
 A=(x+1)/2,\quad H=(x-1)/2,\quad
 A-H=1,\quad AH=D(y/2)^2 .
 \tag{2}
$$
They are positive coprime integers. For each prime dividing $N$, its full power in $N$ divides exactly one of the two blocks in (2). Thus failure to give a nontrivial coprime split means all primes dividing $N$ lie in one block. Because $m$ is squarefree and coprime to $N$, the other block then has the form $c a^2$ with $c\mid m$, and the $N$-containing block has the form $(D/c)b^2$. This follows by comparing valuations in their product; $N$ itself need not be squarefree. In particular
$$
 c a^2-(D/c)b^2=\pm1.
 \tag{3}
$$
The value $c=1$ is impossible: the plus case produces a smaller positive norm-one Pell solution, and the minus case a negative-norm unit, contradicting even period. This proves the base case.

Now let the base period be odd. The usual Pell identity then gives a negative-norm unit at $N$, so every prime $p\mid N$ is $1\bmod4$ by reduction modulo $p$. In that case (3) implies $(c/p)=+1$ for each $p\mid N$ (the same for either sign). The options $c=r,t$ are excluded by their negative Jacobi symbols. The sole remaining option $c=rt$ implies
$$
 (r/p)=(t/p)\qquad\text{for every }p\mid N .
 \tag{4}
$$
These local signs are *not* computed by the test. Their role is to show that an unsuccessful edge has endpoints in the same hidden class. If the connected graph contains two different classes, at least one tested edge must yield a split; otherwise (4) propagates along every path. Thus checking every pair is not necessary for the logical guarantee. Independently of arithmetic realization, a connected comparison graph is also sufficient and necessary for this universal inference if the only information is that endpoints of failed edges have equal labels and that at least two labels occur.

## 3. Both classes at the logarithmic-square cutoff

The odd base period implies the nonsquare $N$ is supported on primes $1\bmod4$. Since it is not a perfect power and is composite, there is a prime $p\mid N$ whose primitive quadratic character $\chi_p:u\mapsto(u/p)$ is distinct from the (nonprincipal) character $\chi_N:u\mapsto(u/N)$ on integers coprime to $N$. Indeed the primitive character underlying $\chi_N$ corresponds to the product of primes whose exponents in $N$ are odd. If that is just one prime, take another prime divisor for $p$; if at least two occur, take any $p$. On the common unit group modulo $4N$, these two quadratic characters and $\chi_{-4}$ are independent: the first two are distinct and nonprincipal modulo the odd part, and the last one is independent by CRT on the $4$-part.

For completeness, the standard smoothed consequence of Dirichlet GRH used here is
$$
 \sum_{\substack{r\le B\text{ prime}\\(r,Q)=1}}
       \chi(r)\log r\,(1-r/B)^2
 ={\bf 1}_{\chi\text{ principal}}\frac{B}{3}
   +O(\sqrt B\log(2QB))
 \tag{5}
$$
for a real character modulo $Q$, with an absolute constant. To see this, pass first to the associated primitive character and use the Mellin kernel $2/[s(s+1)(s+2)]$ for the square weight applied to $-L'/L$. Shift to $\Re s=1/4$. The pole at one for the principal primitive character contributes $B/3$. On GRH each nontrivial zero contributes at most a constant times $\sqrt B/(1+|\Im\rho|)^3$; the standard zero count in unit-height intervals sums this to $O(\sqrt B\log(2Q))$. The new line contributes $O(B^{1/4}\log(2Q))$: the usual local-zero expansion of the logarithmic derivative is bounded by $O(\log(2Q(|t|+2)))$ a fixed distance from all nontrivial zeros. Horizontal contours can be chosen at heights away from zeros and go to zero with the cubic kernel. There are no trivial zeros on or to the right of the new line. Removing prime powers beyond the first costs $O(\sqrt B\log B)$, and omitting primes dividing $Q$ costs at most $\log Q$. This proves the claimed estimate. See also the smoothed Dirichlet character estimate in [Schoof, proof of Theorem 6.3, pp. 267–270](https://gkorpal.github.io/files/Schoof1982.pdf) for the explicit-formula approach.

Apply (5) with $Q=4N$ to the eight terms of
$$
 \frac{(1-\chi_{-4})(1-\chi_N)(1+\epsilon\chi_p)}8 ,
 \qquad \epsilon=\pm1.
$$
Only the empty character product is principal. The weighted prime count in either class is $B/24+O(\sqrt B\log(4NB))$. Taking $B\ge C\log^2(4N)$ for a sufficiently large absolute constant makes both counts positive. The two resulting primes lie in $R_B$ and differ at $p$, exactly the diversity needed in (4). No GRH for Hecke characters of general ideal class groups is invoked here. Nor does (5) imply anything about the short-period premise.

## 4. Bit cost and exact synthetic control

The standard continued-fraction complete quotients use integers with $O(\log(NB))$ bits for $D\le NB^2$. With an exact square root floor, the quotient calculation and state transitions have bit-polynomial cost per step. The last numerator of the penultimate convergent is needed only modulo $N$: in the recurrence $A_j=q_j A_{j-1}+A_{j-2}$ all arithmetic on these numerators may be reduced modulo $N$. Thus the split test from (2) does not have to expand a large Pell unit. A sieve up to $B$, Jacobi reciprocity and testing at most the indicated number of periods give (1). Integer-perfect-power detection is bit-polynomial and needs no prime factorization. The theorem concerns a single coprime split; iterating on arbitrary composite outputs would require new hypotheses on the corresponding smaller inputs.

As a fixed small arithmetic check, take $N=481=13\cdot37$ and $B=31$. The base period is $13$, with penultimate solution $(964140,43961)$ of norm $-1$. The public list is $(7,11,23)$. Their hidden label vectors on $(13,37)$ are respectively $(-,+),(-,+),(+,-)$. The three periods are supplied here only to show that a short path need not imply that *all* pairs are short:
$$
\begin{array}{c|r|r|r|r}
 (r,t)&rtN&\ell(rtN)&x&y\\
 \hline
 (7,11)&37037&4&3849&20\\
 (11,23)&121693&6&29303&84\\
 (7,23)&77441&16&8886892951&31934820
\end{array}
$$
The path meets cutoff $T=13$ while the full pair list does not; the second edge has the split $13$ and $37$. Its local labels are known from the displayed factors, so the finite example does not rely on any asymptotic cutoff estimate. The parity and block statements were also checked on small independent integer examples, including nonsquare inputs with repeated prime powers. Such checks are not a claim about density or typical period lengths.


### An infinite arithmetic test family

The sparse list itself can contain a short successful edge infinitely often, even without a bound on the rest of that path. This is a scope check for the sparse list, not a density statement or a new short-period construction. Write
$
 x_j+y_j\sqrt{77}=(351+40\sqrt{77})^j,\qquad
 a=9y_j,\quad u=9x_j,\quad N=a^2+1,
$
with $j\equiv136\bmod154$, $j>0$. Directly $77N=u^2-4$. The $j$ are even, giving $x_j\equiv1$ modulo both 7 and 11. Reducing the binomial expansion modulo either prime leaves just the constant and linear terms in $\sqrt{77}$, because higher powers contain $77$. In particular $9y_j\equiv 3j$ modulo each of 7 and 11, so $a\equiv2\bmod7$ and $a\equiv1\bmod11$. The numbers 5 and 2 are nonsquares modulo 7 and 11, respectively. Thus $(7/N)=(11/N)=-1$ by reciprocity, and 7 and 11 are consecutive in $R_B$ when $B\ge11$.

The base period is 1 because $N=a^2+1$. Since $u$ is odd, the ordinary period for $\sqrt{u^2-4}$ has the six terms $1,(u-3)/2,2,(u-3)/2,1,2(u-1)$, as follows by direct substitution in the complete-quotient recurrence. Its penultimate numerator is $(u^3-3u)/2$. The two rational integer blocks in (2) are $(u-1)^2(u+2)/4$ and $(u+1)^2(u-2)/4$. Here $u-2$ is divisible by 7 and $u+2$ by 11; their gcd is one, as both are odd and differ by 4. Thus the distinct positive factors $(u-2)/7$ and $(u+2)/11$ of $N$ are coprime and exceed one. These checks prove a successful adjacent test with cutoff six throughout the family, but do not assert that all other adjacent tests finish with that cutoff or that other classical approaches fail there.

**Scope and attribution.** The Pell-to-split arithmetic, fundamental-unit computation by continued fractions, and using auxiliary primes to exclude a trivial central norm are classical; see [Mollin, Norm Form Equations and Continued Fractions, eqs. (8)–(11)](https://www.maths.tcd.ie/EMIS/journals/AMUC/_vol-74/_no_2/_mollin/mollinrea.pdf), and specifically Schoof's Algorithm 6.5 cited above for the two-prime multiplier family. [Gower–Wagstaff, Square Form Factorization, §§5.2–5.4](https://homes.cerias.purdue.edu/~ssw/squfof.pdf) also discuss multipliers, but analyze a different square-form process. The added claim here is only the failed-edge label implication and the linear, input-computable connected menu with a sufficient short-period guarantee. It is not a new general factoring theorem, a claim of optimality for all selectors, or an estimate for the frequency of short periods.
