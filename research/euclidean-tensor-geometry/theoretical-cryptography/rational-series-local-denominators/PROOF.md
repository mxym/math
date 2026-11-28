# Effective local denominators of rational series

## 1. Statement

Let Σ be a finite alphabet and write M_w=M_(a1)…M_(al) for the product of an explicit finite rational matrix representation on a word w=a1…al, with M_ε=I. A rational series in this paper is the scalar function

    f(w)=u M_w v,

where u and v are a rational row and column. All entries and sizes are given in binary. For a prime p use |p|_p=p^−1 and write den(x) for the positive reduced denominator of a rational x (den(0)=1). Call p **bad** for f when sup_w |f(w)|_p is infinite.

**Theorem.** A deterministic polynomial bit algorithm, without factoring integers, returns positive integers B,D and a list of genuine word triples (s,w,t) with w nonempty, with the following properties.

1. The primes dividing B are exactly the bad primes. B need not be square-free or supplied with a factorization. D is coprime to B, and is the least positive integer for which D f(x) belongs to Z[1/B] for every x. Equivalently, for each prime p not dividing B, v_p(D)=max_x max(0,−v_p(f(x))).
2. The algorithm supplies a linear representation of D f over Z[1/B] with dimension equal to the rational Hankel rank. This is a computational version of an applicable classical PID realization theorem, not a new existence claim.
3. Each listed triple is equipped with the minimal monic recurrence polynomial π for the actual scalar sequence a_n=f(s w^n t) and with its first terms. Its bad prime support is exactly the set of primes dividing the denominators of π's coefficients, and the union of these supports equals the prime support of B. If k=deg π≥1 and p is in that support, let ρ_p be the largest p-adic absolute value of a root of π in an algebraic closure of Q_p. Let H=(a_(i+j))_(0≤i,j<k). Then H is invertible and, for every n≥0, one has

       max_(0≤i<k) |f(s w^(n+i) t)|_p ≥ ρ_p^(n−k+1) / ||H^−1||_p,             (1)

   where ||·||_p is the maximum-entry matrix norm. In particular ρ_p≥p^(1/k)>1. The list, its words and recurrence data have polynomial total binary size; it makes no assumption that the maximizing phase i is constant as n varies.

For the zero series take B=D=1 with empty certificate list and rank zero. The result concerns the scalar values, not every hidden direction of the input matrix representation. It does not assert the exact worst exponential rate over arbitrary words, or the extraction of an individually named prime from a composite B.

## 2. Minimization and observable words

Work first in a minimal rational representation. It can be obtained by exact Gaussian elimination in polynomial bit time. Generate the reachable column space from v by left multiplication by the letters and the reachable row space from u by right multiplication, retaining actual word columns and rows as bases. A new independent word vector is reached from a preceding selected basis vector, so the length of each chosen word is less than the original dimension. The subspace of reachable columns annihilated by all reachable rows is stable: if x is annihilated then u M_s M_a x=0 for all s and a. Quotient by this subspace using pivot rows and columns of the Hankel pairing. In the quotient, the vectors M_t v span the entire space, and u M_s span its dual. All basis selection and quotients use rational matrices of polynomial height: each actual word product above has polynomial length, and fraction-free minors give the bounds for the changes of basis. This is the usual Hankel minimization, recalled to distinguish observed from unobserved directions.

Write d for the minimal dimension and fix actual prefix words s_i such that the rows u M_(s_i) form a basis, and actual suffix words t_j such that the columns M_(t_j) v form a basis. Let P and Q be the corresponding invertible matrices of rows and columns. Thus

    (P M_w Q)_(i,j) = f(s_i w t_j).                                      (2)

For each prime p, the coefficients f(w) are bounded in p-adic absolute value if and only if the minimal matrices M_w are bounded. One direction follows by applying u,v. The other follows from (2) and the fixed inverses of P,Q. This argument uses genuine words and no change of alphabet. A prime outside the denominators of every original input entry cannot be bad, regardless of auxiliary denominators introduced by minimization.

## 3. Trace-state arithmetic

