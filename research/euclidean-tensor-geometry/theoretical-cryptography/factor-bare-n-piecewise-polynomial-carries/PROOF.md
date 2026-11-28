# Polynomial-bit recognition from a compressed carry sequence

## 1. Input and promise

Fix integers b≥2, D≥0, K≥1. For n≥1, let Φ_n(X) be the polynomial of the ordinary base-b digits of n, from lowest digit upward. For N≥2 let L=1+floor(log_b N) and d_j=[X^j]Φ_N. Let
```
W_N(X)=∏_{p^e || N} Φ_p(X)^e
```
be the unknown raw digit product. Its coefficients w_j are nonnegative integers and W_N(b)=N. Its degree is at most L−1 because a positive coefficient at degree L or higher would already contribute at least b^L to its evaluation.

Use the outgoing carry convention: k_(−1)=0, and for j=0,…,L−1,
```
w_j+k_(j−1) = d_j+b k_j,       k_j≥0.
```
These are the usual Euclidean-division digits and carries. Indeed carrying from the low position upward produces digits in [0,b−1]; their congruence to N modulo b^L gives the stated d_j by uniqueness. Telescoping then gives k_(L−1)=0 since the evaluation is strictly below b^L. Put k_j=0 for j≥L. In particular, with C(X)=∑_(j=0)^(L−1) k_j X^j,
```
W_N(X)=Φ_N(X)+(b−X) C(X).
```
This is an identity in Z[X], not just a congruence at some precision.

The promise is that the index set {0,…,L−1} admits a partition into at most K nonempty contiguous intervals and, on each one, j↦k_j is the restriction of a rational polynomial of degree at most D. The polynomial must take integer values on its piece because the carries do; it need not have integer coefficients or be integer-valued elsewhere. The endpoints of each piece are inclusive and a breakpoint belongs to exactly one interval. Short pieces are permitted. The only input is N: neither the partition nor any coefficient, prime, carry, factorization or advice is supplied.

**Theorem.** Membership and, on membership, the complete prime-power factorization are computable deterministically in time polynomial in the binary length of N for fixed b,D,K.

## 2. Uniform bound by backward interpolation

For any nonnegative raw product giving this carry sequence, the identity above implies
```
k_(j−1) ≤ b k_j+d_j ≤ b k_j+b−1.
```
Equivalently k_(j−1)+1≤b(k_j+1). The inequality also holds at j=L with d_L=0, both carries zero. Thus if a piece [u,v] is immediately followed by a carry k_(v+1)≤B, every one of the last m=min(D+1,v−u+1) values in the piece has k_j+1≤b^(D+1)(B+1). This holds for the rightmost piece with a virtual boundary k_L=0.

If the piece has length at most D+1, these are all its values. Otherwise apply interpolation with right-to-left integer positions x=0,1,…, setting h(x)=k_(v−x). The last D+1 values give h(0),…,h(D), and in Newton form
```
h(x)=∑_(a=0)^D Δ^a h(0) binom(x,a).
```
The coefficients Δ^a h(0) have absolute values at most 2^a times the sample maximum. For integer 0≤x<L, |binom(x,a)|≤L^a, so on this piece
```
1+max k_j ≤ U L^D(B+1),       U=1+b^(D+1)∑_(a=0)^D 2^a.
```
The same inequality covers the short-piece case, including D=0 and L=1. Apply it to successive pieces from right to left. Since there are at most K, a universal finite bound is
```
0≤k_j ≤ B_* = U^K L^(DK).
```
Nothing bounds the pieces' lengths by a constant, nor assumes a nonzero carry is itself a single radix digit.

## 3. Enumeration; verify the prime factors and the actual promise

Enumerate 1 through min(K,L) pieces by their breakpoints. There are at most K L^(K−1) possibilities. For each piece enumerate its final min(D+1,length) values in {0,…,B_*}, at most (B_*+1)^(K(D+1)) choices for the full partition. Fill each long piece by the Newton formula and each short piece by the supplied nodes, rejecting any extrapolated value outside [0,B_*] or any noninteger value. Also require k_(L−1)=0. Both enumeration counts are polynomial in L with b,D,K fixed.

