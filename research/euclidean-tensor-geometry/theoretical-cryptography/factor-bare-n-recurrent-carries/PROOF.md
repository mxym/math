# Recovering recurrent carries in an unknown prime digit product

A zero carry at the most significant end supplies a short **bounded integer prefix** in reverse order. If those reversed carries form an unknown rational linear recurrence, twice the recurrence order suffices to reconstruct the entire sequence. Thus the numerical size of most of the carries, and even the recurrence coefficients, need not be supplied or enumerated. This gives two deterministic bit-polynomial recognition and factorization results on structurally restricted integer classes.

## 1. Setup and results

Let \(N\ge2\) be the only input, \(L=\lceil\log_2(N+1)\rceil\), and \(b\ge2\) a fixed public radix or one obtained from a fixed deterministic bit-polynomial rule at length \(L\). Assume \(b\le(L+2)^C\) for some fixed \(C\). Write \(m=1+\lfloor\log_b N\rfloor\). The ordinary radix digit polynomial of an integer \(a\ge1\) is \(\Phi_a(X)\), with least significant digit as the constant coefficient. Define the **actual** unknown raw product and its outgoing carries by
\[
 W_N(X)=\prod_{p^e\parallel N}\Phi_p(X)^e=\sum_j w_jX^j,\qquad
 w_j+k_{j-1}=d_j+b k_j,\quad k_{-1}=0,\quad d_j=[X^j]\Phi_N .
\]
Here \(j=0,\ldots,m-1\); nothing depends on evaluating a received sample or choosing a secret. Since \(W_N(b)=N\) and \(w_j\ge0\), its degree is at most \(m-1\) and \(k_{m-1}=0\). Put \(c_i=k_{m-1-i}\) for \(0\le i<m\). Conversely a candidate carry string reconstructs
\[
                       W=\Phi_N+(b-X)\sum_{j=0}^{m-1}k_jX^j .       \tag{1}
\]

In this note a finite string has order at most \(r\) if it is the restriction of an infinite sequence annihilated by a monic rational polynomial in the forward shift of degree at most \(r\). Equivalently some recurrence of order \(d\le r\) holds at all positions where its \(d+1\) consecutive entries are supplied (if \(d\) is bigger than the string length, extend it arbitrarily to \(d\) entries). The zero sequence has order zero.

**Theorem A (one arbitrary spectrum).** Let \(r\ge1\) be a public integer bound computable in polynomial bit time. Testing whether the actual reversed carry string has order at most \(r\), and fully factoring \(N\) if it does, take time
\[
          b^{\binom{\min(m,2r)}2}\operatorname{poly}(L,r).
                                                                        \tag{2}
\]
In particular, \((\log_2 b)\,r^2=O(\log(L+2))\) suffices for a deterministic polynomial in the binary input length. For fixed \(b\), this includes \(r=O(\sqrt{\log(L+2)})\). No stability condition is placed on the roots; carries may have linear rather than logarithmic bit length.

**Theorem B (unknown short and near-stable pieces).** Fix positive integers \(K,r\) and a nonnegative integer \(D\). Let
\[
                   R_m=1+D\lceil\log_2(m+1)\rceil/m .
\]
Suppose the actual reversed string can be partitioned into at most \(K\) contiguous pieces. Each piece of length at most \(2r\) can be arbitrary. Every longer piece must have a recurrence of order at most \(r\); for all such pieces except the **last in reverse order** its recurrence can be chosen with every characteristic root in \(|z|\le R_m\). There is no spectral restriction on the last piece. There is a deterministic bit-polynomial algorithm to recognize this class and obtain the full integer factorization on membership.

Existence of a partition is the promised condition, not a given hint. The radix can also be unknown among any fixed, polynomially bounded **numerical** range of bases, or among a polynomially enumerable subset, if the relevant bound is satisfied uniformly. Take the union of the corresponding promised classes by testing each base. These are exact classifications under the stated promises, not results on ordinary unrestricted factorization.

## 2. The arithmetic prefix and uniqueness

The carry inequality \(k_{j-1}+1\le b(k_j+1)\) is immediate from \(w_j\ge0\) and \(0\le d_j<b\). In reverse order,
\[
                         c_0=0,\qquad
                 0\le c_i+1\le b(c_{i-1}+1)\le b^i.                 \tag{3}
\]
In particular the first \(h\) carries have at most \(b^{0+1+\cdots+(h-1)}\) possible values: there are at most \(b^i\) choices at position \(i\). This bound only concerns a prefix, not the rest of the sequence.

We give the exact linear-recurrence facts used to go beyond that prefix.

