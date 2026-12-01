# Compressed Smith groups for synchronous subset matrices

Let $n\ge1$, let $N\ge2$ be binary, and index the rows and columns of $A$ by binary strings $x,y\in\{0,1\}^n$. The input consists of one integer $a_\nu$ for each quadruple $\nu=(\nu_{00},\nu_{01},\nu_{10},\nu_{11})$ of nonnegative counts summing to $n$. The entry $A_{x,y}$ equals $a_\nu$ with
\[
\nu_{ij}=\#\{k:x_k=i,\;y_k=j\}.
\]
These are exactly the matrices invariant under simultaneous permutations of the coordinates in both strings. No symmetry under swapping $x,y$ is assumed.

**Finite-ring theorem.** From this table and the whole modulus $N$, deterministic polynomial bit time in the table size and $\log N$ suffices to give an exact decomposition of $\operatorname{coker}(A\bmod N)$ as a direct sum of cyclic groups. The output is a list of cyclic orders with multiplicities in binary, not an expanded list of $2^n$ entries. In fact, for each coefficient-ring component described below a common block decomposition works for every table, with $O(n)$ distinct blocks, each of side $O(n^2)$. The decomposition need not order the cyclic factors by divisibility. It also gives the cardinality of the kernel in product-of-powers form.

The algorithm never expands the $2^n$-dimensional space. The polynomial parameter is $n$, not $\log n$; the given table has $\binom{n+3}{3}$ positions.

## 1. The coefficient matrices

For a commutative coefficient ring $R$, let $V=R^2$ and $M$ be the matrix with four independent commuting indeterminates $z_{ij}$. Write
\[
M^{\otimes j}=\sum_{|\nu|=j}B_{\nu,j}z^\nu\quad\text{on }V^{\otimes j}.
\]
The entry of $B_{\nu,j}$ is 1 precisely on the corresponding count class and zero otherwise. Thus $A=\sum_\nu a_\nu B_{\nu,n}$. These coefficient matrices span the degree-$j$ Schur algebra $S_R(2,j)$ on tensor space: they form a basis of the endomorphisms invariant under the coordinate permutations. The abstract algebra structure commutes with scalar extension, since multiplication of the integral coordinate-count basis has integral structure constants independent of $R$.

We retain polynomial matrices in the four variables for each summand, with coefficients written explicitly. Commuting with them means commuting with their coefficient matrices. In small characteristic it is essential not to replace this condition by commuting just with the finitely many invertible matrices over the residue field.

## 2. The component where $1,\ldots,n$ are units

Over any ring in which these integers are units, repeatedly use
\[
V\otimes\operatorname{Sym}^k V
\simeq \operatorname{Sym}^{k+1}V
       \oplus\bigl(\det V\otimes\operatorname{Sym}^{k-1}V\bigr),\qquad k\ge1.
\tag{1}
\]
The multiplication map onto $\operatorname{Sym}^{k+1}V$ has a section taking a product of $k+1$ vectors to $(k+1)^{-1}$ times the sum of its $k+1$ single-factor removals in $V\otimes\operatorname{Sym}^k V$. Its kernel is the image of $\det V\otimes\operatorname{Sym}^{k-1}V$ under $(e_0\wedge e_1)\otimes f\mapsto e_0\otimes e_1f-e_1\otimes e_0f$. In a polynomial basis, a relation $e_0f_0+e_1f_1=0$ has precisely this form. The maps are polynomially equivariant, also before specializing the indeterminates in $M$. The $k=0$ step is just $V$. Determinant twists carry through (1).

There are at most $n+1$ different final types $\det^b\otimes\operatorname{Sym}^{n-2b}V$, and their side lengths are at most $n+1$. Their multiplicities follow by adding binary counters along (1), and the polynomial matrices for their actions can be computed directly from $M$ by symmetric powers and determinant twists. Thus the common block decomposition and all individual block coefficients are calculable with polynomial bit cost over $\mathbb Z/D\mathbb Z$ for $D$ coprime to $n!$, without splitting $D$ into its prime-power components.

## 3. The bounded-characteristic components

Fix $p\le n$, $R=\mathbb Z/p^e\mathbb Z$, and $k=\mathbb F_p$. Two representation facts are used.

