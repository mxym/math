# Exact counting for intersections of modular half-intervals

**Scope.** A finite arithmetic constraint problem with a single unknown residue. The
modulus, all coefficients, and the list of constraints are inputs. This note does
not give a lower bound for integer factorization or for any problem in which only
the modulus is given.

For an integer $t$, let $[t]_N$ be its representative in $[0,N)$.
The input is $N=2^n$, supplied **as an ordinary binary integer** (equivalently,
$n$ is supplied in unary), and a list of $q$ pairs $(a_i,b_i)$ of binary
integers. All constraints have the form
\[
                 [a_i x+b_i]_N<N/2,\qquad 0\le x<N.                 \tag{1}
\]
The numbers counted are distinct integer representatives $x$. In particular, the
input does not give an exponentially compressed word width.

## Results

1. If all $a_i$ are positive odd integers of ordinary binary Hamming weight at
   most four, (1) is NP-complete for feasibility and #P-complete for exact
   counting under parsimonious reductions.
2. If all $b_i=0$, and each $a_i$ is odd and is a sum of at most five signed
   powers of two, counting remains #P-complete under polynomial-time metric
   reductions. More precisely the reduction below gives $1+2s$ solutions from
   a formula with $s$ satisfying assignments. Ordinary feasibility in this
   case is trivial because zero always works; feasibility of a **nonzero**
   solution is NP-complete. The five-term statement concerns signed powers,
   not the ordinary Hamming weight of the canonical representative modulo $N$.
3. For every fixed $q$, the exact count in (1) is computable in time polynomial
   in the bit length of the entire input, even with arbitrary integer
   coefficients. It is the number of lattice points of a bounded rational
   polytope of dimension at most $q+1$.

These are worst-case statements with respect to the explicit list, not claims
about randomly chosen coefficients or about a fixed list while only $N$ varies.

## 1. Affine reduction

Start with a Boolean CNF in $v\ge1$ variables and clauses of size at most
three. Identical literals in a clause can be deduplicated; opposite literals
are distinct. Empty clauses can be left in place. For hardness we use
the standard parsimonious #3CNF encoding of an accepting Boolean circuit:
the auxiliary gate outputs have a unique consistent extension and each gate
of fan-in at most two has a defining CNF with clauses of size at most three.

Put $B=8$, $m=2v$, $L=2m$, $n=3L$, $N=B^L$, $T=B^m$, and
$H=B^{L-1}=N/8$. The two constraints with pairs $(1,0)$ and
$(1,N/2-T)$ impose exactly $0\le x<T$. Indeed on $[0,N/2)$ adding
$N/2-T$ cannot wrap around $N$.

For each $j<3m$ with $j\bmod 3\ne0$, use the pair
\[
                     (a,b)=\bigl(1+2^{n-1-j},0\bigr).              \tag{2}
\]
The residue of $2^{n-1-j}x$ is a multiple of $s_j=2^{n-1-j}$,
and its highest bit is bit $j$ of $x$. Since $x<T\le s_j$, adding
$x$ changes neither that highest bit nor whether the residue has
wrapped: every multiple of $s_j$ below $N$ can increase by at most
$s_j-1$ without reaching the next multiple. Thus (2) enforces
that bit $j$ is zero. The remaining possibilities are precisely
\[
             x=\sum_{i=0}^{m-1}\epsilon_i B^i,\qquad
                       \epsilon_i\in\{0,1\}.
\]
Use two positions per variable, one representing each of its literals.

For a set of positions $C$, $|C|\le3$, put
$A_C=\sum_{i\in C} B^{L-1-i}$ and $k_C=\sum_{i\in C}\epsilon_i$.
Each shifted word contributes its selected digit to the top position and
a lower part with digits zero or one. Thus
\[
  [A_C x]_N=k_C H+Z_C,\qquad
              0\le Z_C\le |C|(H-1)/7.
\]
The lower part does not carry into the top, and $x+Z_C<H$ since
$x<T\le H/8$. Consequently the constraint with $(a,b)=(1+A_C,cH)$
accepts if and only if $(k_C+c)\bmod 8<4$.

* For either a clause or a variable's pair of positions, choose $c=7$ to
  enforce at least one selected digit. This also rejects an empty clause.
* For each variable's pair, also choose $c=2$ to enforce at most one
  selected digit, using that $k_C$ is in $\{0,1,2\}$ for a pair.

The pair of digits is now determined uniquely by the variable assignment,
and each clause condition has exactly its CNF meaning. Hence the reduction
is parsimonious. All slopes are positive and odd and have at most four
set bits, since the exponents in $A_C$ are distinct and positive. The
word width is $12v$ and the number of constraints is linear in $v$ and the
number of clauses. The explicit binary encoding has polynomial size.

## 2. Homogeneous reduction and the obligatory zero

Now set $m=2+2v$, $L=2m+1$, $n=3L$, $N=8^L$, $T=8^m$,
$H=8^{L-1}$; all shifts $b$ in (1) are zero. There is first a
homogeneous replacement for the range constraint. Add $a=1$, which
restricts us to $[0,N/2)$. On $0<x<N/2$ each odd slope respects
the reflection $x\mapsto N/2-x$: multiplication by $a$ is a bijection
on residues, maps neither interior point to either endpoint, and
\[
                      a(N/2-x)\equiv N/2-ax\pmod N.
\]
The open lower and upper halves are each invariant under this map.
It therefore suffices to analyze the smaller representative
$y=\min(x,N/2-x)\le N/4$ and treat $x=0$ separately.

