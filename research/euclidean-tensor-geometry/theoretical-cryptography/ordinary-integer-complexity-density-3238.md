# A density-one lower bound of $3.238\log_3 n$ for ordinary integer complexity

Mathematical note, 2026-12-01. Both weighted estimates below are proved in the same formula model and share one finite cost certificate.

## Theorem and scope

Let $c(n)$ be the least number of occurrences of $1$ in a finite
formula for the positive integer $n$ with operations $+$ and
$\times$. In particular $c(1)=1$. The model has arbitrary
parentheses, no reuse of subexpressions, and no subtraction or
other operations. Then, for every real $X\ge1$,
$$
\#\{n\in\mathbb Z:2\le n\le X,\quad
    c(n)\le (639/200)\log_3 n\}\le22X^{249/250}. \tag{T}
$$
The sharper argument in Section 5 also gives
$
\#\{n\in\mathbb Z:2\le n\le X,\quad c(n)\le (1619/500)\log_3n\}\le25X^{997/1000}. \tag{T'}
$
In particular $c(n)>3.238\log_3n$ on a set of natural density one. The first bound has the smaller exponent in the exceptional count.
The proof bounds a convergent weighted sum for the usual integer
complexity. It does not assume a restricted expression form such
as mixed-radix Horner expressions and gives no individual lower
bound for all sufficiently large integers.

## 1. All integers have a weight-preserving product representation

The two basic inequalities
$c(a+b)\le c(a)+c(b)$ and $c(ab)\le c(a)+c(b)$ follow by
joining optimal formulas. In an optimal formula every nontrivial
subexpression is optimal for its value: replacing it by a cheaper
one would reduce the total number of literal ones. A product node
in such a formula cannot have a child of value $1$, since removing
that child preserves value but lowers the cost by at least one.

For $m\ge2$ call $m$ an atom if there is no factorization
$m=ab$ with $a,b\ge2$ and $c(m)=c(a)+c(b)$. This is an optimal-cost
multiplicative atom, not necessarily a prime. If $m$ is not an
atom, choose any one factorization giving equality. Recursing
on each factor produces a finite multiset of atoms of product
$m$ and summed cost $c(m)$, since the factor values strictly
decrease at each step. For an atom the singleton already serves.

Let $z=13/1134$, and $W(m)=z^{c(m)}m^{12}$ for $m\ge2$. Give
the empty multiset weight one and use the convenient notation
$W(1)=1$ for this counting convention only; a literal addend $1$
will still cost one. For positive integers $M$, put
$B_M=1+\sum_{2\le m\le M}W(m)$.
For each $m\le M$, the product multiset just constructed has
total weight exactly $W(m)$, by multiplicativity of the value
and additivity of its chosen costs. Choosing one such multiset
per $m$ is injective: the product reconstructs the value whether
or not it is the only cost-optimal multiset for that value.
Every atom in the representation is at most $m$.

Fix $C=100$ and write
$$
G=\prod_{\substack{2\le m\le C\\m\text{ an atom}}}
       \frac{1}{1-W(m)},\qquad
S_M=\sum_{\substack{C<m\le M\\m\text{ an atom}}}W(m). \tag{1}
$$
The finite certificate below verifies $W(m)<1$ for every small
atom, so $G$ is finite. A multiset of atoms of value at most
$M$ gives an exponent vector for the small atoms and a sorted
list of large atoms. Dropping the product cutoff and replacing
the sorted list by any ordered list only increases the mass.
The empty large list is included. For $S_M<1$ this proves
$$
B_M\le G\sum_{\ell\ge0}S_M^\ell=\frac{G}{1-S_M}. \tag{2}
$$
This combines arbitrary multiplicative blocks without missing
any value. In particular ties between optimal additive and
multiplicative formulas do not cause a gap: a multiplicative
split is taken whenever one has the same optimal cost.
Equation (2) is an upper bound with repeated representations,
not an equality for a generating function of distinct integers.

## 2. A bound on the large atoms

Let $m>C$ be an atom. Its optimal formula is neither the literal
$1$ nor a product at its root, so it admits a split
$m=a+b$ with $c(m)=c(a)+c(b)$. Choose one such split and order the
operands as $a\le b$. If $m\le M$, both operands are at most $M-1$.

