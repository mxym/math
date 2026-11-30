# Dixon's fixed-input list law and the rank of a conditional sign transcript

This note audits a probability step and the input model in [Dixon, *Asymptotically Fast Factorization of Integers* (1981), pp. 255–260](https://pages.cs.wisc.edu/~cs812-1/dixon.pdf). It gives a linear probability identity for forward square-root fibres and a fixed counterexample to a literal intermediate assertion, not an algorithm for computing roots, recovering hidden data or finding factors.

## 1. What is random, and what cost is stated?

The theorem on p. 257 fixes an odd integer $n$ divisible by at least two distinct primes and averages over uniform lists of entries from $\{1,\ldots,n\}$, with $v=\exp(\sqrt{2\log n\log\log n})$ and $M=\lfloor v^2+1\rfloor$. Its stated mean charge is $O(v^3)$ in the arithmetic model below. The finite-list experiment has a probability of failure $O(M^{-1/2})$, uniformly in $n$, at the prescribed length. Thus the average is over an auxiliary list, not over integer inputs of the same size. The specified successful output is one proper factor, not the complete prime factorization. The remark following the theorem discusses an unbounded iid source and almost-sure success, not termination for every possible auxiliary tape. The proof invoking Lemma 2 uses its additional condition that no prime below the base cutoff divides $n$; the paper's analysis under that condition is not a square-root-fibre argument for arbitrary nonunit residues. Inputs with an already detected small divisor are a separate trivial case for the one-factor objective.

Dixon counts operations comparable with arithmetic on integers of the scale of $n$ (p. 256). This is not an explicit bit-cost ledger or a claim of polynomial time in $b=\lfloor\log_2 n\rfloor+1$. At the level of an $L_n[1/2]$ exponent, replacing an $O(b)$-bit arithmetic operation by its polynomial bit charge does not change the leading exponent. That observation alone is not a uniform statement about addressing or storage overhead on arbitrary machines.

There is a precise finite-tape distinction even before the arithmetic. An exact uniform symbol in an alphabet of size $n$ needs, with fair independent bits, an unbounded possible read length unless $n$ is a power of two. In a fixed bound of $B$ bits, each outcome would have probability an integer multiple of $2^{-B}$; an always-terminating binary prefix tree would also have a finite uniform depth, by finite branching. In contrast, iid fixed-width proposals of $b$ bits accepted on $n$ values have finite expected bit cost $b\,2^b/n\le 2b$ per symbol. In that ideal sampling law the output symbol is independent of the number of blocks read: for any accepted symbol, the joint probability with count $j\ge1$ is $(1-n2^{-b})^{j-1}2^{-b}$. Thus even conditioning on these ideal sampler read counts preserves the independent uniform list law. This is about the sampling interface alone and does not claim that every timing transcript in the arithmetic preserves it.

## 2. The conditional sign law

Let $n$ be odd with $d$ distinct prime factors, possibly with multiplicities. Fix a positive-probability squared-residue transcript for a list of iid uniform residues modulo $n$; consider just the positions whose prescribed squares are units. Each such position has $2^d$ possible roots. Indeed, the ratio of any two roots is an involution, and at an odd prime power the solutions to $r^2=1$ are exactly $1,-1$: the prime cannot divide both $r-1$ and $r+1$. CRT gives the product over distinct primes. Conditional jointly on the whole list of squares, the root choices at the unit positions are independent and uniform, because squaring is a coordinatewise map on independent inputs. This also allows a transcript to specify nonunit squares at positions that are not used.

Relative to any reference root at each unit position, the sign up to a simultaneous negation belongs to a vector space $G$ over $\mathbb F_2$ with dimension $d-1$. The resulting signs $S_1,\ldots,S_m$ are iid uniform in $G$ under the conditioning. Unit roots are essential to this group statement.

**Rank identity.** For any specified binary matrix $H$ of size $k\times m$ and specified offsets $z\in G^k$, the vector $HS+z$ is uniform on the affine image $z+\operatorname{im}_G H$. The size of the image is $|G|^{\operatorname{rank}_{\mathbb F_2}H}$. In particular, the probability that every label equals zero is
$$
 \begin{cases}
 |G|^{-\operatorname{rank}H},& -z\in\operatorname{im}_G H,\\
 0,&\text{otherwise}.
 \end{cases}
\tag{1}
$$
The rows and offsets may depend on the fixed squared transcript, since it is already conditioned on. If two given lists of affine constraints of row matrices $A,B$ are both imposed, then after conditioning on a compatible first list the probability of the second is either zero or
$$
          |G|^{-\big(\operatorname{rank}\binom A B
                                  -\operatorname{rank} A\big)}.
\tag{2}
$$
To prove (1), write each $G$-valued coordinate in a fixed $\mathbb F_2$-basis. Each scalar column is a uniform independent element of $\mathbb F_2^m$; each image fibre has $2^{m-\operatorname{rank}H}$ elements. Translation changes no size. Formula (2) is the ratio of compatible fibre probabilities. Nothing in either formula requires independence of the row labels beyond the algebraic rank.

The same statement applies to the event that a sequential test sees only zero labels through its first $k$ tests, if choices depend on the public data and the earlier zero/nonzero answers **only**, with any independent selector coins fixed. Fix the public data and write down the matrices and offsets along the counterfactual all-zero branch. If the branch offers fewer than $k$ tests, the event of $k$ zero-labeled tests is empty. Otherwise its event is exactly those $k$ affine constraints, by induction on the observed prefix, so (1) applies. This does not hold merely from having matrices of the same ranks if the choices may see additional sign-dependent data. Nor is uniformity of all proper marginals enough in place of joint independence: the uniform law on the even-parity vectors in $\mathbb F_2^m$ has every proper marginal uniform but gives zero for the total parity with certainty.

## 3. The literal pivot assertion, and why it is unnecessary

The proof of Lemma 3 on p. 259 partitions by the complete squared list. Its intermediate assertion says, literally, that a list remains bad precisely when its roots at the discarded positions equal the corresponding original roots up to overall signs. The roots at retained positions can also change within that same squared-list class. They affect the condition at a discarded position. Therefore the fixed coordinatewise comparison to one reference list does not follow.

A fixed arithmetic illustration uses the declared toy modulus $7\cdot17=119$ and square label $2$. Both $11$ and $45$ square to $2$ modulo $119$, but $45$ is not $\pm11\bmod119$. With two copies of the label $2$, their formal parity relation has row $(1,1)$, and the triviality comparison is that the product of the two roots be $\pm2$. The assignments $(11,11)$ and $(45,45)$ both satisfy it. Hence changing a discarded root away from its reference sign pair need not change the answer when a retained root changes with it. Conversely keeping the discarded coordinate at $11$ while replacing the other by $45$ changes the answer. For the actual “more than one test” event in Lemma 3, take three equal square labels, with cutoff $3$ so that the only base prime is $2$; both constant lists reach a second test on the all-trivial path, while their first discarded roots differ by more than an overall sign.

The conclusion of the lemma does not need that assertion. For fixed square labels, changing a list of reference roots to an actual list changes the product label by the sum of its support signs in $G$. The comparison square root depends only on the square labels; its sign comparison with the reference product therefore supplies a fixed offset. The support rows of the tests along its all-trivial path have a triangular submatrix: each row contains its own deleted position once, and no later row contains a position that was already deleted. This gives rank $k$ for $k$ such rows, whether or not they reuse retained positions. In this iid unit-fibre model, the conditional probability of $k$ trivial answers is exactly
$$
                         2^{-(d-1)k}
$$
when that many tests are offered along the branch; it is zero otherwise. Full row rank also makes the offsets compatible. Equivalently, after fixing the nondeleted root coordinates, each deleted coordinate has exactly one sign class allowed by the triangular equations. Thus the source's bound $2^{-k}$ holds for $d\ge2$; the false fixed-reference assertion is not required. This audit only addresses the unit-fibre conditional argument, not the full smooth-value estimate or a modified procedure.

The underlying one-row unit-fibre argument is classical, and the affine-image calculation is elementary linear algebra. The distinction here is the exact multirow rank and conditioning rule and its application to the printed statement. For context, [Croot–Granville–Pemantle–Tetali (2012)](https://annals.math.princeton.edu/2012/175-3/p10) treat the different distribution question of when an iid sequence of ordinary integers first contains a subsequence with square product; that is not the conditional law given a squared-residue transcript studied here.

## 4. Narrow checks

Fixed synthetic tests checked the four roots of $2$ modulo the declared toy modulus, the paired comparison, 5,054 binary matrices with at most four columns and at most three rows, their 236,564 nonempty product-image fibres for sign dimension one or two, and seven finite parity laws. These are direct finite checks of the mathematics, not of timing or of an integer factorization process. No target or unknown prime decomposition was used.
