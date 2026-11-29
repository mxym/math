# Deterministic division and two-sided Smith forms in explicit finite principal rings

This is a public finite-algebra subroutine for residue rings used in Ring-LWE, including \(R/qR\) with \(R\) the full ring of integers and any given \(q\). It concerns only a completely specified ring, a completely specified matrix or module, and its forward uniform-label image. No noisy samples, unknown coefficient, key, or promised closest lattice point are inputs. In particular a residue-module Smith form does not factor the Gaussian law.

## 1. Result and relation to existing algorithms

Let \(A\) be a nonzero finite commutative ring given by additive invariant factors, multiplication on additive generators, and the unit in those coordinates. An \(A\)-module, if used, is given in the same additive form with action matrices. The algorithms below are deterministic polynomial **bit** time. They do not require prime factorizations, primitive idempotents, residue fields, the Jacobson radical, or a source of uniformly random ring elements.

* For any supplied matrix \(P\) over \(A\), compute invertible \(U,V\) and a descending sequence of idempotents \(e_j\) such that, over every residue field \(A/\mathfrak m\), \(UPV=\operatorname{diag}(1,\ldots,1,0,\ldots,0)\) and \(e_j\) is the indicator of rank at least \(j\). This does not assert diagonal equality over \(A\) itself. As a consequence, the least number of generators of any supplied module is witnessed by specified columns of a single transformed presentation.
* Suppose \(A\) is promised to be a finite principal ideal ring, so every ideal is cyclic. For \(a\in bA\), compute a quotient \(c\) satisfying \(bc=a\) and generating the whole colon ideal \((aA:b)\). For \(a\notin bA\), compute \(d,r\) with \(a=db+r\) and \(rA=aA+bA\), so the remainder has strictly smaller index than \(bA\). Compute a determinant-one extended-gcd matrix for any two entries, and a generator of any annihilator ideal.
* For arbitrary rectangular \(M\) over that principal ring, compute a two-sided Smith certificate
\[
         U M V=\operatorname{diag}(g_1,\ldots,g_s),
       \qquad g_1A\supseteq g_2A\supseteq\cdots\supseteq g_sA ,
       \quad s=\min(\operatorname{rows}M,\operatorname{cols}M),             \tag{1}
\]
  with all other entries zero. In particular nilpotent pivots are handled, not discarded as zero residue rank.