Let A be the unital rational algebra spanned by all M_w. An actual word basis is found by closing the span of I under right multiplication by the generators and keeping independent word matrices. Their lengths are at most d²−1 and their count at most d². Equip A with the trace pairing (X,Y)↦tr(XY) from the faithful defining representation. Its kernel J is the Jacobson radical. Here is one argument for the needed facts: over C a composition series for the defining module shows that the kernel of the action on the associated semisimple module is a nilpotent ideal, since each element of that kernel lowers the filtration. The kernel contains the radical, and equals it by maximality of the radical among nilpotent ideals. Every simple matrix block of the semisimple algebra then occurs on the associated module with a positive multiplicity, and the form there is a sum of positive-integer multiples of ordinary nondegenerate matrix trace forms. Thus its kernel is just the nilpotent ideal, and the trace-nullspace definition descends rationally. In particular J acts nilpotently and lowers the stable filtration J^i Q^d.

Choose from the actual basis matrices representatives B_1,…,B_r forming a basis modulo J, with B_1=I; this is possible since tr(I)=d≠0. They are chosen by independent columns of the trace Gram matrix beginning with I. The square Gram matrix G=(tr(B_i B_j)) of this quotient basis is invertible. Put

    T(w)=(tr(M_w B_j))_(j=1,…,r)  as a column.

Appending any letter a acts on T(w) by a computed rational linear map R_a. Indeed T determines the class in A/J via G^−1, and J is a two-sided ideal. Its first coordinate is tr(M_w). All word bases, Gram operations, and transfer matrices have polynomial bit sizes. We distinguish these state transfers R_a from the original representation matrices M_a.

For a positive integer b, set R=Z[1/b]. To strip the b-supported part of a positive integer m, repeatedly divide m by gcd(m,b) until the gcd is 1; this takes at most log_2 m divisions and uses no prime factorization. Given a vector x∈R^r, multiply it by the least common multiple of its denominators to make it integral; the multiplier is an R-unit. Conversely any rational coordinate whose reduced denominator still has a factor after this stripping is not in R.

We next give a deterministic polynomial procedure that either certifies tr(M_w)∈R for all words or returns an actual word whose trace is not in R. Start with the r columns T(B_i) for the representative words (including T(ε)); these are independent, since they are the columns of G up to transpose. If any seed coordinate is not in R, its two actual words immediately give a trace witness. Otherwise normalize each by an R-unit to an integer column, and start with their rank-r integer lattice L_0⊂Z^r. At each step, from an integer basis of the current L append all the candidate columns R_a x for just the basis vectors x. If some coordinate is not in R, produce a word as described below. Otherwise normalize each candidate to an integer column using an R-unit and add it to L, with a new integer HNF basis. The old integer L is retained, not rescaled. All operations preserve the intended R-span. At a fixed point the localized lattice is stable under the R_a and contains T(ε), so all T(w) have entries in R. The other implication is immediate: if tr(M_w) is always in R then T(w) always is, and no intermediate test can fail.

The finite-chain bound is absolute in the input sizes: the integer lattices grow within Z^r and every strict increase decreases [Z^r:L] by a factor at least 2. The logarithm of [Z^r:L_0] is polynomial by the determinant bound for normalized seeds. This bound applies before knowing whether or not a failure will occur. Maintain HNF multipliers, which can be computed in deterministic polynomial bit time. Canonical integer HNF bases between L_0 and Z^r have bit-length bounded by the index bound. The candidates before normalization therefore have polynomial heights as well.

To extract a word, a failing coordinate is a rational linear functional on a current basis vector. Each HNF basis vector is an integer combination of old basis columns and normalized letter images. If a functional of that combination is not in R, some summand's source vector has non-R image. At a normalized candidate m R_a x, the multiplier m is a unit in R, so discard it, replace the functional by its composition with R_a, and record the letter. Descending through the layers eventually reaches an actual seed T(B_i); reversal of the descent list appends the recorded letters in the right-multiplication order to that seed, followed by B_j selected by the failing coordinate. This yields a trace of an actual word not in R. The descent has length at most the number of HNF layers, uses exact rational nonmembership in R, and needs no exponential expansion of integer combinations. Keeping the original failing coordinate label fixed identifies B_j throughout. An actual witness is not the empty word, whose trace is the integer d.

## 4. Implications of trace integrality

For a prime p, nonintegral trace of some M_w forces a root of its characteristic polynomial to have p-adic absolute value bigger than 1, by the ultrametric inequality on the sum of eigenvalues. Then powers of that matrix are unbounded: in a finite extension of Q_p where an eigenvector exists, the max-norm inequality applied to it gives ||M_w^n||_p≥ρ^n. Thus p is bad for f by (2).

