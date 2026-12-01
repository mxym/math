# A native color rotation on the fixed-three symmetry sector

There is a nontrivial operation that a continuous **fixed-three** clock can approximate without the selectable six-wire phase trade. It acts on an explicitly identified reachable sector rather than on arbitrary physical states.

**Claim.** Take the canonical nine-wire row, column, diagonal schedule, with $U_j=H^{\otimes9}D_j$ and fixed cyclic order. Let $S$ permute physical wires by $(i,j)\mapsto(-i-j,i)$ over $\mathbb F_3$, cycling the three colors. Let $\mathcal I$ be the 48-dimensional common invariant subspace for the 18 wire permutations
\[
 (i,j)\ \longmapsto\ (a i+b,a j+c),\quad a\in\{1,2\},\quad b,c\in\mathbb F_3 .
\]
For either $r=1,2$, there are even durations $\ell\equiv r\pmod3$ on the **same continuously running clock** whose restriction to $\mathcal I$ approaches $S^r$ in operator norm, from any start phase. This includes the states reachable from all-plus. It is not a rate bound, a speedup, or universality. Moreover the rotation by itself does not distinguish single-wire readouts when one also advances the clock phase as required.

## Moving frame

Each of the 18 ordered-color symmetries commutes with every $U_j$, and their group is normalized by $S$. Their invariant vectors have constant computational amplitudes on each orbit of bit strings. There are 48 orbits (2 of size 1, 8 of size 3, 22 of size 9, 16 of size 18), so every starting all-plus trajectory stays in $\mathcal I$. On the ordered cycle, $U_{p+j}=S^j U_p S^{-j}$ for any start phase $p$. For $Q_p=S^{-1}U_p$, the exact elapsed-$\ell$ unitary is
\[
 F_{p,\ell}=S^\ell Q_p^\ell .
\]
All $Q_p$ are conjugate by $S$. It suffices to find even approximate returns of $Q_0$ on $\mathcal I$ in either nonzero residue class modulo three. Ordinary recurrence alone would not give this; a 3-torsion obstruction in the relative eigenfrequencies could prevent it.

## Integral spectral certificate on the sector