The minimal number of generators and cyclicity in deterministic polynomial time are **known**, including [Ciocănea-Teodorescu, Theorem 1.3](https://arxiv.org/abs/1512.08365) for general finite rings and [Lenstra–Silverberg, Theorem 1.1](https://arxiv.org/abs/1501.00183) for cyclicity and a witness over a commutative finite ring. The first bullet is a direct simultaneous residue-pivot certificate, also proved below so that the subsequent division and matrix claims do not require these algorithms as oracles. [Fieker–Hofmann, §3, Algorithms 1–2 and Lemmas 7–9](https://arxiv.org/pdf/1612.09176) give expected-time versions of the relevant quotient-ring operations, using random search for an ideal generator, a Euclidean remainder and a minimal quotient. The increment here is an explicit deterministic route for all those operations and two-sided ring Smith reduction, intrinsic to the finite input ring. This does not claim that deterministic modular normal form, generator minimization, or deterministic additive linear algebra is new. Nor is it a faster bound than the optimized expected operation counts for the original algorithms. The distinction is uniform: on the abstract ring \(\mathbb F_2^n\), for example, testing uniformly random elements for being units succeeds with probability exactly \(2^{-n}\). This illustrates the limitation of that raw search probability, not a lower bound for other methods or for the authors' small-prime-splitting alternative.

## 2. Supports and simultaneously compatible residue pivots

All additive linear solvers used below can be implemented by [Kannan–Bachem integer normal-form algorithms](https://doi.org/10.1137/0208040): for a system in finite additive groups, append the invariant-factor modulus columns and solve a lattice membership or integer kernel problem. The same routines return bases for images, kernels, preimages, quotient orders and chosen witnesses. Ring or module matrix entries are stored in bounded additive representatives after each operation, so their bit lengths do not grow with elimination.

### A supplied element's unit support

For an element \(x\in A\), put \(L=\max(1,\lceil\log_2|A|\rceil)\), \(b=x^L\). The chain \(A\supseteq xA\supseteq x^2A\supseteq\cdots\) stabilizes by step \(L\), because each strict step removes at least a factor of two from the cardinality and an equality persists. Hence \(bA=b^2 A\). Solve \(b^2 c=b\) additively and set
\[
                     E(x)=bc .
\]
Then \(E(x)^2=E(x)\), and \(E(x)\bmod\mathfrak m\) is 1 exactly when \(x\) is nonzero in \(A/\mathfrak m\). In fact on the abstract local decomposition it is identically one on a factor where \(x\) is a unit and zero on a factor where it is nilpotent. This follows either by the same equality on each factor, or by uniqueness of an idempotent with the specified reductions: an idempotent in every maximal ideal is zero. Thus \(E(x)\) does not depend on the additive solution. For a family \(x_\alpha\), the union of these supports is \(e=1-\prod_\alpha(1-E(x_\alpha))\). It is the unit support of the generated ideal, not the set where one entry is merely nonzero. For example a nonzero nilpotent can have zero unit support. This is the scalar Fitting support used in [the previous ideal-clearing note](ring-lwe-factorization-free-ideal-clearing.md).

### One matrix pivot on a given support

Fix an active idempotent \(h\). For a matrix block \(B\), let \(e\le h\) be the union of the \(E(hB_{ij})\). Enumerate its entries in a declared order. The disjoint idempotents
\[
                E(h B_{ij})\prod_{(k,l)<(i,j)}(1-E(hB_{kl}))
\]
partition \(e\) and pick the first available unit pivot on each local factor. Patch the corresponding row and column permutation matrices, using these idempotents as coefficients and identity on \(1-e\). These are invertible: their inverses are patched from the inverse permutations with the same masks. If \(z\) is now the top-left entry, \((1-e)+ez\) is a global unit. Find its inverse by an additive solve and multiply the first row by the inverse, leaving the inactive component unchanged. The resulting top-left entry is exactly one on \(e\). Use elementary row and column operations with coefficients multiplied by \(e\) to eliminate the rest of its column and row on \(e\), leaving \(1-e\) unchanged. Thus the transformation is a true invertible transformation over \(A\), and becomes exact unit elimination on \(eA\). On \(h-e\), every original block entry is in the corresponding local radical; the transformed block there remains unchanged.

Recurse on the smaller trailing block, with new active idempotent \(e\). Each local factor continues while its residual matrix has nonzero residue rank, and stops permanently when it loses its last residue pivot. Thus after at most \(\min(\operatorname{rows}P,\operatorname{cols}P)\) steps the accumulated transformations have exactly the simultaneous residue normal forms stated in §1. The nested supports are canonical although the transformations need not be. The masked step is also directly checkable without decomposing \(A\): test the unit pivot and exact eliminations on its active support, and test that every entry of the excluded residual block is killed by raising it to the Fitting exponent. The final presentation witnesses module generation by an additive spanning check. No blowup in the number of local factors occurs: each step patches at most as many masks as entries and proceeds on a single idempotent union.

### Minimum generators and usable certificates

From the additive presentation of a module \(N\), choose \(u\) additive generators and map \(A^u\) onto \(N\) by these generators. Find the additive kernel by integer equations. Any additive generating list of the kernel also generates it over \(A\), because it is already an \(A\)-submodule and the integer action comes from the unit. Its generators give the columns of a presentation \(P\), whose cokernel is \(N\). Let \(r_*\) be the largest index with \(e_j=1\), allowing 0 when the first support is not full. Then \(r_*=\min_{\mathfrak m}\operatorname{rank}(P\bmod\mathfrak m)\). Over each residue field the last \(u-r_*\) standard coordinates span the transformed cokernel. Their original coordinates are the corresponding columns of \(U^{-1}\); their images generate \(N\) by Nakayama's lemma at every local factor. Fewer generators cannot suffice in a residue factor attaining the minimum rank. Thus these columns witness the exact minimum, including \(0\) for the zero module. This provides a direct commutative proof of the aforementioned known generator theorem. It uses neither the determinant minors of \(P\) nor an enumeration of possible residue fields.

In particular a supplied ideal presented as an additive image can be tested for cyclicity and, if cyclic, assigned one generator. For any \(a\), compute \(\operatorname{Ann}(a)\) as the additive kernel of multiplication by \(a\), then use the same step for its ideal generator when \(A\) is principal. For \(A=R/Q\) of a full ring of integers, this does not require computing factorizations of \(Q\) or principal generators of ideals in \(R\).

## 3. Deterministic division including truncated zero-divisor cases

A finite commutative principal ideal ring is a product of local chain rings. To see the local statement, write its radical as \((\pi)\), nilpotent of some index \(e\ge1\); an element in the \(j\)-th power but not the next is \(\pi^j u\) with \(u\) a unit. For a field take \(\pi=0,e=1\). In the proof below use local lengths \(v(x)\) taking values \(0,\ldots,e\), with \(v(0)=e\). These lengths justify the output but are not computed.

**Minimal exact quotient.** For \(a\in bA\), compute the additive preimage \(C=\{x:bx\in aA\}\). It is the colon ideal; obtain a generator \(c_0\) by §2. Find any \(x\) with \(bc_0 x=a\), which is solvable because \(bC=aA\). On each local factor where \(a\ne0\), the valuation of \(C\) is \(v(a)-v(b)\), so \(x\) must be a unit. On a factor where \(a=0\), the product \(bc_0=0\) and the choice of \(x\) is unconstrained. Hence
\[
              c=c_0\bigl(E(x)x+(1-E(x))\bigr)                              \tag{2}
\]
still satisfies \(bc=a\), and the parenthesized element is a global unit. Thus \(cA=C\), so \(c\) attains the least possible local lengths simultaneously, rather than merely being a valid quotient. If \(b=0\) and \(a=0\), the formula works with \(C=A\); if \(b=0\) but \(a\ne0\), it is not a division instance. In \(R/Q\), \(C\) is also the image of the lift \((a,Q)(b,Q)^{-1}\), as checked by the local lengths, matching the Fieker–Hofmann minimal quotient.

**Euclidean remainder.** If \(b\) divides \(a\), return any exact quotient and zero remainder. Otherwise find a generator \(g\) of \(aA+bA\). Choose \(x,y\) satisfying \(gx=a,gy=b\), using minimal quotients from (2), or arbitrary solutions for this remainder step. Put \(e=E(y)\). Find
\[
                       z=(1-e)+ey\in A^\times,\qquad
                         d=e z^{-1}(x-1),\quad r=a-db .
\]
On \(e\), \(r=g\). On \(1-e\), \(r=a\); at any such local component where \(g\ne0\), at least one of \(x,y\) is a unit because \(aA+bA=gA\), hence \(x\) is a unit there. At components where \(g=0\), all the compared elements vanish. Therefore \(rA=gA\) globally. If \(a\notin bA\), \(gA\) strictly contains \(bA\), so \(r\ne0\) and \(|A/rA|<|A/bA|\). This proves a Euclidean remainder for the quotient-index norm, with no random choice among the possible remainders.

**Determinant-one extended gcd.** Choose the two minimal quotients \(x,y\) of \(a,b\) by \(g\); then \(xA+yA=A\). When \(g\ne0\) in a local factor one of those quotients is a unit. When \(g=0\) there both colon ideals are the full local ring, so both returned minimal quotients are units. Compute \(u,v\) with \(u x+v y=1\) by an additive solve. Then
\[
                  (a\ \ b)
                  \begin{pmatrix} u&-y\\ v&x\end{pmatrix}
                      =(g\ \ 0),\qquad ux+vy=1 .
\]
These exact norm, division and \(2\)-by-\(2\) identities supply deterministic alternatives for the corresponding §3 primitives of Fieker–Hofmann. They also handle components of very different residue sizes or nilpotency, without inspecting those sizes.

## 4. Two-sided Smith and the forward residue interface

To obtain (1), for the current block \(M_0\) find a generator \(g\) of its entry ideal. If it is zero the entire block vanishes. Otherwise solve \(M_0=gB\) entrywise; no minimal quotient is needed here. The unit support \(e\) of the entries of \(B\) contains every local factor where \(g\ne0\): if not, the entries would generate a proper subset of \(gA\) there. Thus \(eg=g\). Apply one support-pivot step from §2 to \(B\) on \(e\), with invertible transformations over \(A\). For the original \(M_0\) these transformations put exactly \(g\) in the top-left corner, annihilate its remaining row and column, and give a trailing block whose entries all still lie in \(gA\). Continue on that trailing block, maintaining the products of all left and right transformations. Each subsequent pivot generates a subset of the previous pivot ideal, proving the chain, and the process terminates in at most \(s\) steps. On \(1-e\) the original \(M_0\) was zero, even though \(B\) may not be zero there. This is why the argument works for nilpotent entries and is not ordinary Gaussian elimination over a field.

The ideals \(g_j A\) in this chain are intrinsic. At each local chain ring, include a zero entry for each extra row so that the cokernel is a direct sum \(A_{\mathfrak m}/(g_j)\) over a fixed number of rows. The dimension over the residue field of its \(i\)-th associated graded piece for the radical filtration is the number of \(j\) with \(v(g_j)>i\). These dimensions determine the sorted local lengths, including entries of length 0 by the known row count, and hence determine every global \(g_j A\). The determinant minors alone need not recover this chain when products of nonzero pivots vanish.

Each loop uses at most polynomially many integer linear solves in bit lengths already bounded by the explicit ring, plus repeated squaring for Fitting supports. Choosing a canonical additive HNF input order and keeping deterministic choices makes the procedure deterministic; claims of uniqueness here refer to the ideals and rank-support masks, not to all transformation matrices or selected generators. The principal ring promise is essential for this general diagonalization; the residue-rank assertion of §2 did not need it.

For the standard public ring \(A=R/Q\) of a ring of integers and a nonzero proper ideal \(Q\), additive invariant factors and multiplication are obtained directly by integer HNF/SNF applied to the ideal lattice. The Dedekind factorization theorem proves the principal-ring promise abstractly, since each prime-power quotient is a local chain ring; the algorithm does not need those prime powers. The same works for \(Q=qR\) with a binary-encoded integer \(q\). In a given module-valued forward map, a free-rank-one ideal label chart can be obtained by the earlier clearing theorem; all subsequent ring-linear matrices can now be put in (1) without assuming a unit matrix entry everywhere or knowing local factors.

For example, with *stipulated uniform* \(X\in A^v\) and supplied matrix \(M\), \(V^{-1}X\) remains uniform. Formula (1) specifies independent uniform images on the additive ideals \(g_j A\), mapped back by \(U^{-1}\). The same coordinates describe the cokernel by the additive groups \(A/g_j A\). Existing integer additive Smith can already represent additive images of the expanded coefficients; the output here is stronger in giving **independent cyclic ring-module coordinates and two-sided ring-linear certificates**, not a new ability to add or to sample a known additive group. It does not assert that an independently specified error law remains product, invariant, or even approximately spherical in the new chart. [LPR, Toolkit §2](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) and [PRSD, Lemma 6.8](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) motivate the supplied residue-algebra interface. This note does not claim that either reduction needed every primitive above, extend its hypotheses to arbitrary nonmaximal orders, replace a pseudorandomness or decision premise, or supply the quantum or Gaussian steps.

The finite verifier exhaustively checks quotient/remainder identities on small synthetic ring products and supplies independent local-rank and matrix-image checks. Its small local oracle is for verification only; no algorithmic assumption that ring factors are furnished is used in the proof. It takes no labeled or noisy inputs.
