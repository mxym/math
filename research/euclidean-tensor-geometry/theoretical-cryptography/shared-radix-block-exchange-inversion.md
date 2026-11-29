# Exact inversion of positive block-exchange products with shared radices

This note concerns an ordinary integer representation problem. The two radices may be very large; the cost depends on their sizes after dividing out their common part. It makes no claim that arbitrary integers have the required representation.

## Fixed radices

Let $A,B\ge2$ be integers, put $G=\gcd(A,B)$, and consider the map
$$
F_{A,B}(u,v)=(Au+v)(Bv+u),\qquad 1\le u<B,\quad 1\le v<A.
$$
If $A,B$ are powers of the same base, the two parenthesized integers are the two concatenations of the blocks in opposite order, with their specified widths.

**Theorem.** Given $N,A,B$ in binary, all pairs in the displayed box with $F_{A,B}(u,v)=N$ can be found in deterministic
$$
O\big((1+A/G+B/G)L^3\big)
$$
bit operations with elementary arithmetic, where $L$ is the total input bit length. There are at most $2(1+A/G+B/G)$ such pairs. In particular, this is polynomial in the bit length even for exponentially large radices when the two reduced radices $A/G,B/G$ are polynomially bounded.

**Proof.** Write $U=uv$. Direct expansion yields
$$
N=(AB+1)U+Au^2+Bv^2.
$$
Since $U<AB$, $Au^2<ABB$ and $Bv^2<ABA$, every solution has
$$
\frac{N}{AB}-(A+B+1)<U\le\frac{N}{AB}.
$$
Reduction of the expansion modulo $G$ gives the independent condition $U\equiv N\pmod G$. The half-open interval has length $A+B+1$. It contains at most
$$
\left\lceil\frac{A+B+1}{G}\right\rceil=A/G+B/G+1
$$
integers in that single residue class. Its endpoints and the first admissible residue can be computed exactly by integer division; one need not traverse the other integers of the interval.

For any positive surviving $U$, put $W=N-(AB+1)U$. The two quantities $Au^2$ and $Bv^2$ must be the two roots, in some order, of
$$
T^2-WT+ABU^2=0.
$$
Thus the integer discriminant test, the two possible orders of the roots, and the exact square tests after division by $A$ and $B$ list at most two pairs per $U$. Require positive coordinates in the stated box and check the original equality, so every accepted pair is valid, even at double-root and endpoint cases. Conversely, the true $U$ survives the interval and congruence tests, and its true ordering survives these final tests. No primality assumption is used.

All numbers in the tests have $O(L)$ bits: in particular $U\le N$ and the radices are part of the input. Binary search for integer square roots takes $O(L)$ elementary schoolbook products of $O(L)$-bit integers; divisions, gcd and the remaining operations also fit an $O(L^3)$ budget per candidate. This proves the time and output bounds. $\square$

## Radix widths need not be given

Fix an integer base $b\ge2$ and an integer $C\ge0$. For input $N$, let $\ell$ be its binary length. Consider only pairs $A=b^a,B=b^d$ with positive exponents and $b^{|a-d|}\le\ell^C$. Any valid positive representation satisfies $AB<N$ and hence $a+d<\log_b N$. There are $O(\ell^2)$ possible exponent pairs; generating the radix powers and testing the cutoffs requires only integer arithmetic. For each accepted pair one has
$$
A/G+B/G=1+b^{|a-d|}\le 1+\ell^C.
$$
Consequently the theorem gives a deterministic $O(\ell^{C+5})$ bit bound from $N$ alone to list the representations with this prescribed width restriction. Success gives an ordinary nontrivial multiplicative decomposition, because both parenthesized factors exceed one. A full prime factorization is not claimed when either factor is composite. Failure excludes this representation class only; it does not exclude other factorizations.

The structural reason for the bit bound is the combination of an archimedean interval for the block product $uv$ with one congruence modulo the common radix. Neither condition alone restricts the search to polynomially many possibilities. For arbitrarily unequal radix widths the candidate bound can be exponentially large, and there is no assertion that general two-factor inputs satisfy the exchange pattern.
