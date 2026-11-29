# An obstruction to selecting even one factor by a fixed parametric integer-linear schema

## Scope

A fixed-dimensional integer program can be solved in time polynomial in its input bit length. This suggests seeking a fixed integer-linear schema with coefficients that are integer polynomials in the input integer $N$, where **one** feasible witness gives a proper divisor. The obstruction below concerns this precise input model. It does not concern arbitrary bit-polynomial preprocessing or factoring algorithms.

A single-parameter Presburger family $S_N\subseteq\mathbb Z^d$ is defined by a fixed formula whose atoms are linear equalities or inequalities in the quantified and free integer variables, with coefficients and constants in $\mathbb Z[N]$. Boolean operations and quantifiers are allowed. Let $F(N,x)$ be an integer readout defined on feasible points by a fixed formula of the same kind (for example, an integer-polynomial-in-$N$ affine combination of the coordinates). We consider two readouts: the integer $F(N,x)$ itself, or $\gcd(N,F(N,x))$.

**Theorem.** For either readout, there is a constant $B$, depending on the fixed formulas, such that whenever $N=pq$ with distinct primes $p,q>B$ and $S_N\ne\varnothing$, at least one point of $S_N$ fails to give a proper positive divisor of $N$. In particular, no such schema is both feasible and sound for **every feasible point** on all sufficiently large balanced products of two distinct primes. The result does not require a promise about feasibility or soundness on prime inputs.

## Proof

An eventually quasi-polynomial (EQP) integer function agrees, for all sufficiently large integers, with one rational polynomial on each residue class modulo a fixed positive period. Bogart, Goodrick and Woods, [Theorem 1.15, Property 3](https://arxiv.org/pdf/1608.08520), prove that a fixed single-parameter Presburger family has an EQP selection whenever its fiber is nonempty. Apply their theorem to the graph family

$$T_N=\{(x,y):x\in S_N,\;y=F(N,x)\}.$$

Since $F$ is defined on every feasible point, $T_N$ and $S_N$ have the same nonemptiness. The selected integer coordinate $y(N)$ is an EQP. Thus it suffices to establish the following two facts about **any** fixed EQP integer function $y$.

1. **Direct readout.** Fix one of the finitely many residue classes and its polynomial $P(N)$. If $P$ is constant, $P(N)$ is smaller than both primes in magnitude once the primes are large enough. If $P$ is nonconstant, there are $c>0$ and $N_0$ with $|P(N)|\ge cN$ for $N\ge N_0$. The only possible proper positive divisors are $p,q$, each of which is at most $N/\min(p,q)$. For $\min(p,q)>1/c$ neither can equal $P(N)$. Take the maximum of the finitely many thresholds.

2. **Gcd readout.** On one residue class write $y(N)=A(N)/D$, where $A\in\mathbb Z[T]$ and $D>0$ is a constant integer. Once $p,q>D$, $D$ is a unit modulo both primes. Because $N=pq$, $A(N)\equiv A(0)$ modulo both $p$ and $q$. If $A(0)=0$, both primes divide $y(N)$, and the gcd is $N$. If $A(0)\ne0$ and both primes are larger than $|A(0)|$, neither divides $y(N)$, and the gcd is $1$. Again take the maximum over the finitely many residue classes.

In both cases the particular EQP-selected feasible point fails, which suffices to refute universal soundness of the schema. Balanced pairs with both primes arbitrarily large exist: if every sufficiently distant dyadic interval contained at most one prime, the sum of reciprocal primes would converge. This contradicts Euler's product argument, since convergence would bound every partial harmonic sum by a uniformly bounded product over primes. Choose two distinct primes in an arbitrarily distant dyadic interval; their ratio is less than two. $\square$

## Computational and bibliographic boundary

For a fixed existential linear system, the proposed positive step was real: its coefficients have $O(\log N)$ bits, and [Lenstra's fixed-dimensional integer programming theorem](https://doi.org/10.1287/moor.8.4.538) can find a feasible point in polynomial time in this bit length. The preceding proof shows why such feasibility, under this univariate coefficient restriction and with a universally sound readout, cannot guarantee a proper divisor on unrestricted two-large-prime inputs.

The theorem does **not** exclude a schema mixing good and bad feasible points plus an independently justified way to choose a good one. It does not exclude coefficients depending on input bits through general preprocessing, growing schema dimensions, multiple genuinely independent input parameters, or other readouts not covered by the definition. The EQP selection result is from Bogart–Goodrick–Woods; the two residuewise arguments above are its elementary applications to proper-divisor readouts. This note makes no priority claim about the general EQP theorem or integer programming.