Build W=Φ_N+(b−X)C from each resulting carry string, rejecting negative coefficients, and factor over Q. In the deterministic polynomial-time rational factorization theorem one may compute the positive content c(W) by gcd and factor the nonzero primitive part into primitive integer irreducibles with positive leading coefficients. This does not require factoring c(W) as an integer; for this test, remove by trial division only the finitely many primes below the fixed radix b, and reject a remaining nonunit content.

For a genuine W_N, every Φ_p with p≥b is nonconstant and irreducible over Q by Cohn's digit-polynomial criterion in its arbitrary-base form. It is primitive: any common divisor of its digits divides p, and all digits lie in [0,b−1]. For p<b, Φ_p is the constant p. By Gauss's lemma the content of W_N therefore has exactly the primes below b which divide N, with their multiplicities. Each positive-leading primitive irreducible factor of W_N is exactly the digit polynomial of a prime ≥b. This proves that the true candidate gives all prime factors by evaluating the irreducible factors at b, without a search over subsets of polynomial factors. Multiplicities in the polynomial factorization are the integer multiplicities; distinct primes cannot have the same ordinary digit polynomial.

For any candidate, retain evaluations only if each is a positive prime ≥b by deterministic primality testing, and require the extracted small primes and these values, with multiplicity, to multiply to N. Construct the ordinary digit polynomial of each proposed prime, multiply them with their multiplicities and rerun the standard carry recurrence. Require equality with the original candidate W and the candidate carry string. This certifies the promise for the **actual** prime digit product with the partition that was enumerated. If an unrelated candidate happened to produce the prime factors but with a different carry string, it does not certify membership through that candidate. Conversely the true carry string and a witnessing partition occur in the enumeration, and its candidate passes every test. Thus the algorithm cannot mistake a nonmember for a member.

All enumerated entries and W coefficients have O(log(L+2)) bits up to constants depending on b,D,K. Dense polynomial factorization has degree O(L) and polynomial input length, and its exact output has polynomial bit length. Evaluating such factors at fixed b and forming the final verified products take polynomial bit time. Reconstructing the actual W from a verified list also takes polynomial bit time: its nonnegative coefficients are at most N and its degree at most L−1. This proves the bit bound including the recognition checks.

## 4. Examples with long nonzero carries

In binary, take the two primes 6143=2^13−1−2^11 and 129023=2^17−1−2^11. Their product is the 30-bit integer 792588289. The actual carry entries from positions 0 to 29 are
```
0,1,2,3,4,5,6,7,8,9,10,10,10,10,10,10,10,10,9,8,7,6,6,5,4,3,2,1,1,0.
```
Five affine pieces with inclusive intervals [0,9], [10,16], [17,21], [22,27], [28,29] suffice. There are 28 consecutive nonzero carries. The factor difference 122880 exceeds sqrt(N), and neither factor is a Mersenne number. These are fixed certificates, not statements about the frequency of such input products.

For a symbolic illustration, multiply the two strings of ones of respective lengths a,b' with 2≤a≤b' in base 2. Without any assumption of primality, the raw convolution is a trapezoid; the outgoing carry is j on positions 0,…,a−1, a−1 on a,…,b', and a+b'−1−j on b'+1,…,a+b'−1. This follows directly by substituting the increasing, constant and decreasing convolution coefficients in the carry recurrence. If both evaluated strings happen to be Mersenne primes, this is an actual prime digit product with three affine pieces, as in the fixed example (a,b')=(13,17), in which 28 consecutive carries are nonzero. The symbolic identity does not imply infinitely many Mersenne primes, nor is identifying already specified Mersenne factors claimed as novel. In contrast, a single constant piece in this theorem can only be the old zero-carry case because its final carry is zero.
