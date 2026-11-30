# Fast public left-inverse certificates in dyadic residue rings without a modulus factorization

For a fully supplied public module matrix, there is a useful distinction between **algebraic** preprocessing and changing a noisy observation law. We give an exact classical fast-matrix certificate for the first task. An auxiliary cyclotomic ring with uniformly large residue fields can be chosen without finding those fields or factoring the modulus. A uniformly chosen public projection then allows ordinary block elimination, and the resulting certificate descends to the original ring. For the usual iid public matrix over any fixed odd modulus, the deterministic block algorithm typically works directly, with no auxiliary ring or randomness.

## 1. Statements

Let \(q\ge2\) be a binary-encoded integer, \(n\) a power of two, and
\[
 R=(\mathbb Z/q\mathbb Z)[X]/(X^n+1).
\]
A supplied \(r\)-by-\(k\) matrix \(A\) over \(R\), \(r\ge k\ge1\), has a **public split-column certificate** if there is a \(k\)-by-\(r\) matrix \(L_A\) over \(R\) satisfying \(L_AA=I_k\). This is equivalent to column rank \(k\) in every residue field of \(R\): a unit minor gives a local inverse at each maximal ideal, and the finite ring is the product of its Artinian local rings. This equivalence is for the proof, not a requirement to get those local data.

Put \(b=1+\lceil\log_2 q\rceil\) and \(\omega_0=\log_2 7\). Tilde bounds suppress powers of the logarithms of the displayed dimensions and \(b+2\). The auxiliary degree in the algorithm below is \(d=\widetilde O(b)\).

**Theorem A (every split-column input).** On every supplied \(A\) having this certificate, there is a Las Vegas classical algorithm constructing one in expected bit time
\[
 \widetilde O\!\left(ndb(1+\lceil r/k\rceil)k^{\omega_0}
                       + k d^3 b\right)
 \ \subseteq\
 \widetilde O\!\left(nb^2(1+\lceil r/k\rceil)k^{\omega_0}
                       + k b^4\right).                           \tag{1}
\]
No factorization of \(q\) or \(X^n+1\), no splitting-field presentation, and no supplied invertible minor are needed. A time cap of \(\widetilde O((P+1))\) times (1) gives a failure probability at most \(2^{-P}\) on those inputs. The bounded algorithm returns either an **exact, explicitly verified** \(L_A\), or no certificate. On an input not having the certificate, it cannot return one. The fast cap does not promise an exact certificate of nonexistence. In the square case the answer is the unique inverse of the given public matrix. One may retain a slower exact fallback, but it is not part of the bound for ruling out a nonsplit input.

**Theorem B (the fixed odd-modulus iid design).** For every fixed odd \(q\), draw every entry of \(A\) independently uniformly in \(R\), exactly as in the standard public module design. A deterministic block algorithm, run on the first \(k\) rows, produces a verified certificate directly over \(R\) except on a set of designs of probability at most
\[
                    \min\{1,\ k C_q e^{-c_q n}\}.                \tag{2}
\]
Its cost for the first square inverse is \(\widetilde O_q(n k^{\omega_0})\); completing to a left inverse by zero padding is linear in the additional output length. If the public systematic representation \(A(A_{[k]}^{-1})\) is desired, multiplying the further rows has cost \(\widetilde O_q(n(1+\lceil r/k\rceil)k^{\omega_0})\) in total. This statement is about the ordinary random design, not a design conditioned to split or a claim that all matrices in the ensemble have a certificate. In particular (2) tends to zero exponentially for polynomially growing \(k\).

Only \(q,n,A\) are inputs. There is no response, noise draw, unknown signal, or recovery task. In a stipulated forward model, these are public algebraic certificates about the noiseless linear map, not operations on the noisy response. Arbitrary coordinate changes need not preserve a Gaussian law. The bit bounds require no assumption about the noise or a shared or fixed label, and have no statistical error other than a stated cap on the public computation. The decision oracle, lattice sampling and quantum steps of the Ring-LWE hardness reductions are not removed.

## 2. An auxiliary residue-field enlargement