Use one amplitude per computational orbit (with norm weighted by the orbit sizes). In this basis $Q_0=W/\sqrt{512}$ with integral $W$. For representative $x$ of output orbit $I$ and an input orbit $J$ the entry is
\[
 W_{I,J}=\sum_{y\in J}(-1)^{(Sx)\cdot y+f_{\rm row}(y)} .
\]
Let $N=512$, and compute the exact characteristic polynomial of $W^2$. The verifier gives
\[
 \det(xI-W^2)=(x-N)^{10}\,x^{19} f(x+N^2/x)
\]
for a monic $f\in\mathbb Z[x]$ of degree 19. It constructs $f$ from exact traces and checks the following certificate without a symbolic algebra package:
- The coefficient of $x^{18}$ in $f$ is $4800$. Modulo 101 one has $x^{101^{19}}\equiv x\pmod f$ and $\gcd(f,x^{101}-x)=1$. Since 19 is prime, this proves irreducibility modulo 101 and over $\mathbb Q$.
- Modulo 23, $\gcd(f,f')=1$. Also $f(2N)=2^{160}\cdot23\cdot41\cdot6163607$ has 23-adic valuation one, and $f(-2N)=-9\cdot 2^{160}$ is a 23-adic unit.

For the 19 roots $t_i$ of $f$, take one eigenvalue $\mu_i$ from each reciprocal pair solving $\mu_i+\mu_i^{-1}=t_i/N$. These eigenvalues are on the unit circle: $W^2/N$ is the restriction of the actual orthogonal $Q_0^2$, written in a weighted basis. Neither $f(2N)$ nor $f(-2N)$ vanishes. The other ten eigenvalues of $Q_0^2$ are 1. None of the $\mu_i$ is a root of unity. Otherwise the minimal normalized trace root $t_i/N=\mu_i+\mu_i^{-1}$ would be an algebraic integer. Its rational trace is the noninteger $-4800/512=-75/8$ by irreducibility, a contradiction.

## Why the relative angles are independent

Let $E$ be the splitting field of $f$. At a place of $E$ over 23, the normalized valuation of 23 is one, and the roots $t_i$ have distinct reductions. One way to see this is to put all residue roots of the squarefree reduction in one finite residue extension, then lift them there by Hensel in the corresponding unramified 23-adic field. Exactly one root reduces to $2N$, and none to $-2N$. In
\[
 \Delta_i=t_i^2-4N^2
\]
the distinguished root gives valuation one, by the valuation of $f(2N)$, while all other $\Delta_j$ have valuation zero. Galois transitivity of the irreducible trace polynomial gives, for each index $i$, a conjugate place isolating $\Delta_i$ in this same way. Thus the 19 radicands are independent modulo squares in $E^*$: any nontrivial product has odd valuation somewhere.

Adjoining their square roots permits independent sign changes of all 19 radicals. For completeness, by induction in a multiquadratic extension the products of the previous square roots form a basis of distinct sign characters. If the next radicand had a square root already in that field, its square root would be a simultaneous $\pm1$ eigenvector for those sign changes, hence a base-field multiple of one such product. This contradicts square-class independence. It follows that there is an automorphism that inverts just $\mu_i=(t_i+\sqrt{\Delta_i})/(2N)$ and fixes every other chosen $\mu_j$.

If a product $\prod_i\mu_i^{a_i}$ were a root of unity, dividing its image under the single-index automorphism by itself would show that $\mu_i^{-2a_i}$ is a root of unity. Since $\mu_i$ is not torsion, this forces $a_i=0$ for every index. This checks the absence of *relations* of order divisible by three, not merely the absence of individual primitive cube roots in the spectrum.

## Restricted returns and what they do

The powers of $(\mu_1^3,\dots,\mu_{19}^3)$ are dense in the 19-torus. Indeed for every nontrivial integer character its averages on these powers tend to zero by the geometric-series identity and the independence just proved; trigonometric approximation of a continuous bump at a desired point yields a visiting power. For either desired residue for $h$ modulo 3, this makes $(\mu_i^h)_i$ arbitrarily close to $(1,\dots,1)$ as $h$ runs through that residue class. With $\ell=2h$ and $2h\equiv r\pmod3$, the real orthogonal normal form proves $\|Q_p^\ell-I\|_{\mathcal I}\to0$, and $F_{p,\ell}\to S^r$ on $\mathcal I$.

This rotation is not the identity on reachable states. For $\psi_j$ the state after the first $j$ banks from all-plus, exact inner products $\langle\psi_j,S^r\psi_j\rangle$ for $r=1,2$ are $11/32$ at $j=1$ and $41/128$ at $j=2$. Starting the pulse from the physical phase after $\psi_2$ therefore gives a nontrivial rotated state along the same fixed schedule at even total depths, with no intervening control.

There is a strict limitation for reading it out. The translation subgroup of the common symmetries is transitive on wires, so any one-wire marginal is the same on every wire for a state in $\mathcal I$. Applying $S^r$ leaves that marginal unchanged. After the pulse the physical clock phase has also advanced by $r$; all subsequent fixed banks are the consistently conjugated ones, so the same statement holds after any common number of continuation banks. Thus this is an actual coherent symmetry-sector operation, **not** a way to program a distinct final physical single-bit probability in this minimum device. Larger static graphs or less symmetric reachable sectors are not covered. This is distinct from the operator-norm obstruction for bare trades on the full space.

Run **python3 verify_factor_fixed_three_color_rotation.py**. It independently checks the physical nine-wire orbit action on 12 signed vectors, the trace-based characteristic polynomial at 16 modular determinant probes, all finite polynomial certificates, and the reachable-state overlaps. It does not simulate a long return, give a practical time bound on it, or use either frozen larger circuit.