* Two infinite sequences of orders \(d,d'\le r\) agreeing on their first \(2r\) terms must agree everywhere. Their difference is killed by the product of their two monic shift polynomials, of degree \(d+d'\le2r\). Its initial \(d+d'\) terms are zero, forcing the whole difference to vanish.
* Given \(2r\) rational prefix values, try each order \(d=0,\ldots,r\) and use exact rational linear algebra to test the homogeneous recurrence equations with unknown coefficients and known monic leading coefficient. At the first consistent order, extend any solution via the recurrence. This procedure returns the *unique* infinite order-\(\le r\) extension if one exists; if there is no solution then no such extension exists. The zero prefix is handled by order zero. This is the elementary linear-system form of minimal linear recurrence recovery; no assumption on nonsingularity of a leading Hankel minor is needed. For classical minimal recurrence algorithms see [Norton](https://arxiv.org/abs/1001.1597).
* The chosen lowest-degree monic polynomial is the minimal annihilator of the returned infinite sequence. An annihilator of smaller degree would already have fitted the prefix. The minimal annihilator divides every annihilator, by Euclidean division in \(\mathbb Q[X]\) applied to the shift. Thus the extension has some permitted near-stable annihilator exactly when its minimal annihilator has all roots in the indicated disk. The same statement about a finite piece of length greater than \(2r\) follows by the uniqueness just proved; the hypothetical permitted extension and the reconstructed extension must be identical.

Coefficient bits are controlled even for unstable recurrences. For integer prefix entries of at most \(S\) bits, one rational solution of the linear systems with order \(\le r\) has coefficient bit lengths \(\operatorname{poly}(r,S)\): solve on a nonsingular rank minor, setting nonpivot variables to zero, and bound that minor by Hadamard's inequality. For specific matrices this is simply fraction-free Gaussian elimination. Take a common denominator \(H\) for all coefficients. A companion matrix is \(H^{-1}\) times an integer matrix with \(\operatorname{poly}(r,S)\)-bit entries. After \(t\le m\) steps a common denominator is \(H^t\) and the integer numerator is bounded by the \(t\)-th power of the integer row-sum norm times the initial maximum. Thus the first \(m\) predicted values and equality tests have polynomial bit length in \(L,r,S\).

To prove Theorem A, enumerate the bounded prefix of length \(h=\min(m,2r)\) using (3). If \(m\ge2r\), use the unique recovery just given. If \(m<2r\), the whole string was enumerated; directly solve the recurrence equations for that finite string, accepting orders \(d>m\) as explained in §1. Orders greater than \(m\) can always be replaced for this membership test by order \(m\). Discard noninteger and negative outputs, wrong endpoints, and vectors violating (3); build (1) and apply the exact candidate verification in §4. In the counted enumeration \(S\) is \(O(r\log b)\) (or smaller if the whole string is shorter). Thus the bound (2) includes exact arithmetic and verification. With the true prefix, the true string is not lost.

## 3. Propagation through multiple unknown segments

The near-stable premise needs only a uniform estimate on growth inside the **nonfinal** long pieces. If an order-\(d\) recurrence has roots \(\lambda_1,\ldots,\lambda_d\) of modulus at most \(R_m\), its generating function for the infinite extension is
\[
       \frac{P(z)}{\prod_{i=1}^d(1-\lambda_i z)},\qquad \deg P<d.
\]
Here the coefficients of \(P\) are obtained by multiplying the first \(d\) terms by the denominator. If the first \(d\) terms have magnitude at most \(A\), the numerator coefficients are bounded by a constant times \(A\) for fixed \(r,D\): the coefficient bounds in the denominator are \(\binom di R_m^i\) and \(R_m\) itself is bounded independently of \(m\). For \(d\ge1\) the degree-\(t\) coefficient of the inverse denominator is a sum of the \(\binom{t+d-1}{d-1}\) products of roots with total exponent \(t\). Its magnitude is at most \(\binom{t+d-1}{d-1}R_m^t\). For \(t\le m\),
\[
        R_m^t\le \exp(D\lceil\log_2(m+1)\rceil)
                 \le C_D(m+1)^{O(D)} .
\]
Consequently throughout that piece the absolute entries are bounded by \(A\,P_0(m)\) for a known polynomial \(P_0\) depending only on \(r,D\). The proof does not require a gap between individual roots, distinct roots, or actual decay. Degree zero is the zero case.

Enumerate the \(O_K(m^{K-1})\) possible partitions (up to \(K\) pieces), working right to left in the ordinary digit order, i.e. forwards in the reversed string. If the preceding piece ended with carry \(A_0\), the first \(2r\) entries of the next piece are bounded above by \(b^{2r}(A_0+1)\), by iterating (3). On the first piece use the initial zero carry. Enumerate its first \(\min(\ell,2r)\) entries for length \(\ell\), recovering a longer piece by §2, or using the entire prefix on a short one. Check the required near-stable property when it applies. It is an exact test: for the rational minimal annihilator \(p\), exclude simultaneous real zeros of
\(\operatorname{Re}p(u+iv)\) and \(\operatorname{Im}p(u+iv)\) with \(u^2+v^2>R_m^2\).
This is a fixed-variable, fixed-degree real-algebraic decision problem, computable in polynomial bit time by [Renegar's real-algebraic decision theorem](https://www.sciencedirect.com/science/article/pii/S0747717110800033). The square boundary equality is allowed, not rejected.

For every accepted nonfinal piece, a long one multiplies the preceding numerical bound on absolute values by at most \(b^{2r} P_0(m)\) up to additive constants, and a short one fits its already bounded seed values. Thus through at most \(K-1\) accepted preceding pieces all seeds, including those of the final piece, have *numerical* size polynomial in \(L\) because \(b\le(L+2)^C\). Only the last piece may grow faster than polynomial after those seeds, and the bit bound of §2 still applies to it. Each partition has polynomially many joint seed choices for fixed \(K,r,D,C\), proving the bit complexity. A rejected branch is never used to set seed ranges; the universal genuine bound is enough even in a direct nonadaptive enumeration.

## 4. Verifying the factorization and the actual promise

Reject a candidate whose carries or raw coefficients reconstructed by (1) are not nonnegative integers, or whose endpoints do not give the stipulated carry recurrence. A genuine \(W_N\) necessarily appears somewhere in the enumeration on both promises. For each candidate, factor its primitive part over \(\mathbb Q\) using [Lenstra–Lenstra–Lovász](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/LLLL.pdf). Remove and account for the primes below \(b\) in its positive integer content by trial division up to \(b\), rejecting any remaining content. This costs polynomial time in \(L\) by the numerical bound on \(b\); no general integer factorization is used to factor the content. Evaluate each resulting primitive integer polynomial factor with positive leading coefficient at \(b\). Require each evaluation to be a prime \(\ge b\) and the complete list with multiplicities to multiply to \(N\), using [AKS primality](https://annals.math.princeton.edu/2004/160-2/p12) and exact integer arithmetic.

For the true \(W_N\) all these tests pass. For \(p<b\) its digit polynomial is the constant \(p\). For any \(p\ge b\) its digit polynomial is primitive, since its coefficient gcd divides \(p\) and no positive digit is as large as \(p\). The arbitrary-base Cohn theorem of Brillhart, Filaseta and Odlyzko makes it irreducible over \(\mathbb Q\); the base scope is recorded in [Filaseta's follow-up](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/849CD3FAA7BA276FAB6B25535ED732C2/S0008414X00033320a.pdf/further_generalization_of_an_irreducibility_theorem_of_a_cohn.pdf). Gauss's lemma therefore separates exactly the listed small primes in the content and leaves the other prime digit polynomials as primitive irreducibles.

Finally, from a candidate's verified prime list recompute the raw product of their actual ordinary digit polynomials and recompute its exact carries. Require equality to (1) and the enumerated carry string. This makes acceptance a witness to the claimed recurrence promise for the **true** product, not just to existence of an unrelated polynomial that evaluates to \(N\). The finite polynomial degrees are \(O(m)\); after positivity, coefficients of any candidate of value \(N\) are at most \(N\). These verifications use polynomial bit time. A nonmember need not be factored.

## 5. Examples and what differs from prior work

The repository's [piecewise-polynomial carry theorem](../factor-bare-n-piecewise-polynomial-carries/PROOF.md) already uses (1), (3), Cohn factorization and the final exact verification. Its backward interpolation bounds *all* carries by a polynomial. The mathematical increment here is the unknown-recurrence uniqueness from the short prefix, the increasing order in Theorem A even with an unrestricted spectrum, and the uniform propagation across unknown near-stable spectra and a final unrestricted piece in Theorem B. Piecewise polynomials of degree at most \(a\) are recovered with \(r=a+1\) in Theorem B; their characteristic root is 1. This does not restate the known polynomial factorization, recurrence reconstruction, or digit irreducibility theorems.

The two structural restrictions behave differently already for pure nonnegative raw carry identities. In base 2 take the ordinary digit string of \(m\) ones. The reverse sequence \(c_i=i\bmod 2\) obeys (3), yields a nonnegative raw polynomial via (1), and satisfies the period-two recurrence. It does not admit any partition into uniformly finitely many pieces of uniformly bounded polynomial degree as \(m\to\infty\), since its forward differences of every positive order are nonzero on each corresponding consecutive run. The reverse sequence \(c_0=0,c_i=2^{i-1}\) for \(i\ge1\) also gives a nonnegative raw polynomial for the all-ones digit string and has order two (annihilator \(X(X-2)\)), with exponentially large carries. These symbolic examples are **not** asserted to be prime digit products.

For a fixed actual prime-product example, the two small primes 11 and 900557659 generate the 34 reversed binary carry positions
\[
  0,\quad
  \underbrace{1,1,1,2,1,\ldots,1,1}_{32\ {\rm entries\ of\ period}\ 5},
  \quad 0 .
\]
Here the period repeats the block \((1,1,1,2,1)\), truncated after 32 entries. This is a three-piece witness with \(r=5,D=0\); the long piece is annihilated by \(X^5-1\). Trial primality checks, raw multiplication, the endpoint normalization, and the recurrence all have a small reproducible certificate. We make no assertion about the asymptotic abundance of primes or integers satisfying the new promises. The companion file checks only fixed and generated arithmetic examples, takes no external inputs, and does not implement an integer factoring procedure.
