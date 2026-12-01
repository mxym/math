# Exact quantum readout from low-rank reflection contacts

A circuit can have **exponentially large individual reflection spaces** without having expensive intersections between successive correction spaces. This gives an exact, gate-table-precheckable simulation criterion independent of path count, Pfaffian conversion, or an approximately discarded state norm.

Consider a real quantum circuit in a product interaction frame. Its prescribed gates are $R_i=I-2P_i$, for $1\le i\le m$, where $P_i$ is a product of one-qubit rank-one projectors and identities. We use the physical computational or X eigenstates on the controlled sites, and product all-plus input. In particular, both Z-basis and X-basis multi-controlled phase reflections are allowed. Terminal $X_t$ or $Z_t$ is a physical one-bit bias (a terminal local Hadamard interchanges the readouts). The elementary local frames and chosen gate factorization are part of the description; arbitrary alternative factorization is not assumed.

Define the **contact-basis count**
\[
 C=m+\sum_{j<i}\operatorname{rank}(P_iP_j).
\]
The products appearing in this expression are never formed as full operators. If any wire carries orthogonal controls in both $P_i$ and $P_j$, the product is zero. Otherwise the rank is $2^{n-|S_i\cup S_j|}$, where $S_i$ and $S_j$ are their controlled wire sets, since every wire outside the union is free and every wire inside has rank-one product. Thus $C$ and a prescribed cost-cap refusal can be computed from the gate table in $O(nm^2)$ elementary operations. Products may have small rank even when each projector has exponential rank, and the projectors need not commute.

## Correction-space recurrence

Write $\phi$ for the known product input and $w_i=P_i\psi_{i-1}$ for the vector subtracted in the $i$th reflection. Then
\[
 \psi_i=\phi-2\sum_{j\le i}w_j,\qquad
 w_i=P_i\phi-2\sum_{j<i}P_i w_j .
\]
The first term $P_i\phi$ is a single product vector. Because $w_j$ belongs to the range of $P_j$, the term $P_i w_j$ belongs to the range of the **product** $P_iP_j$. If the product is nonzero, that range has a direct product basis: fix the control vector from $P_i$ on its controlled sites, the vector from $P_j$ on sites controlled by $P_j$ alone, and put the computational basis on the remaining free wires. No orthogonalization across different pairs is needed. For each orthogonal basis vector $b$ of this one pair range, the coefficient of $P_iw_j$ is
\[
 \frac{\langle b,P_iw_j\rangle}{\langle b,b\rangle}
 =\frac{\langle b,w_j\rangle}{\langle b,b\rangle}.
\]
The equality holds because $b$ is already in the range of $P_i$. If $w_j$ is stored as a sum of product vectors, compute this overlap by factored one-wire inner products.

Allocate one basis slot for $P_i\phi$ and $\operatorname{rank}(P_iP_j)$ slots for each incoming pair. This yields all the $w_i$ in at most $C$ total product-vector slots. The output $\psi_m$ is then their known signed sum plus $\phi$. Evaluate a physical one-wire bias by the product-state matrix elements of $X_t$ or $Z_t$ in this sum, with the true Born normalization, not by separate absolute branch magnitudes. Combining equal explicit product vectors is optional.

Computing overlaps and the final readout takes $O(n C^2)$ arithmetic operations and $O(n C)$ representation bits for the product-vector layouts, plus coefficient storage. The count test can therefore use both memory and arithmetic budgets. For computational/X controls choose unnormalized local vectors $|0\rangle,|1\rangle,|0\rangle+|1\rangle,|0\rangle-|1\rangle$, keeping the common all-plus input normalization $2^{-n/2}$ separately. Every gate divides coefficients by at most $2^n$. True unnormalized amplitude coordinates after gate $i$ have denominator dividing $2^{ni}$, and explicit pair coefficients are their overlaps against integral vectors divided by squared norms at most $2^n$. Polynomial bit length follows: the individual correction vectors are subprojections of unitary-evolved input (norm at most $2^{n/2}$ in this convention), with at most another $O(\log(C+1))$ bits for partial overlap sums. Thus this is an exact polynomial-time single-output family whenever $C$ is polynomial in the description length. It does not need small rank of the total Hilbert-space span of the ranges $P_i$.

## Positive high-rank example and the honest gate-table boundary

Let $k=2^r$, with $r$ address wires, two disjoint data banks $A,B$ of $k$ wires each, and one common physical target $t$. Use two families of projectors indexed by $j=0,\ldots,k-1$:

- $P_j$ sets the address to computational $j$, sets all of $A$ to plus except the $j$th wire to $|1\rangle$, and sets $t$ to $|1\rangle$. It is identity on $B$.
- $Q_j$ sets the address to X-basis label $j$, sets all of $B$ to plus except the $j$th wire to $|1\rangle$, and sets $t$ to plus. It is identity on $A$.

The sequence alternates $P_0,Q_0,P_1,Q_1,\ldots$ as reflections. Same-family products for distinct indices are zero (orthogonal address conditions). Every cross-family product has rank one, while every individual projector has rank $2^k$. These cross-family projectors do not commute: the product and its transpose have different one-dimensional ranges because, among other controls, their target and address directions differ, and the cross overlaps are nonzero. This is not an enumeration of short paths: choosing either both gates or neither in each of the $k$ index pairs gives $2^k-1$ nonempty time-ordered projector products with nonzero operator. All successive overlaps on each wire along those products are nonzero. In contrast $C=2k+k^2$.

For $r=5$ the exact check uses 70 physical wires, 64 reflections of individual rank $2^{32}$, and $C=1088$. The physical all-plus $X_t$ bias is about $0.02450$ (the script prints its exact fraction), not the value 0 or 1 obtained by retaining only the first or only the second family. The first-family-only value is zero because in each address branch the remaining control probability on $A$ is $1/2$; the second-family-only gates leave $t$ an X-plus eigenstate. The represented output uses 1,058 distinct unnormalized product terms after equal terms combine. This demonstrates the positive criterion for explicitly factored macro gates; it is not a claim that raw triple-bank instances can be rearranged to satisfy it.

For the actual frozen $(15,16)$ and $(18,10)$ alternating Fourier frames, each raw projector controls only a triple and has no orthogonal conflict with any other projector (common sites either have the same control or have Z and X controls). The preflight count with that word is respectively **2,898,000** and **11,747,388**, before any Gram work, already above $2^{15}$ and $2^{18}$. The compiler declines at the bare configuration-count threshold and no full frozen state is evaluated. These are prescribed representation counts, not lower bounds for alternative pair recombination, a physical approximation, or classical algorithms for BQP in general.

Run **python3 verify_factor_reflection_contact_basis.py**. It compares 40 independent small arbitrary product-reflection circuits against direct exact computational-array evolution, reproduces the structured high-rank case and its two single-family controls, and applies the prechecked rejection to the original frozen gate tables.