If $a=1$, then $b=m-1\ge100$ and
$$
W(m)
 =z(1+1/b)^{12}W(b)
 \le\alpha W(b),\qquad
 \alpha=z(101/100)^{12}. \tag{3}
$$
The factor $z$ is the cost of this literal; it is not taken
from the empty-product value $W(1)$.

If $a,b\ge2$, set $s=a+b\ge101$. Since
$(a-2)(b-2)\ge0$, we have $ab\ge 2(s-2)$. The function
$s/(2(s-2))$ decreases for $s>2$, so
$$
W(m)
 =\left(\frac{s}{ab}\right)^{12} W(a)W(b)
 \le\beta W(a)W(b),\qquad
 \beta=(101/198)^{12}. \tag{4}
$$
The endpoint uses $s=101$, not $100$, and $2(101-2)=198$.
The ratio bound is sharp over all allowed numerical splits,
at $(a,b)=(2,99)$, without asserting that this split is optimal
or that $101$ is an atom.

Distinct values $m$ in (3) correspond to distinct $b$, and
those in (4) correspond to distinct selected ordered pairs
since a pair determines its sum. Bounding the sum over all
eligible operands by the larger unconditioned sums gives
$$
S_M\le\alpha B_{M-1}+\beta B_{M-1}^2\qquad(M>C). \tag{5}
$$
There is no product-size or representability restriction in the
majorants in (2) and (5); this is deliberate overcounting.

## 3. Finite induction, limiting bound, and the exponent

For $R=22$ the exact certificate below gives
$$
G<49/4<62/5<R-\alpha R^2-\beta R^3. \tag{6}
$$
In particular $\alpha R+\beta R^2<1$. For all $M\le C$,
$S_M=0$ and (2) gives $B_M\le G<R$. Suppose inductively that
$B_{M-1}\le R$. It follows from (5) that $S_M<1$, which
justifies the geometric series in (2) at this step and gives
$$
B_M\le \frac{G}{1-\alpha R-\beta R^2}<R.
$$
The increasing sequence $B_M$ is thus bounded uniformly. By
monotone convergence for the nonnegative series,
$\sum_{m\ge2}z^{c(m)}m^{12}\le22$ (indeed at most $21$ if
the empty weight is retained on the left). There is no
unjustified untruncated geometric series or fixed-point
assumption.

For any integer satisfying the bound in (T), the fact that
$z<1$ gives $W(m)\ge m^{-\tau}$ with
$$
\tau=\frac{39}{50}+\frac{639}{200}\log_3(14/13).
$$
The exact integer inequality $14^{355}<3^{24}\,13^{355}$
is equivalent to $\tau<249/250$. For any such $m\le X$,
$W(m)\ge X^{-249/250}$. Summing this lower bound over the
exceptional values and using the convergent series bound
proves (T).

## 4. Deterministic finite certificate

The optimal costs for $1\le n\le100$ can be reconstructed
independently from $c(1)=1$ by the recurrence, for $n\ge2$,
$$
c(n)=\min\left(
  \min_{1\le i\le\lfloor n/2\rfloor}\{c(i)+c(n-i)\},
  \min_{\substack{2\le d\le\lfloor\sqrt n\rfloor\\d\mid n}}
        \{c(d)+c(n/d)\}\right). \tag{7}
$$
The second minimum is $+\infty$ if empty. Each candidate
constructs a formula at the stated cost. Conversely choose
the root of an optimal formula and use the optimal costs
of both operands, excluding unit product children as in
Section 1. This proves (7) for every $n$, and only prior
costs enter it. After taking (7), a value $n\ge2$ is an atom
exactly when the second minimum is strictly greater than
$c(n)$. In order of indices, the cost table is

