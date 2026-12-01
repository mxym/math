# First gate-table visibility of a color-rotated readout

The fixed-three rotation on the [minimal nine-wire symmetry sector](FactorFixedThreeColorRotation.md) has no physical single-bit signal at the corresponding clock phase: the common ordered-color wire symmetry is transitive. The next issue is separating two questions without another search for waiting times:

1. For a fixed layout, do a reachable state and its color-rotated state even have different physical one-bit probabilities at the corresponding phase?
2. Can the actual continuously running clock implement the rotation on that layout with a usable error and time bound?

Here we answer the **first** question independently of any pulse assumption. At 12 wires two exact layout classes do permit a nonzero physical signal, first at depth four. This does **not** show the rotation is reachable on either of these classes or that its readout margin meets an additive .05 bias promise.

## Observable criterion

For complete cyclic matchings $A,B,C$ and $U_j=K D_j$, write $\psi_d$ for the all-plus trajectory after $d$ banks. A physical order-three wire permutation $P$ with $B=P(A), C=P^2(A)$ conjugates successive clock phases. Let $b_d(t)=\langle\psi_d|Z_t|\psi_d\rangle$. Then the exact ideal readout difference between $\psi_d$ and $P^r\psi_d$ at *the same physical output coordinate* is $b_d(t)-b_d(P^{-r}t)$. This criterion also applies after a fixed continuation with the correspondingly advanced phase, because conjugating the state and the subsequent banks is equivalent to rotating the continued state. Any wire automorphism preserving all three ordered banks fixes $\psi_d$. Therefore if $t$ and $P^{-r}t$ lie in the same ordered-color wire orbit, this difference vanishes for all $d$ without any numerical test.

A nonzero gap is a genuine readout witness, not a state-overlap proxy. If an application of the rotation were later constructed with uniform norm error $\varepsilon$ on the relevant states, the exact reference vs rotated gap could decrease by at most $2\varepsilon$. This consequence is conditional on actual implementation.

## General local depth-three formula

There is an exact minimal gate-only test at the first three banks. Only pair-linearity between every pair of the three matchings is assumed in this formula, not color covariance. At all physical wires $b_1(t)=1/2$ and $b_2(t)=0$. To obtain the depth-three value, take the measured triple $(t,u,v)$ of $C$ and the triples of $B$ through $u$ and $v$. Let $A(i)$ denote the source $A$ triple through $i$.

- If the other two positions of $B(u)$ do not meet $A(v)$ or those of $B(v)$ do not meet $A(u)$, then $b_3(t)=1/4$.
- Otherwise write $B(u)=(u,a,b)$ with $a\in A(v)$ and $B(v)=(v,c,d)$ with $c\in A(u)$. These two crossings are unique by pair-linearity. If either $b$ or $d$ belongs to $A(t)$, again $b_3(t)=1/4$.
- In the remaining case $b_3(t)=1/4-1/128$ when $A(b)=A(d)$, and $b_3(t)=1/4-1/256$ when the two source triples differ.

Here is a direct derivation. The first-bank state is a product over $A$ of $\phi=H^{\otimes3}\mathrm{CCZ}|+++\rangle$. Its computational distribution within a triple is half the point mass at $000$ plus half uniform, so every nonempty local $Z$ product has expectation $1/2$. Also $\langle X_i\rangle_\phi=0$ and $\langle X_i Z_j\rangle_\phi=1/2$ for distinct sites of a common triple. The latter follows by applying the local Hadamards and conjugating $X_j$ by the cubic phase: the $Z_i$-weighted controlled-phase sign averages to $1/2$. The first and second readout values follow because $D Z$ commutes, $U_C^\top Z_t U_C=X_t\mathrm{CZ}_{u,v}$, and the measured triple at depth two meets three independent source triples.

