# Exact identity of vector square-convolution laws

Compare two fully specified forward laws
\[
             A+\sum_i v_i X_i^2 \quad\text{on }(\mathbb Z/N)^d,
             \qquad X_i\text{ independently uniform modulo }N,
\]
with binary-encoded \(N\), centers and directions. This includes output groups given in invariant-factor coordinates: embed the factor of modulus \(l\mid N\) by multiplying its coordinate by \(N/l\). Nothing is inferred from observations; the problem is equality of two given distributions, not a hidden-input or scheme question.

* **Odd or twice odd modulus.** The test takes deterministic polynomial bit time plus a nonadaptive batch of unit square-residuosity queries, all on the odd part \(M\) of \(N\), with batch size at most the smaller input-list length. There is no factorization in the reduction. A supplied factorization makes it unconditionally polynomial. Conversely one unit square-residuosity query at odd modulus is a comparison with one scalar term on each side.
* **Modulus divisible by four.** At every fixed \(N\) divisible by four, equality is coNP-complete, even for comparison with a specified translate of the same law. This uses the repository's existing fixed-table period theorem at \(N=4\). The uniform decision problem for all binary \(N\) is in coNP.
* **Freely oriented affine terms.** Over each fixed odd prime field, replacing each term by \(v_i X_i^2+w_iX_i\) gives coNP-completeness, already for equality to a specified translate with all \(w_i\) the same and each \(v_i,w_i\) linearly independent. The direction support sizes are at most four. Over \(\mathbb F_2\) this model is again linear. Over odd composite moduli, the parallel affine subcase \(w_i=\lambda_i v_i\) reduces to the homogeneous case by completing the square.

## 1. Exact signature on an odd primary group

Fix an odd prime \(p\) and a finite abelian \(p\)-group \(G\). Let each scalar be uniform modulo any \(p^k\) killing the group. Drop zero directions. For each nontrivial cyclic subgroup \(C\le G\), choose a generator \(c_C\), the same for both inputs. Write \(v_i=\lambda_i c_C\) for terms generating \(C\), and attach to \(C\) its count \(n_C\) and sign
\[
                   \sigma_C=\prod_{\langle v_i\rangle=C}
                                                  (\lambda_i/p).
\]
Here \((\cdot/p)\) is the Legendre symbol, and an empty product is one. The complete signature is the center \(A\) and all pairs \((n_C,\sigma_C)\). A change of generator scales both signs by the same factor when the counts match.

For a character \(\chi\), the Fourier factor of \(v_i X_i^2\) is a normalized Gauss sum of conductor \(p^h=|\chi(\langle v_i\rangle)|\). Its modulus is \(p^{-h/2}\), and phase 1 for even \(h\), including \(h=0\). At odd \(h\) its phase is \(\omega_p(u/p)\) for a fixed \(|\omega_p|=1\), where \(u\bmod p^h\) is the unit numerator of the phase \(\chi(v_i)\). Indeed summing over the last \(p\)-digit kills every first representative not divisible by \(p\) when \(h\ge2\), giving the unnormalized recursion \(G_h(u)=pG_{h-2}(u)\). At \(h=1\) counting square roots gives the Legendre dependence, and its squared absolute value is \(p\) by changing variables \((x,y)\mapsto(x-y,x+y)\) in \(|G_1|^2\).

For \(C\ne\{0\}\) cyclic let
\[
     f_C(\chi)=1_{\{\chi\notin\operatorname{Ann}C\}},\qquad
     h_C(\chi)=\log_p|\chi(C)|=\sum_{j=0}^{\log_p|C|-1} f_{p^jC}(\chi).
\]
The family \(f_C\) is linearly independent over \(\mathbb C\) and also over the algebraic closure of \(\mathbb F_2\). For the latter identify the abstract character group with its odd-order root-of-unity realization over that field; annihilation tests do not change. Fourier inversion is valid because \(|G|\) is invertible. It sends \(f_C\) to \(\delta_0-|C|^{-1}1_C\). In a nontrivial relation choose an inclusion-maximal \(C\) with nonzero coefficient and evaluate at a generator of \(C\). Only groups containing \(C\) contribute, so the coefficient of \(C\) must be zero, a contradiction. Thus the triangular transformation with diagonal one proves independence also of \(h_C\), with reduction modulo two in characteristic two.