| First index | Ten consecutive costs |
|---:|:---|
| 1 | 1, 2, 3, 4, 5, 5, 6, 6, 6, 7 |
| 11 | 8, 7, 8, 8, 8, 8, 9, 8, 9, 9 |
| 21 | 9, 10, 11, 9, 10, 10, 9, 10, 11, 10 |
| 31 | 11, 10, 11, 11, 11, 10, 11, 11, 11, 11 |
| 41 | 12, 11, 12, 12, 11, 12, 13, 11, 12, 12 |
| 51 | 12, 12, 13, 11, 12, 12, 12, 13, 14, 12 |
| 61 | 13, 13, 12, 12, 13, 13, 14, 13, 14, 13 |
| 71 | 14, 12, 13, 13, 13, 13, 14, 13, 14, 13 |
| 81 | 12, 13, 14, 13, 14, 14, 14, 14, 15, 13 |
| 91 | 14, 14, 14, 15, 14, 13, 14, 14, 14, 14 |

As a second exact reconstruction, start with the set $\{1\}$
at literal count $1$. At count $j$, take sums and products of
values at counts $i,j-i$ for all $1\le i\le\lfloor j/2\rfloor$,
keeping results in $[1,100]$. Values greater than $100$ can
safely be discarded since every allowed addition or
multiplication by a positive value is nondecreasing in each
operand. Every formula is covered by its root split; therefore
the first literal count at which $n$ occurs gives the same table.
Counts through $15$ suffice to cover all $100$ values.

Below, $u_m=\lceil10^6 z^{c(m)}m^{12}\rceil$ is an exact
integer upper rounding of the atom weight, computed by
dividing $10^6 13^{c(m)}m^{12}$ by $1134^{c(m)}$.
No floating-point calculation is needed.

| Atom $m$ | $c(m)$ | $u_m$ |
|---:|---:|---:|
| 2 | 2 | 538296 |
| 3 | 3 | 800656 |
| 5 | 5 | 48339 |
| 7 | 6 | 31417 |
| 11 | 8 | 937 |
| 13 | 8 | 6950 |
| 17 | 9 | 1993 |
| 19 | 9 | 7569 |
| 23 | 11 | 10 |
| 29 | 11 | 160 |
| 31 | 11 | 354 |
| 37 | 11 | 2959 |
| 41 | 12 | 117 |
| 43 | 12 | 206 |
| 46 | 12 | 463 |
| 47 | 13 | 7 |
| 53 | 13 | 30 |
| 55 | 12 | 3948 |
| 59 | 14 | 2 |
| 61 | 13 | 157 |
| 67 | 14 | 6 |
| 71 | 14 | 12 |
| 73 | 13 | 1353 |
| 79 | 14 | 41 |
| 82 | 13 | 5459 |
| 83 | 14 | 73 |
| 89 | 15 | 2 |
| 97 | 14 | 470 |

All $u_m<10^6$; multiplying the integer entries gives
$4(10^6)^{28}<49\prod_m(10^6-u_m)$, so $G<49/4$.
For the other half of (6), direct cross multiplication in
(3)–(4) gives $\alpha<1292/10^5$ and $\beta<312/10^6$,
hence
$$
22-\alpha 22^2-\beta 22^3>
22-(1292/10^5)22^2-(312/10^6)22^3
=12.424544>62/5.
$$
The exponent comparison in Section 3 is the additional
finite check $14^{355}<3^{24}13^{355}$. All these
certificates are exact rational or integer comparisons.

## 5. A stronger bound using the full product over atoms

Here we reset the weight parameters. The same cost recurrence and atom set in Section 4 are used without change.

Take $C=100$, $K=40$, $R=25$, $r=9$, $z=7/208$, and weights
$W(n)=z^{c(n)}n^r$ for $n\ge2$, $W(1)=1$ by empty-product
convention. Write $B_M=\sum_{n\le M}W(n)$ and $G$ for the product
$(1-W(m))^{-1}$ over the verified 28 atoms at most $100$.

The same injective choice of cost-optimal product multiset
bounds $B_M$ by the full Euler product over atoms of size at
most $M$, without paying for orders of the large atoms. In
particular, when $W(m)\le h<1$ for all the atoms $m>100$,
$$ B_M\le G \exp(S_M/(1-h)),\qquad
S_M=\sum_{m\ \mathrm{atom},\ 100<m\le M}W(m), $$
by $-\log(1-w)\le w/(1-h)$ for $0\le w\le h$.