Conjugating $X_t\mathrm{CZ}_{u,v}$ through the second bank gives
\[
 \frac{Z_t}{2}\left(I+X_u\mathrm{CZ}_{a,b}+X_v\mathrm{CZ}_{c,d}
         -X_uX_v\mathrm{CZ}_{a,b}\mathrm{CZ}_{c,d}\right)
\]
with the two pairs denoting their $B$ partners. The two single-$X$ terms vanish on the source product: their lone $X$ has no other operator in its $A$ triple. In the double-$X$ term both reciprocal crossings are needed, because $t,u,v$ are in different $A$ blocks. When they exist, expand each $\mathrm{CZ}_{ij}=(I+Z_i+Z_j-Z_i Z_j)/2$. Only terms carrying $Z_a$ and $Z_c$ survive; both paired $X_i Z_j$ expectations are $1/2$. The whole double term before its outside $-1/2$ is therefore
\[
 \frac1{16}\left\langle Z_t(1-Z_b)(1-Z_d)\right\rangle_{\psi_1}.
\]
The expectation is zero if either leftover partner is in $A(t)$, $1/4$ if they are in one other block, and $1/8$ if they are in two other blocks. This proves the formula without forming an amplitude state. It does not generalize the same local cost to an unbounded number of periods.

For nine wires the $A$ and $B$ triple incidence is the complete $3\times3$ graph, so a reciprocal crossing always uses $A(t)$ for the remaining ports. For 12 wires it is $K_{4,4}$ minus a perfect matching. If neither leftover port belonged to $A(t)$, both $B$ triples would hit exactly the same three $A$ triples, which is impossible because each has a distinct missing neighbor. Thus $b_3(t)=1/4$ at nine and 12 wires for all pair-linear triples. A synthetic different 15-wire order-three covariant layout in the verifier realizes both nonzero corrections; one output orbit has gap $1/128$ already at depth three.

## Minimal 12-wire classification and exact readout

Widths are divisible by three. Pair-linearity already requires at least nine wires, and at nine the transitive ordered-color wire subgroup makes every such comparison invisible. On 12 wires an order-three color permutation must have either three or four three-cycles: two fixed wires cannot lie in one triple of $A$, since their pair would then repeat in $P(A)$. Thus there can be at most four fixed wires. Normalize the three-cycles to consecutive numbered triples. A commuting wire relabeling freely permutes equal cycles, rotates each three-cycle, and permutes the fixed wires. Its centralizer sizes are 972 and 1944 in the two cases.

There are $12!/(6^4\,4!)=15{,}400$ complete first banks. For either of the two cycle types, 1,296 yield a pair-linear cyclic triple. Exhaustive orbit partition under the centralizer gives the following five classes. Representatives are the lexicographically least banks in each orbit; the script regenerates them and their ordered-color wire symmetries. The last column is the maximum exact $|b_4(t)-b_4(P^r t)|$ over every physical output coordinate and $r=1,2$.

| Three-cycles of $P$ | First-bank orbit size | Number of ordered-color wire automorphisms | Physical wire orbit sizes | Depth-four bias gap |
|---:|---:|---:|---:|---:|
| 3 | 972 | 1 | 12 orbits of size 1 | $25/1024$ |
| 3 | 324 | 12 | one of size 12 | 0 |
| 4 | 486 | 4 | 3 of size 4 | $5/1024$ |
| 4 | 648 | 12 | one of size 12 | 0 |
| 4 | 162 | 12 | one of size 12 | 0 |

In the first row, one concrete $A$ is $(013)(269)(4,8,10)(5,7,11)$. Wires 7 and 6 are in the same physical $P$ orbit and have at depth four exact biases $23/128$ and $159/1024$. The three transitive classes have zero color-rotation signal at any depth, not just depth four. For the two remaining classes the signal appears at depth four, and both can be checked by a 12-wire exact integer Walsh evolution of the all-plus seed with only those four banks. Even with an exact rotation these gaps do not distinguish two branches under independent $\pm.05$ bias error; they do refute a universal symmetry-based invisibility on all fixed-three color-covariant layouts.

Run **python3 verify_factor_color_rotation_visibility.py** for an independent finite check of the class and readout tables and for exact comparison of the analytic depth-three motif against six small non-frozen 15-wire words. No waiting-time search, reachable larger color rotation, full frozen benchmark, speedup, or P vs BQP conclusion is claimed.