Here and below, all tests of invertibility in actual computations stay in explicit coefficient rings. The residue fields are used only to prove that a random choice works.

Take
\[
 H=\lceil\log_2(8rkn(b+1)+8)\rceil,\qquad B=2^{8H}.
\]
Choose a prime \(\lambda\) uniformly in \([D,2D]\), with \(D=\lceil C b H^5\rceil\) for a sufficiently large absolute constant \(C\), and discard it if \(\lambda\mid q\). Put \(d=\lambda-1\) and form the monic extension
\[
                 R'=R[Z]/(1+Z+\cdots+Z^{\lambda-1}).              \tag{3}
\]
The inclusion \(R\hookrightarrow R'\) as constant polynomials is injective and \(R'\) is free over \(R\). No roots of the defining polynomial are computed.

Let \(Q\) denote a residue-field size of \(R\). There are at most \(b\) **different** \(Q\)'s. For an odd \(p\mid q\), \(X^n+1\bmod p\) has distinct roots of exact order \(2n\) (also when \(n=1\)), so every irreducible factor has the same degree \(\operatorname{ord}_{2n}(p)\). At \(p=2\) the polynomial is \((X+1)^n\), and the only size is 2. Nilpotent factors and higher prime exponents do not change these sizes. At a residue of size \(Q\), (3) has distinct roots of exact order \(\lambda\) as long as \(\lambda\nmid q\). Its irreducible residue factors all have degree \(\operatorname{ord}_{\lambda}(Q)\). Any maximal ideal of \(R'\) lies over one of \(R\), and every resulting residue has size \(Q^{\operatorname{ord}_{\lambda}(Q)}\).