Conversely, if all traces are in R=Z[1/b], there is a polynomial-bit common rational denominator for all entries of M_w at every prime not dividing b. For clarity, the following is the localized version of the standard block argument for rational matrix monoids. Choose a rational basis adapted to the stable filtration J^i Q^d; the matrices are upper block triangular and every element of J is strictly upper block triangular. It can be found with polynomial bit-size by generating each flag level from actual products of a fixed rational basis of J applied to standard vectors, retaining independent columns at each step. The length of such products is at most d, and an adapted basis uses Gaussian elimination and minor bounds. Choose h≤d for the number of nonzero successive blocks.

The block diagonal of M_w depends only on its class in A/J. Its entries are a fixed rational linear map of T(w), obtained from G^−1 and the block diagonals of B_i. Let A_0 be a common positive integral denominator for the coefficients of that linear map. In the adapted basis all block diagonal subword products have entries in A_0^−1 R, because the projection to block diagonals is multiplicative (including the empty subword). Let A_1 clear denominators of the strictly upper parts of the letter matrices. Expand any word product by choosing the diagonal or strictly upper part at each letter. Products containing h strictly upper factors vanish, since diagonal factors preserve the component filtration and strict factors lower it. Each other term has at most h diagonal runs and h−1 strict factors. Every term, no matter how long the word, has entries in

    (A_0^h A_1^(h−1))^−1 R.

The same holds for their sum, without any bound on the number of terms. The change back to original minimal coordinates introduces only the fixed denominators of the change of basis and its inverse. This gives an explicit polynomial-bit cap C, uniform in all words. It remains valid after stripping the b-supported factor of C. Evaluating u and v bounds all scalar values at good primes. The cap is not claimed to be their least denominator.

## 5. Periodic scalar certificates and the exact bad support

Start with b=1 and run the trace-state procedure in §3 over R=Z[1/b]. If it says all traces belong to R, terminate. A returned word w has a trace denominator with a nontrivial part outside the current b-support. For each such middle word, compute the minimal monic recurrence polynomials π_(i,j) of the d² sequences

    a_n^(i,j)=f(s_i w^n t_j),   n≥0.

Polynomial computation is elementary: obtain the first 2d rational terms and for k from 0 to d solve the d equations
a_(n+k)+Σ_(j<k)c_j a_(n+j)=0 for 0≤n<d. The residual sequence is itself a linear readout of powers of M_w, so if its first d values vanish, its characteristic recurrence makes all values vanish. Thus the first solvable k yields the minimal monic annihilator. A zero sequence has π=1. This uses no polynomial or integer factoring. Such a monic polynomial is unique because a nonzero difference of two monic choices of the same least degree would give a lower degree annihilator.

The matrix minimal polynomial of M_w equals the lcm of the scalar monic annihilators. One divisibility follows since a matrix polynomial that vanishes annihilates every sequence. Conversely the lcm applied at n=0 gives u M_(s_i) lcm(M_w) M_(t_j) v=0 for all i,j, so (2) implies the matrix vanishes. In particular if M_w has an eigenvalue of p-adic absolute value greater than 1, at least one scalar π has that root. A monic polynomial over Q is locally integral at p if and only if all its roots have p-adic absolute value ≤1 (the forward implication uses the unique dominating highest-power term at a purported root of norm >1; the reverse uses elementary symmetric polynomials). Thus the denominator support of the scalar π polynomials contains every prime in the trace denominator of w.

To certify any prime in a scalar π denominator, let k be its degree, C_π its usual companion acting on columns (a_n,…,a_(n+k−1)) by the shift in the first k−1 coordinates and the recurrence in the last. Write v_0=(a_0,…,a_(k−1)) and H=[v_0,C_π v_0,…,C_π^(k−1)v_0], the displayed Hankel block. A dependence of the k columns is a recurrence residual of smaller degree with first k values zero; since residual sequences also satisfy π, it would be identically zero. Minimality gives invertibility. If ρ=ρ_p>1, choose in a splitting extension a nonzero left eigenvector ℓ of C_π for a root λ with |λ|_p=ρ, and scale ℓ so its maximum-entry norm is 1. Then

    ℓ H = (ℓ v_0)(1,λ,…,λ^(k−1)),    1≤||ℓ H||_p ||H^−1||_p.

The max-coordinate norm of ℓ H is |ℓ v_0|_p ρ^(k−1). For every n≥0,

    ||C_π^n v_0||_p ≥ |ℓ C_π^n v_0|_p = |ℓ v_0|_p ρ^n.