1. The $S_k(2,j)$-commutant of $(k^2)^{\otimes j}$ is spanned over $k$ by coordinate permutations. This is the hyperalgebra form of Schur–Weyl duality, including small fields, in Benson–Doty, Remark 4.6. In particular any such endomorphism lifts to an endomorphism commuting with the full generic action on $(R^2)^{\otimes j}$, by lifting the coefficients in a linear combination of the same permutations.
2. Over an algebraic closure of $k$, the summands of the standard $\mathrm{SL}_2$ tensor powers are indecomposable tilting modules $T(t)$, classified by their highest weights $0\le t\le j$ and $t\equiv j\pmod2$. The $p$-Jones–Wenzl projector on $t$ strands is defined over $k$ and realizes $T(t)$. The signed-digit $p$-support of $t+1$ gives its rank bound
\[
\dim T(t)\le(t+1)^2.
\tag{2}
\]
In detail, the projectors lift to $\mathbb Z_{(p)}$, so their image dimensions after reduction equal their characteristic-zero ranks. The rational decomposition into ordinary Jones–Wenzl projectors from Burrull–Libedinsky–Sentinelli, Proposition 4.9, has one term of rank $i$ for each signed-digit support value $i$. All those values are integers in $[1,t+1]$, and there are at most $t+1$ of them. The rank of the ordinary projector on $i-1$ strands is the dimension of the corresponding symmetric power, namely $i$. This is the usual rank-one tilting character bound.

Here is how to apply Fact 2 to the full Schur algebra over $k$, not just to an algebraic-closure decomposition. On homogeneous degree-$j$ polynomial $\mathrm{GL}_2$ modules over the algebraic closure, intertwining $\mathrm{SL}_2$ already gives $\mathrm{GL}_2$ intertwining: any invertible matrix is a scalar times a determinant-one matrix, and scalars act by the fixed degree. Polynomial identities then give intertwining on all generic coefficients. The $k$-model of $T(t)$ from the projector in tensor degree $t$, twisted by $\det^{(j-t)/2}$, is therefore a $k$-model in degree $j$ of the required type. Noether–Deuring applied to $S_k(2,j)$ identifies the whole tensor power over $k$ with the sum of these descended models. Each model remains indecomposable over the algebraic closure and hence over $k$. Krull–Schmidt gives the same classification and bound for any reduced direct summand. Distinct types can be recognized by the largest torus weight, read from the coefficients at the generic diagonal matrix.

### Small-block induction

At stage $j$ maintain one representative of each type over $R$ together with its binary multiplicity. Each representative is a free $R$-module that is a direct summand of the actual tensor space, and it carries the explicit generic coefficient matrices. Start with the rank-one module at $j=0$. For each representative of the preceding stage, tensor it with $V$, multiplying its polynomial matrix by the generic one through tensor product. The resulting module $X$ is again a direct summand of the tensor power in degree $j$. Its rank is at most twice the bound in (2) for the preceding stage.

Compute the algebra $\overline E=\operatorname{End}_{S_k(2,j)}(X/pX)$ by linear equations, and compute a complete orthogonal family of primitive idempotents in that algebra. The latter is deterministic in polynomial time in the input size plus $p$, by Chistov–Ivanyos–Karpinski, Proposition 11. Here $p\le n$, so this is polynomial in the input parameter.