If \(Q\ge B\), this size is already at least \(B\). For each \(Q<B\), exclude primes \(\lambda\) dividing \(Q^j-1\) for some \(1\le j\le8H\). There are at most
\[
      b+\sum_{\substack{Q<B\\Q\ {\rm different}}}\sum_{j=1}^{8H}
                  \log_2(Q^j-1)=O(bH^3)                         \tag{4}
\]
excluded primes, including those dividing \(q\); \(Q^j-1=1\) contributes zero. A remaining \(\lambda\) has order greater than \(8H\) at each small \(Q\), so every field of \(R'\) has cardinality at least \(B\). The prime number theorem in \([D,2D]\) gives \(\Omega(D/\log D)\) candidate primes, so the excluded fraction is at most \(1/8\) for all sufficiently large \(H\). Use any deterministic polynomial primality test in rejection sampling of a uniform integer in this interval; the expected cost in \(\log D\) is polynomial. There is no need to test exclusion (4). In particular the algorithm does not find which primes divide \(q\). To make all uniform constants literal, the finitely many \(H\) below a fixed absolute cutoff can use ordinary exact additive linear algebra on the left-inverse certificate equations. The cutoff bounds every input dimension and \(b\), so this does not change (1).

Finally \(R'\) has at most \(bnd\) maximal ideals, since over each \(p\mid q\) the coefficient algebra has \(\mathbb F_p\)-dimension \(nd\), and the sum of residue-field degrees is at most that dimension. Hence on the good auxiliary choices
\[
                      \frac{k b n d}{B-1}\le \frac18             \tag{5}
\]
for all sufficiently large \(H\). Indeed \(d\le 2CbH^5+2\), while \(knb<2^H\) and \(b<2^H\).

## 3. One verified projection and block inversion

Conditional on any chosen extension, draw \(T\) uniformly in \((R')^{k\times r}\) and compute
\[
                              M=TA .
\]
If the input is split, its base change to \(R'\) is split. Thus every \(T\)-row maps **surjectively** to a uniform length-\(k\) row of \(M\), with equal additive fibers. The rows of \(M\) are uniform and independent, even though \(A\) is fixed. For each residue field \(F\) of size \(Q'\) and each \(1\le j\le k\), the reduction of the leading \(j\)-square submatrix of \(M\) is uniform over \(F^{j\times j}\). Its noninvertibility probability is at most
\[
        1-\prod_{i=1}^j(1-(Q')^{-i})
                         \le \sum_{i=1}^j(Q')^{-i}
                         < 1/(Q'-1).                            \tag{6}
\]
By (5) and a union bound, all leading square determinants are units with conditional probability at least \(7/8\) on a good auxiliary choice. Nothing requires independence across those overlapping submatrices.

On any matrix with these unit prefixes, ordinary balanced Schur recursion gives an inverse with \(\widetilde O(k^{\omega_0})\) ring operations and at most \(k\) scalar inversions. In detail, split the matrix as \(\begin{pmatrix}U&V\\ W&D_0\end{pmatrix}\), invert \(U\) recursively, and then invert \(D_0-WU^{-1}V\). For each leading submatrix after the split, the determinant of the corresponding leading block of the Schur complement is the original prefix determinant divided by the unit \(\det U\), so the promise is inherited. Products, additions and the standard block inverse identity use Strassen multiplication, with no division by a nonunit. If a scalar at a leaf is nonunit, abort the attempt. The same bound applies to aborted attempts because no subproblem is repeated within one attempt. This algorithm does not need to perform separate determinant computations on all prefixes.

When the recursion succeeds put \(L'=M^{-1}T\). Then \(L'A=I_k\). Apply the coefficient-of-\(Z^0\) map in the explicit free basis of \(R'\) to each entry of \(L'\), and call the result \(L_A\). This map is \(R\)-linear and fixes \(1\); it need not be a ring homomorphism. Since \(A\) is over \(R\), it follows that \(L_AA=I_k\) **over \(R\)**. Verify this equality explicitly. In the square case the inverse itself already lies in the base, but rectangular descent is valid without such uniqueness. It does not assert that \(T\) or \(M\) descends.

There is a positive absolute lower bound on the success probability of the whole trial for every split-column input by (4)–(6). Independent repetition is therefore Las Vegas on that promise. For a worst-case cap, allow a polynomial-in-\(\log D\) number of sampling proposals for the auxiliary prime so its timeout probability is at most \(1/32\) per trial. Finite uniform coefficient draws can be capped likewise, with at most a logarithmic factor in the number of coefficient draws for their collective timeout probability at most \(1/32\); each returned coefficient is sampled by ordinary exact integer rejection. Capping a stage returns no certificate, never an incorrect one. A fixed \(O(P+1)\) number of independently capped trials achieves error \(2^{-P}\).

## 4. Explicit bit costs

Multiplication in \(R'\) has bit cost \(\widetilde O(ndb)\). Pack its nonnegative coefficient representatives into integers with separate \(X,Z\) strides and enough bits per product slot (for example \(2b+\lceil\log_2(nd+1)\rceil+4\)). The product is an integer convolution with no overlap between the raw polynomial coefficients. Reduce by negacyclic folding in \(X\), and in \(Z\) first use \(Z^\lambda=1\) and then replace \(Z^{\lambda-1}\) by the negative sum of the lower powers. Reduction modulo \(q\) keeps the coefficients bounded. This applies to the lower dyadic degrees as well. No FFT root modulo \(q\) is an input.

For the scalar inversions, use the dyadic norm-halving identity, valid over any commutative coefficient ring \(S\):
\[
 a(X)=a_0(Y)+X a_1(Y),\quad Y=X^2,\qquad
       a(X)a(-X)=a_0(Y)^2-Y a_1(Y)^2.                            \tag{7}
\]
The norm is in \(S[Y]/(Y^{n/2}+1)\). An element \(a\) is a unit if and only if the norm is a unit in the smaller ring. The forward direction follows because \(a(-X)\) is a unit and a unit belonging to the smaller ring has its inverse there, by projecting to the constant coefficient in the free basis \(1,X\). The reverse is the displayed product identity, which also lifts the inverse. This proof includes residue characteristic two and does not divide by two. At degree one we have reached \(S=(\mathbb Z/q)[Z]/(\Phi_\lambda(Z))\).

For inversion in \(S\) itself, form the \(d\)-square multiplication matrix of the supplied \(S\)-element over \(\mathbb Z/q\). Its column for \(Z^j\) is found by the same short shift and fold. A deterministic additive solve uses \(O(d^3)\) modular operations and \(O(d^2)\) extended gcds of integers of \(O(b)\) bits. One can see this directly: in the pivot column combine entries \(u,v\) with an integral determinant-one two-row matrix of first row the Bézout coefficients for \(g=\gcd(u,v)\) and second row \((-v/g,u/g)\). Ignore an all-zero pair. Iterating compresses the active column to one entry \(g\), which is a pivot precisely when \(\gcd(g,q)=1\). If it is not a unit the active square matrix is not invertible; if it is, eliminate and proceed. At the end apply the operations to the specified right-hand column for \(1\). Only ordinary modular arithmetic and gcds are used, never a prime-factor oracle. Thus a leaf costs \(\widetilde O(ndb+d^3b)\) including all (7) levels. Under no extension, the base case is a single integer gcd and inverse.

The rectangular products \(TA\), \(M^{-1}T\), and the final explicit check can be blocked into \(\lceil r/k\rceil\) square products. Combining this with the \(k\) leaves and the block multiplication size recurrence gives (1); in particular \(k n d b\) is absorbed by \(n d b k^{\omega_0}\). For no extension the same count yields the stated cost over \(R\).

## 5. The direct iid guarantee and literature scope

In the fixed odd-\(q\) case there is \(c>0\), depending only on \(q\), such that every residue field of \(R\) has cardinality at least \(e^{cn}\) and the number of residue fields is bounded in \(n\). For each fixed odd \(p\mid q\), the degree \(\operatorname{ord}_{2n}(p)\) doubles at every doubling of \(n\) after the first fixed dyadic threshold. To see this, for \(a\ge1\) the valuation \(v_2(p^{2^a}-1)=v_2(p-1)+v_2(p+1)+a-1\), by repeated squaring of numbers congruent to one mod 8 after the first square; this gives order linear in \(n\) eventually. There are \(n/\operatorname{ord}_{2n}(p)\) fields over this \(p\). Finitely many initial \(n\) can be absorbed into the constants. Apply (6) to the \(k\) leading square submatrices of the original public top block. This gives (2), without imposing any independence among those prefixes and without a factorization step in the deterministic algorithm.

[Strassen/Bunch--Hopcroft fast block inversion](https://doi.org/10.1090/S0025-5718-1974-0331751-8) is classical. Over a field, one can also use field pivoting directly. Over a product or nonreduced ring a nonzero entry need not be a unit, and a common unit minor need not exist even in a split column. For example, \((2,3)^{\mathsf T}\) over \(\mathbb Z/6\) is split but neither entry is a unit. [Bini--Del Corso--Manzini--Margara, §5](https://doi.org/10.1090/S0025-5718-00-01235-7) use Graeffe halving for a scalar cyclic ring; [Pornin--Prest, §3](https://eprint.iacr.org/2019/015) give cyclotomic norm descent. Formula (7) is this known technique, here stated over the finite coefficient rings and not asserted as an invention. The addition is the explicit auxiliary-residue enlargement simultaneously covering *unfactored* \(q\), the fast verified rectangular projection and descent, and the direct fixed-odd-modulus uniform design guarantee. The previously [given algebraic existence and Smith certificate](ring-lwe-deterministic-residue-smith.md) and [public image regeneration](ring-lwe-public-image-compression-regeneration.md) do not need this time analysis; ordinary canonical module calculations already give exact polynomial algorithms. We do not claim an improvement over arbitrary optimized matrix algorithms in the split or field case, nor a new speed bound for the usual scalar unit pivot in the [Ring-LWE Toolkit, Lemma 2.24](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf). The faster matrix bound addresses growing public module rank with the stated coefficient-ring interface, not a replacement of a search, average-case decision, or quantum step.

The accompanying checker uses only generated finite algebras and public matrices. It checks norm inversion at even and odd moduli, finite residue orders, the uniform projection fibers and nested Schur certificate, and verifies descent. The asymptotic prime estimate and bit bound are proved above, not inferred from those fixtures.