This proves (1) and actual unboundedness. Any coefficient with a denominator divisible by p has norm at least p, while coefficients are bounded by ρ^k when ρ>1 by the symmetric-polynomial formulas; thus ρ≥p^(1/k). When all recurrence coefficients are p-integral, the companion matrix has norm at most 1, so this sequence has bounded p-adic values. Its bad support is exact, including if it vanishes in infinitely many phases. For example the scalar subsequence of the alternating off-diagonal matrix with off-diagonal entries 1/p gives a_n=0 on odd n and p^−n on even n; the window controls this without a nonvanishing assumption.

For each found middle word retain scalar certificates whose recurrence denominators contribute at least one prime outside the already recorded support. Multiply b by the stripped outside parts of these denominators (taken together, then stripped as in §3). These parts can instead be combined by lcm. This never adds a false prime, by (1), and adds at least one new prime from the trace witness in that round. All bad primes divide the product of denominators of the original entries by §2, so there are at most the bit-length of that product many rounds, never needing to find their individual factorizations. Word and certificate sizes per round are polynomial uniformly by the trace-chain bound and the recurrence computation; accumulation of the b bits is therefore polynomial. If the trace procedure terminates, §4 proves that all primes outside b are good. Set B=b. The certificate supports cover exactly B, since newly added support came from actual scalar polynomials and every retained certificate's support was proved bad. The word growth lower bound is in repetition count; it does not assert that the reported w maximizes a joint spectral radius.

## 6. The least good denominator, not just a cap

Use the cap from §4 for the final R=Z[1/B], multiplied if necessary by a denominator of the fixed column v. After stripping B-supported factors, call it C; now all reachable columns M_w v lie in C^−1 R^d. Construct their exact localized span by the same finite-chain mechanism. Start with C times independent actual reachable word columns from §2 (include C v if desired), and normalize each by an R-unit to an integer column. At each step append normalized candidates M_a x for the current integer HNF basis, keeping all old columns in the lattice. They are in R^d because the candidate module always lies in the R-span of true columns times C. The integer lattice chain starts full rank, stays in Z^d, and stabilizes with bit size and depth polynomial as in §3. Its final R-span, divided by C, is exactly

    L_R = span_R {M_w v : w∈Σ*}.

Inclusion into L_R follows by the construction (each normalization uses an R-unit); the reverse follows because L_R is the smallest stable R-module containing v. The initial basis is taken to include v from the word ε when v≠0, so the stable module certainly contains v. The integer HNF basis divided by C is also a free R-basis of L_R.

Apply the row u to that basis and let D be the lcm of the stripped denominators of all resulting scalar entries. It is the least positive integer coprime to B with D u(L_R)⊂R, since the basis spans and all denominators are exactly reduced outside B. By definition u(L_R) is the R-span of the actual coefficients. This proves both directions of minimality, and gives the claimed exact good-prime exponents. In particular a worst exponent cannot appear merely because a representation coordinate has a large denominator.

In the R-basis of L_R express each M_a and v. These entries belong to R by stability and containment. The row D u on that basis also belongs to R by the construction of D. These give the promised representation of D f of the original minimal dimension. Input/output bit bounds follow from rational changes of basis and the finite-chain bound. Empty alphabet with nonzero f is covered (the only word is ε); alternatively just return its exact denominator. This proof never uses a factorization of B, C, or any input numerator or denominator.

## 7. Relation to known results

Hankel minimization and the existence of a minimal realization over a PID when all coefficients belong to that PID are classical (Fliess; Berstel–Reutenauer, Chapter 7). Buna-Marginean–Cheval–Shirmohammadi–Worrell (POPL 2024, Theorem 4.2 in the fixed full manuscript) already give polynomial scalar Z-valuedness, integral realization and one genuine noninteger-output witness using stable modules; no such subclaim is new. The trace radical, block denominator bound for rational matrix monoids, and full no-localization polynomial-time integrality algorithm are classical or explicit in the cited recent monoid work. A single noninteger value does not imply any bad prime, because it may have only a uniformly bounded fixed denominator. A non-Archimedean joint spectral radius theorem already gives existence of short ambient matrix products detecting p-adic spectral growth. The addition here is a factorization-free per-prime **observable** decomposition with extracted actual periodic scalar windows after localization, and computation of the exact common denominator outside the bad support. Neither abstract closure nor observed boundedness is presented as a new unconditional statement about factoring, arbitrary evaluated systems, or spectral radius optimization.