Set $J=n-3m-1=3m+2$. Add $a_j=1+2^j$ for $1\le j\le J$.
Writing $t=y/N$, the first constraint has no wrap because
$3t\le3/4$. It forces $t<1/(2(2^1+1))$. If the preceding
constraint has forced $t<1/(2(2^{j-1}+1))$, then
$(2^j+1)t<1$, so constraint $j$ forces $t<1/(2(2^j+1))$.
This induction also proves the converse for any $t$ under the final
bound. At the last step the exact condition is
\[
            y<T/(1+2^{-J}).
\]
The right side lies strictly between $T-1$ and $T$, so the integer
representatives are exactly $0\le y<T$. In particular the fixed point
$N/4$ is excluded. Every admitted positive $y$ represents exactly
two distinct residues; zero represents only zero because $N/2$
fails $a=1$.

Use the bit conditions (2) on $y$ and also require bit 3 to be zero.
Thus the least significant base-eight digit is a binary anchor
$u$, the next digit is zero, and positions $2$ through $m-1$ are
binary literal positions. They satisfy
\[
             Hy\equiv uH,\qquad (H/8)y\equiv u(H/8)\pmod N.
\]
For a set $C$ of literal positions use $A_C,k_C,Z_C$ as in
Section 1, now for $y$. The slope
\[
                           1+A_C-H
\]
has residue with highest digit $(k_C-u)\bmod 8$ and lower part
$y+Z_C$ below $H$. For $0\le k_C\le3$ this tests $k_C\ge u$.
Use it on all clauses and on each variable's pair.

For a variable's pair, also add the slope
\[
                           1-A_C+2H-H/8 .
\]
Its value on $y$ modulo $N$ is represented by
$(u-k_C)H+(7H/8)u+y-Z_C$. If $u=1$, the lower part
$7H/8+y-Z_C$ belongs to $[0,H)$ using $y<T\le H/8$ and
$Z_C\le2(H-1)/7$. The half test then accepts exactly when
$k_C\le1$. If $u=0$ and $k_C\ge1$, the lower part
$y-Z_C$ is in $(-H,H)$, so the top digit is either $-k_C$ or
$-k_C-1$ modulo eight; these digits are all at least five. Therefore every
pair has $k_C=0$ if $u=0$ passes, forcing $y=0$. Conversely
$y=0$ does pass all homogeneous constraints. Positive accepted
representatives have $u=1$, enforce exactly one literal per pair,
and correspond bijectively to satisfying assignments before reflection.

The slopes remain odd. Every one has a representation as at most five
signed binary powers: the clause slope has $1+|C|+1$ such terms,
and the second slope on a pair has five. The word width is $12v+15$.
The exact count $1+2s$ proves metric counting hardness by subtracting
one and halving, and the same reduction gives nonzero feasibility
hardness without any oracle postprocessing. Both feasibility problems
are in NP, and both counting problems are in #P: use the $n$ guessed
bits as a unique representative and check every input inequality by
integer arithmetic of polynomial bit length.

## 3. Fixed list length

Introduce one integer quotient $z_i$ per constraint. Count the integer
points satisfying
\[
       0\le x\le N-1,\qquad
       0\le a_i x+b_i-Nz_i\le N/2-1\quad(1\le i\le q).
\]
Given a feasible integer $x$, each quotient has precisely one value
because the allowed residue is in $[0,N)$. The real polytope is bounded:
$x$ is in a bounded interval and each $z_i$ lies in a bounded
interval determined by $x$. Its inequalities have binary length
polynomial in the original length. Apply Barvinok's fixed-dimensional
lattice-counting theorem. The construction does not give a bit-polynomial
bound uniform in a growing number of constraints.

## Context and checks

* Bjørner, Blass, Gurevich and Musuvathi, [Modular Difference Logic Is
  Hard](https://arxiv.org/abs/0811.0987), Theorems 2–3: modular
  difference comparisons of translated variables; their hardness
  constructions use multiple variables and work even at a fixed finite
  modulus. This is not a one-word restriction.
* Janota and Wintersteiger, [On Intervals and Bounds in Bit-vector
  Arithmetic](https://ceur-ws.org/Vol-1617/paper8.pdf), Sections 2–3 and 5:
  a polynomial interval analysis for one variable **without**
  multiplication. The varying odd slopes are important here.
* Deppert, Jansen and Klein, [Fuzzy Simultaneous Congruences](https://doi.org/10.4230/LIPIcs.MFCS.2021.39),
  Theorem 18: general bounded mixing set decision hardness, with zero
  lower bounds on nonzero-capacity rows. The variables occur in
  congruences with row-specific moduli and intervals; that theorem is
  not the particular common dyadic modulus, common half-interval and
  sparse odd multiplier restriction proved here.
* Barvinok, [A Polynomial Time Algorithm for Counting Integral Points
  in Polyhedra When the Dimension Is Fixed](https://doi.org/10.1287/moor.19.4.769),
  Theorem 1.2 and the following conclusion, supply the fixed-dimension
  counting result used in Section 3.

As a check on the algebra, direct integer evaluation and independent CNF
counts agreed on 1,600 small affine/homogeneous instances covering
1,951,872 packed binary-digit candidates. Separately, 51,864 residue
points checked the interval guards, and 270,400 candidates without
binary-digit prefiltering checked both reductions on small instances.
The finite tests are not used in the proofs.