For every atom $m>100$, choose a cost-optimal additive split $a+b=m$
with $a\le b$. For $a<40$, necessarily $b\ge101-a$, so
$$ W(m) \le \alpha_a W(b),\qquad
\alpha_a=z^{c(a)} (101/(101-a))^9. $$
The genuine cost $c(1)=1$ enters this formula. If $a,b\ge40$,
then $ab\ge40(a+b-40)$ and
$$ W(m)\le\beta W(a)W(b),\qquad \beta=(101/(40\cdot61))^9. $$
Let $h=\max(\beta,\alpha_1,\ldots,\alpha_{39})$. The finite
certificate below proves $h<1$ and $W(n)<1$ for every
$2\le n\le100$. Inductively all $W(n)\le1$: at an
optimal multiplicative split multiply two earlier weights,
and at an additive atom apply the appropriate estimate.
This even gives the bound $W(m)\le h$ for every atom $m>100$.
A split determines its sum, so summed over the chosen splits
and overbounded by all pairs one has, for $M>100$,
$$
S_M\le\sum_{a=1}^{39}\alpha_a(B_{M-1}-B_{100-a})
              +\beta B_{M-1}^2.
$$
The subtraction is legitimate because $M-1\ge100$ and
$100-a$ is below the lower possible value $101-a$ for $b$.
Define
$$ U=\frac{\sum_{a=1}^{39}\alpha_a(25-B_{100-a})+\beta\,25^2}{1-h}. $$
Base $B_M\le G<25$ for $M\le100$. If $B_{M-1}\le25$
then the displayed bounds imply $B_M\le G e^U<25$.

Finite exact checks from the cost and atom tables in Section 4 (with the new $z=7/208$ and exponent $9$): for $2\le n\le100$, $W(n)<751/1000$, and $h<37/1000$. The maximum among these small $W(n)$ occurs at $n=3$, and the maximum defining $h$ is $\alpha_1$, both by cross multiplication. In addition,
$$
G<1211/100,\qquad
0<U<89/125,\qquad
(1-89/12500)^{-100}<41/20,\qquad
(1211/100)(41/20)<25.
$$
The weights for the 100 small values are explicitly
$W(n)=7^{c(n)}n^9/208^{c(n)}$ for $n\ge2$, so all displayed
quantities are exactly reproducible. The inequality
$e^U\le(1-U/100)^{-100}$ follows by $-\log(1-v)\ge v$; it is
only applied at $0<U<89/125$. Thus $\sum_{n\ge2}W(n)\le25$.
For $c(n)\le(1619/500)\log_3 n$ and $n\le X$, the summand
is at least $X^{-997/1000}$ by the exact comparison
$$208^{3238}<3^{9997}7^{3238}.$$
This proves (T').

## 6. Related work and scope

The underlying notion of integer complexity is due to
Mahler and Popken and the elementary logarithmic lower bound
is usually attributed to Selfridge. [Altman–Zelinsky,
*Numbers with Integer Complexity Close to the Lower
Bound*](https://arxiv.org/abs/1207.4841) already use optimal
multiplicative irreducibility and classify bounded defect.
[Altman, *Representing Numbers of Bounded Defect*](https://arxiv.org/abs/1603.06122)
organizes low-defect formulas. The weighted induction here
does not change those definitions or rely on a new
classification at fixed defect.

The direct comparison is [Konyagin–Oganesyan, arXiv:2603.20876v2,
Theorem 2](https://arxiv.org/pdf/2603.20876), which proves
$c(n)>3.06\log_3 n$ for almost all integers. Their proof
counts defects in size bins via low-defect classification.
We do not claim comprehensive priority or optimality.
[Amano, ISAAC 2022](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29)
has a lower estimate above $3.120\log_3n$ for his
*restricted* mixed binary–ternary representation complexity,
where the inequality direction between that model and
ordinary $c(n)$ prohibits transferring the lower bound.
No claim is made about arithmetic circuits with sharing,
addition chains, formulas with subtraction, or a sharp
density-one constant.