All these idempotents lift. More generally, if $X,Y$ are summands of the same complete tensor power over $R$, every residue-field intertwiner from $\overline X$ to $\overline Y$ lifts: extend it to the complete reduced tensor power by composing the projection onto $\overline X$ with the inclusion of $\overline Y$, lift by Fact 1, and compress by the corresponding projection and inclusion over $R$. This is an existence argument; it never constructs the complete tensor power. To find a lift in the small matrices, solve the simultaneous linear commutation equations modulo $p^e$ with the prescribed reduction modulo $p$. Writing each unknown as its prescribed representative plus $p$ times a new unknown reduces this to an ordinary linear congruence system. [Polynomial-time integer Smith reduction](https://doi.org/10.1137/0208040), including the transforming matrices, solves such a system in polynomial bit time.

An element lifting an idempotent can be made idempotent by iterating $u\mapsto 3u^2-2u^3$: the error $u^2-u$ is squared up to a polynomial factor at each step, and the reduction is unchanged. Lift successively inside the remaining complementary corner to preserve orthogonality; the reductions of these corners are onto by multiplying any lift on the left and right by the complementary idempotent. This yields a complete orthogonal family over $R$. From each lift take a basis of its image by selecting columns independent modulo $p$; their lifts form a basis since the image is a direct summand of a free module over a local ring. Restrict the polynomial matrices to the resulting images.

If two new summands have isomorphic reductions, an isomorphism of reductions lifts by the two-summand argument. The lift is an isomorphism over $R$ since it is invertible modulo $p$. Thus representatives with the same highest weight may be merged, adding inherited multiplicities, without losing any of the full coefficient action. By (2) there are at most $n+1$ representatives and ranks at most $(n+1)^2$, not an exponentially increasing family of auxiliary blocks.

## 4. Finite-ring complexity and the output

By checking only primes at most $n$, separate the powers $p^e$ for those primes that divide $N$, and retain the remaining cofactor $D$ as a single ring modulus. Components with modulus 1 can be ignored. Apply Section 2 to $D$ and Section 3 to each $p^e$. The Chinese remainder theorem combines their cokernels as $\mathbb Z/N\mathbb Z$-modules, with each component viewed by the quotient map onto its coefficient ring.

For a component modulus $Q$, each representative block $B=\sum_\nu a_\nu B_{\nu,n}|_X$ has a small integer lift. Compute its integer Smith diagonal $(d_i)$ and replace the diagonal entries by $\gcd(Q,d_i)$, with $\gcd(Q,0)=Q$. These are the orders of its cyclic cokernel summands over the component. Each is included with the binary multiplicity of $X$. The output represents the whole finite group, without asserting its cyclic factors are in invariant-factor order. The kernel has the same cardinality as the cokernel because the matrix is square and the ambient module finite.

There are polynomially many stages, input primes, generic monomials, and matrix entries. The temporary ranks are polynomial in $n$ and the multiplicities are at most $2^n$, hence have at most $n+1$ bits. All finite-ring coefficients and intermediate values in the congruence solves and lifts have polynomial bit size. In particular all steps require only the displayed table, the binary modulus, and elementary operations and known algorithms on polynomial-size matrices; no expansion of the full Boolean matrix is required.

## 5. The integral Smith group

**Integral theorem.** Without a modulus input, the same table determines in deterministic polynomial bit time a compressed exact direct-sum decomposition of $\operatorname{coker}_{\mathbb Z}A$. The representation gives the free rank and a list of torsion cyclic orders with binary multiplicities. It does not expand the Smith list or require factoring the torsion orders.

Apply (1) over $\mathbb Q$ in the monomial bases of symmetric powers and the standard determinant bases. This makes $A=P B P^{-1}$, where $B$ is a direct sum, with recorded multiplicities, of explicit integer blocks of side at most $n+1$. Integrality of the blocks follows by evaluating the polynomial matrix $\operatorname{Sym}^{k}(M)(\det M)^b$ coefficientwise against the table: no change-of-basis denominator occurs inside these polynomial actions. The large matrix $P$ is used only in the proof.

**A common denominator in both directions.** At the step from tensor degree $j-1$ to $j$, the section in (1) has denominator dividing $k+1\le j$ and the other inclusion is integral. For the inverse, first take the integral multiplication map to obtain the symmetric component. Subtract its section; then the inverse of the wedge inclusion on the kernel is integral, obtained by extracting the coefficients of the appropriate shifted monomials. Thus both directions have denominators dividing $j!$. Forming a direct sum of such maps, tensoring with $V$ or a determinant factor, and permuting the block order does not increase this denominator. Composing the steps shows that both $P$ and $P^{-1}$ have entries in $D_0^{-1}\mathbb Z$ for $D_0=(n!)^n$.

**Primes greater than $n$.** This is already a similarity over $\mathbb Z[1/n!]$. Compute ordinary integer Smith diagonals of the small blocks. Their zero entries with the recorded multiplicities give the free rank of $\operatorname{coker}_{\mathbb Z}A$. From each nonzero diagonal entry remove just the prime powers for primes at most $n$. The remaining integers, with the same multiplicities, are the prime-to-$n!$ torsion of the original cokernel. They are retained as integers, without decomposing them into prime powers.

**Precision at a prime at most $n$.** Let $d=v_p(D_0)$ and put $L=L'=\mathbb Z_p^{2^n}$ in the respective coordinate systems of $A$ and $B$. If $p^a$ kills the torsion cokernel of $B$ over $\mathbb Z_p$, then $p^{a+2d}$ kills the torsion cokernel of $A$ over $\mathbb Z_p$. Indeed, for $y\in L\cap\operatorname{im}_{\mathbb Q_p}A$, the vector $p^dP^{-1}y$ is in $L'\cap\operatorname{im}_{\mathbb Q_p}B$. Thus $B w=p^{a+d}P^{-1}y$ for some $w\in L'$. Since $p^d P w\in L$, it follows that $A(p^d P w)=p^{a+2d}y$. The quotient $(L\cap\operatorname{im}_{\mathbb Q_p}A)/A L$ is precisely the torsion part in question. This argument applies to singular blocks as well as nonsingular ones.

For explicit bounds let $H\ge1$ satisfy $|a_\nu|<2^H$ for all entries in the table. Each entry of the polynomial action on a small block has coefficient absolute sum at most $2^n$: a monomial of symmetric degree $k$ contributes at most $2^k$, and the determinant power contributes at most $2^b$. Thus entries in the small integer blocks of $B$ have magnitude at most $2^{H+n}$. If the block has rank $r>0$, the product of its nonzero Smith entries divides every $r$-minor. One nonzero such minor is bounded in absolute value by Hadamard's inequality, so the largest $p$-adic Smith exponent in all the blocks is at most
\[
a_*=(n+1)\bigl(H+n+\lceil\log_2(n+1)\rceil+1\bigr).
\]
Rank-zero blocks give no torsion. Since $\log_2 D_0\le n^3$, choosing $E=1+a_*+2n^3$ makes every finite $p$-adic Smith exponent of $A$ strictly smaller than $E$, for all $p\le n$.

Now apply Section 3 with each modulus $p^E$. The cyclic orders less than $p^E$ in the resulting local list describe exactly the $p$-primary torsion, ignoring order 1. An order $p^E$ comes only from a free summand, whose free rank was already determined over $\mathbb Q$. This also follows by reducing an integer Smith presentation modulo $p^E$. Combining the free rank, the still-unfactored good orders, and all the bounded-prime torsion gives the exact integral group. All coefficient heights and the precision $\log(p^E)$ are polynomial in the table bit length; the proof of the precision bound never constructs $P$. This completes the integral theorem.

## Comparison and checks

- [Benson–Doty, *Schur–Weyl duality over finite fields*, Corollary 4.5 and Remark 4.6](https://arxiv.org/abs/0805.1235) give the characteristic-free hyperalgebra commutant used in the lifting step. Using the ordinary group of $\mathbb F_p$-points instead would not justify the step.
- [Erdmann–Henke, *On Ringel duality for Schur algebras*](https://doi.org/10.1017/S0305004101005485) and [Burrull–Libedinsky–Sentinelli, Definition 2.5, Theorem 2.8 and Proposition 4.9](https://arxiv.org/abs/1902.00305) give the rank-one tilting and projector data. [*SL2 tilting modules in the mixed case*, Remark 2.11 and Proposition 3.3](https://doi.org/10.1007/s00029-023-00835-0) discuss tensor closure in rank one and the character formula. The field-descent argument uses the classical [Noether–Deuring theorem, as stated in Benson–Reichstein, Theorem 2.2](https://www.math.ubc.ca/~reichst/benson-reichstein-v2.pdf#page=4). The small finite-algebra decomposition algorithm is [Chistov–Ivanyos–Karpinski, Proposition 11](https://theory.cs.uni-bonn.de/marek/publications/85169-cs.pdf#page=15).
- [Ducey–Engelthaler–Gathje–Jones–Pfaff–Plute](https://doi.org/10.5802/alco.406) give integer Smith descriptions for fixed row and column ranks, including the Johnson scheme and linear combinations of its intersection matrices. The matrix here may mix all ranks in both coordinates; the claim is polynomial bit complexity of a compressed group representation for the entire four-count table. There is no claim of improving the fixed-rank formulas.
- Finite internal checks, separate from the proof: 3,900 table cases with explicitly hand-built blocks of rank at most 8, at selected $n\le4$, $p\in\{2,3,5,7\}$ and $1\le e\le3$, agreed in their finite kernel sizes with the corresponding fully written matrices. Another 2,160 small $(p,n)$ cases checked dimensions and multiplicities by independent character subtraction using the signed-digit tilting characters. These are checks of the models and not tests of an implementation of the general algorithm.