The squared Fourier modulus of the output is \(p^{-\sum_C n_C h_C(\chi)}\). Equality in modulus forces all counts equal by the complex independence. Their common conductor phases then cancel in the ratio, leaving
\[
                   \chi(A-A')\prod_C(\sigma_C/\sigma_C')^{h_C(\chi)\bmod2}.
\]
If the ratio is one, the \(p\)-power root \(\chi(A-A')\) cannot equal \(-1\). Thus the center character is trivial for every \(\chi\), giving \(A=A'\). The parity relation then forces all class signs to agree by independence in characteristic two. The converse follows from the same Fourier formulas. It is the **product** of square classes per cyclic group that matters, not the list of individual classes.

By CRT, the primary projections of uniform \(X_i\) are independent, and this remains true after squaring. The original law is consequently the product of its primary laws.

## 2. Reconstructing the odd tests without factoring

Work modulo \(M>1\) odd. Reject unequal centers after reducing them modulo \(M\). For the mixed list of nonzero directions from both sides, form
\[
          g_i=\gcd(M,v_{i1},\ldots,v_{id}),\quad o_i=M/g_i,\quad u_i=v_i/g_i
\]
using integer representatives. At \(p\mid M\) the projected order is \(p^{e_i}\), \(e_i=v_p(o_i)\), and \(u_i\) has a unit coordinate at \(p\) if \(e_i>0\). Two positive-order directions generate the same local cyclic group precisely when \(e_i=e_j=e>0\) and all two-coordinate minors of \(u_i,u_j\) vanish modulo \(p^e\). In that case a unit coordinate of one primitive vector gives the proportionality modulo \(p^e\); primitivity of the other forces the ratio to be a unit. Conversely proportionality forces these minors. Directions of order 1 are dropped locally.

For an input positive integer \(a\), \(\operatorname{Sat}_M(a)=\gcd(M,a^{\lceil\log_2 M\rceil})\) selects the full prime-power factors of \(M\) whose primes divide \(a\); compute it by modular powering. Put \(D_{ij}=\gcd(M,\text{all minors of }u_i,u_j)\), with \(D_{ij}=M\) if the minors list is empty. Refine \(M\) into pairwise coprime blocks by all splittings from the saturations of
\[
              o_i,\qquad o_i/\gcd(o_i,o_j),\qquad
                                            o_i/\gcd(o_i,D_{ij}),
\]
using all ordered pairs. In a block \(B\), every prime now agrees on every zero test, valuation comparison, and needed minor test. For example the last saturation selects exactly the primes where the minors have insufficient valuation for \(o_i\). There are at most \(\log_2 M\) blocks. Group the directions of positive order in each block by these common tests, and reject any count mismatch. Equivalently the block orders \(\gcd(B,o_i)\) must agree in each class, and that common order must divide \(D_{ij}\).

For each matched nonempty class in \(B\), its members have common \(Q=\gcd(B,o_i)>1\), with the same prime support as \(B\). Set \(w_i=v_i/(B/Q)\bmod Q\), a legitimate exact division on the original representatives. Each is primitive modulo \(Q\); the normalized minors vanish modulo \(Q\). Take a reference \(w_0\) in the class and use extended gcd to find a row \(c\) with \(c\cdot w_0=1\bmod Q\). Then \(\lambda_i=c\cdot w_i\) satisfies \(w_i=\lambda_i w_0\bmod Q\), since the minors vanish; each \(\lambda_i\) is a unit by primitivity. These ratios give the class signs at each prime dividing \(B\), even when the prime-power orders are different at different primes. Any representative of \(a=\prod_i\lambda_i\bmod Q\), taking the terms from both inputs, is a unit modulo \(B\). Its Legendre signs are the class sign ratios, since the signs are their own inverses. A unit is a square modulo an odd prime power exactly when its reduction is a square at the prime: lift a unit root one level at a time using its invertible derivative \(2x\). Thus this class requires exactly one square-residuosity check on \(B\).

To pack the queries, arbitrarily number the classes in each block and combine equal-numbered checks by CRT, padding absent checks by the residue 1. All queries then have modulus \(M\); the number is at most the smaller input-list length, and the whole batch is constructed without answers. Prime-support splitting, minors, extended gcd, and CRT all use polynomially many operations of polynomial bit length. Unit symbol tests are easy given the factorization. For the reverse reduction, \(X^2\) and \(aX^2\) on \(\mathbb Z/M\) with \(a\) a unit have equal law precisely when every prime symbol of \(a\) is one. The reduction is not a procedure for deciding unit square-residuosity without such an oracle.

## 3. The two-primary part

At modulus 2, \(X^2=X\) and the law is uniform on the affine span of the directions and the center. Binary row reduction compares the spans and their cosets.

To verify a witness of inequality at a higher two-power \(2^k\), provide one frequency \(a\in(\mathbb Z/2^k)^d\) with differing Fourier values. For a term, let \(2^h\) be the order of \(\chi_a(v_i)\), with phase numerator \(u\) odd for \(h>0\). At \(h=0\) the factor is 1, and at \(h=1\) it is zero. For \(h\ge2\) its magnitude is \(2^{-(h-1)/2}\); its phase is the eighth-root exponent \(+1\) or \(-1\) for even \(h\) according to \(u=1\) or \(3\bmod4\), and \(u\bmod8\) for odd \(h\). The \(h=2,3\) formulas are immediate by listing squares. For \(h\ge4\), the odd terms cancel in cycles under shifting by \(2^{h-2}\), alternating signs, and the even terms give twice the unnormalized sum at \(h-2\). Thus the verifier compares zeros, sums of magnitude exponents, and a phase numerator modulo \(2^{\max(k,3)}\), including the center character. At an odd primary factor, a witness instead names a prime divisor and verifies the primary signature using known-prime operations. By CRT at least one witness exists for unequal laws; both witness types have polynomial bit length and verifiers.

At \(N=4\) the scalar square law is \((1/2,1/2,0,0)\). Its Fourier support includes order four and the trivial character but excludes order two. Therefore the [fixed-table period dichotomy, §2](fixed-table-forward-periods.md) gives coNP-hardness for checking a specified translate when directions vary. If \(4\mid N\), embed all coordinates of the same instance by multiplying them by \(N/4\); a scalar uniform modulo \(N\) still reduces to uniform modulo 4. This gives the stated fixed-modulus hardness with no change to the direction-list model.

## 4. A prime-field hardness boundary for affine terms

For fixed odd \(p\), at frequency \(a\) the Fourier factor for \(vX^2+wX\) is nonzero precisely when
\[
                         a\cdot v=0\ \Longrightarrow\ a\cdot w=0 .
\]
Use completion of the square when the quadratic coefficient is nonzero; use the linear character sum when it vanishes. Independence of the inputs makes the output's Fourier support the conjunction of these implications.

Use positive one-in-three SAT. To ensure clauses have distinct variables, replace repeated positions by fresh copies and impose equality of a copy \(y\) and its original \(x\) by the two one-in-three clauses \((x,b,c),(y,b,c)\) with fresh \(b,c\). These have an extension exactly for \(x=y\). Write the frequency coordinates as \(t,x_1,\dots,x_l\) and compare to the output shifted by one in the \(t\) coordinate. A distinguishing frequency must have \(t\ne0\). To force a Boolean variable, for each \(j=2,\ldots,p-1\) include the implication with quadratic coefficient \(x_i-jt\) and linear coefficient \(t\); thus \(x_i/t\in\{0,1\}\). For a clause on \(i,j,k\), use \(L=x_i+x_j+x_k-t\) and for every \(b\in F_p^\times\) include the factor with coefficients \(L-bt,t\). For \(t\ne0\) these forbid every nonzero \(L\). Since three Boolean values sum to one in \(F_p\) exactly when one is true (also at \(p=3\)), the translated laws differ exactly for satisfiable formulas. Every quadratic direction is independently oriented from the common \(t\)-direction, and its support size is at most four.

At fixed \(p\), membership in coNP for two arbitrary supplied affine lists follows with a character witness and exact arithmetic in the fixed-degree \(p\)th cyclotomic field. Products of the finite sums have polynomial coefficient bit lengths. At \(p=2\) the map is linear. Over odd \(N\) the parallel relation \(w_i=\lambda_i v_i\) instead gives the original square terms after shifting each input by \(\lambda_i/2\) and subtracting \(v_i\lambda_i^2/4\) from the center. The needed \(\lambda_i\), if not supplied, solve only linear congruences.

## Comparison and replay

The scalar Gauss recurrences needed here are included above. The [scalar affine quadratic comparison](affine-quadratic-law-identity.md) allows arbitrary forms in one output coordinate; it does not recover the cyclic-group multiplicities and signs in a growing output group. The [vector progression comparison](vector-progression-law-identity.md) uses different scalar laws and a different cyclotomic identity. Two-primary hardness applies the [fixed-table theorem](fixed-table-forward-periods.md) rather than claiming a new lower-bound reduction there. The positive one-in-three source is [Schaefer, The Complexity of Satisfiability Problems](https://doi.org/10.1145/800133.804350).

Run **verify-vector-square-law-identity.py** with Python 3 and no external packages. It compares exact small complete laws with the signature, verifies the packed factorization-free oracle inputs against a separate trial-factorization oracle on small fixtures, evaluates the two-adic Gauss sums in the exact cyclotomic ring, and replays the finite-field implications.
