# Marked tensor diagram decomposition by an additive sandwich rule

For tensors, pairings and algebra operations given on finite additive groups, deciding whether **specified marks** can lie in separate compatible blocks is easier than finding arbitrary primitive blocks of the unmarked algebra. The main device is closure under \(E F E\), rather than closure under all products of endomorphisms. Thus mixed symmetric, alternating and higher multilinear constraints can be handled at once, including at the prime two.

## 1. The general marked statement

Let \(V_1,\ldots,V_t\) be finitely many finite abelian groups given in invariant-factor coordinates. Their moduli are in binary. On tuples \(E=(E_v)_v\) of endomorphisms, a list of homogeneous linear congruences specifies an additive subgroup
\[
 \mathcal S\ \subseteq\ \prod_v \operatorname{End}(V_v)
\]
known to contain the tuple \(I\) of identity maps and to satisfy
\[
 E,F\in\mathcal S\quad\Longrightarrow\quad E F E\in\mathcal S ,
 \tag{1}
\]
where products are componentwise composition. No algorithm for deciding the promise (1) from arbitrary congruences is asserted. Section 3 gives explicit, checkable input types satisfying it without a promise on unknown data.

Let the nonzero marks be \(z_1,\ldots,z_s\), each lying in one of the specified groups. Call a partition \(\mathcal P\) of marks realizable if there are tuples \(P_B\in\mathcal S\) for \(B\in\mathcal P\) such that:
* each \(P_B^2=P_B\), and \(P_B P_{B'}=0\) for distinct \(B,B'\);
* the sum of the \(P_B\)'s is \(I\);
* each projection fixes the marks in its block and annihilates all other marks.

Thus the groups split simultaneously into direct sums of the images of these projections. Some component images may be zero. If there is an extra compatible unmarked component, adding it to any one block does not affect feasibility. We take \(s\ge1\), since the unmarked decomposition problem is different.

**Theorem.** The realizable partitions are exactly the coarsenings of one canonical finest partition. In deterministic polynomial bit time, one can find that partition, output simultaneously compatible projections with images in invariant-factor or generator coordinates, or decide and realize any requested coarsening. The algorithm does not enumerate a group, factor an integer modulus, solve an eigenvalue equation, or find unmarked primitive idempotents. It uses the given explicit linear congruences and structural property (1). In particular, simultaneous marked orthogonal decomposition of the finite tensor diagrams in Section 3 is deterministic polynomial bit time, including noncommuting linear maps and degenerate forms.

The partition is canonical on the **labels**; the corresponding ambient projections need not be unique.

## 2. Indicator lattice and compatible lifts

Write \(N\) for the exponent of the direct product of the groups. Form the integer scalar-witness lattice
\[
 \mathcal A=\{a\in\mathbb Z^s:\ \exists E\in\mathcal S,\quad
             E_{v(i)}z_i=a_i z_i\ \text{for all }i\}.
 \tag{2}
\]
It is additive, contains \(\mathbf1\), and contains \(N\mathbb Z^s\) by the zero tuple. It need not be assumed to be closed under coordinatewise multiplication. Every equation defining it is linear in the matrix entries of \(E_v\) and the \(a_i\). In invariant factors of orders \(m_{vj}\), the requirement that a matrix entry maps generator \(j\) to output coordinate \(k\) legally is \(m_{vk}\mid m_{vj}e_{kj}\). Clear all congruences with integer slack variables. Compute a generating set of the integer kernel, project it to the \(a\) coordinates, and reduce to column Hermite normal form \(H\). These are deterministic polynomial bit operations by polynomial integer normal forms with transforms, as in [Kannan–Bachem](https://doi.org/10.1137/0208040). The integer image rather than merely the rational span is essential. Solving the same constraints with prescribed \(a\) recovers a witness if one exists.

A subset \(B\) admits its indicator \(1_B\in\mathcal A\) if and only if coordinate projection \(a\mapsto1_B a\) preserves \(\mathcal A\). One direction is immediate by testing \(\mathbf1\). For the other, let \(E\) witness \(1_B\) and \(F\) witness \(a\). On any mark the sandwich \(EFE\) acts as \(1_B^2 a=1_B a\), and it is admissible by (1). This works in even order as well; division by two in a symmetrized product would be invalid in general.

In upper triangular column HNF, put an edge \(\{i,j\}\) whenever \(i<j\) and \(H_{ij}\ne0\). Its connected components are precisely the minimal nonempty indicator sets. To see necessity, consider an HNF column and project onto either \(B\) or its complement, choosing the projection that omits the column's pivot. If the result is nonzero, its last nonzero entry \(i\) has \(0<H_{ij}<H_{ii}\). Every vector in the lattice whose last nonzero entry is at \(i\) has that entry divisible by \(H_{ii}\), by back substitution in the triangular basis. This contradicts projection invariance. Sufficiency follows because, if no edge crosses \(B\), every HNF column either lies inside \(B\) or outside it. Thus the indicator sets are precisely the unions of graph components.

To turn these individual indicator certificates into simultaneous projections, first note that all positive powers of any \(E\in\mathcal S\) belong to \(\mathcal S\), by repeated sandwiches, starting at \(I\) and \(E\). On the finite direct product \(V\), choose \(k\ge\lceil\log_2 |V|\rceil\), at which both the image and kernel of \(E^k\) stabilize. Their intersection is zero and their sum is all of \(V\): the restriction of \(E^k\) to its image is an automorphism, and any group element can be canceled into the kernel by an element of that image. The projection \(P\) onto the stable image along the stable kernel is a positive power of \(E\), by taking an exponent past \(k\) divisible by the order of the stable-image automorphism. Hence \(P\in\mathcal S\). **The algorithm does not compute that order or exponent.** It computes the integral image and kernel of each \(E_v^k\) by normal forms, solves linear congruences for generator coordinates in the resulting direct sum, and thus obtains \(P_v\). The number \(k\) is polynomial in the input bit length. A fixed mark is in the stable image and an annihilated mark is in the stable kernel.

Now process block indicators one at a time. Before processing a block, the previous projections are mutually orthogonal. The tuple \(Q=I-\sum P_{\rm previous}\) is their complementary projection and belongs to \(\mathcal S\). For a witness \(E\) of the next indicator, replace it by \(Q E Q\), in \(\mathcal S\) by (1). It still witnesses the same indicator, and its positive powers have image in \(Q(V)\) and vanish on all preceding images. Its stable-image projection therefore commutes with those preceding projections with products zero in both directions. Assign the final complement to the last block. This realizes every partition into unions of the HNF components. Conversely any realizable partition gives each of its indicators as a witness. This proves the theorem.

## 3. Balanced multilinear diagrams

The following operations may be supplied simultaneously; each has an explicit table on generator tuples, so testing a linear identity of multilinear maps can be done at those tuples. No nondegeneracy, fixed characteristic or commutativity of the supplied maps is needed. Operations may repeat a group in several slots.

1. **Directed linear maps.** For a given map \(L:V_u\to V_v\), require \(E_v L=L E_u\).
2. **Multilinear maps with split targets.** For a given \(T:V_{u_1}\times\cdots\times V_{u_d}\to V_w\), require in each slot \(j\)
\[
 T(x_1,\ldots,E_{u_j}x_j,\ldots,x_d)=E_w T(x_1,\ldots,x_d).
 \tag{3}
\]
3. **Multilinear forms with fixed targets.** For a given \(T:V_{u_1}\times\cdots\times V_{u_d}\to W\), where \(W\) is an explicitly presented finite output group not to be decomposed, require that inserting \(E_{u_j}\) in any one slot gives the same value as inserting \(E_{u_k}\) in any other. This includes \(b(E x,y)=b(x,E y)\) for symmetric, alternating, or even nonsymmetric pairings. A bilinear form valued in \(\mathbb Q/\mathbb Z\) can be represented in a cyclic finite denominator group; bilinearity forces all its values to have finite order dividing the domain exponent.

The restrictions are homogeneous linear congruences and contain the identity. Type 1 and type 2 constraints are closed under composition: in (3) one transfers each factor to the target in its original order. For type 3 a product in one slot transfers to another slot in **reversed** order. In detail, transfer the outer map while holding every other input and the remaining maps fixed, then transfer the remaining factors one by one; each new factor acts on the already altered input in the other slot. Thus a palindrome \(E F E\) transfers without changing and the intersection of all constraints satisfies (1). This is a symmetric or Jordan-type closure, not the generally false claim that two self-adjoint maps have self-adjoint product.

For an actual set of projections, (3) means the tensor vanishes on inputs from different blocks and lands in the matching output block on a single-block tuple. In type 3 only the mixed blocks vanish, with values on single-block tuples added in the fixed target. Conversely, multilinearity shows that these exact direct-sum properties imply the balanced conditions for the block projections. For type 1 the corresponding property is the expected componentwise restriction of \(L\).

For an explicit failure of composition closure, use the dot product on \((\mathbb Z/4)^2\), the first-coordinate projection \(E\), and the coordinate swap \(F\). Both are self-adjoint and \(EFE=0\), while \(EF\) is not self-adjoint.

For example, the scalar-valued forms over \(\mathbb F_2\) that pair \(e_1\) with \(e_3\) and \(e_2\) with \(e_3\), respectively, on \(\mathbb F_2^3\) both give zero between the marks \(e_1,e_2\). Nevertheless no simultaneous split separates these marks. If \(P e_1=e_1\) and \(P e_2=0\), balancedness forces the coefficient of \(e_3\) in \(P e_3\) to be one by the first pairing and zero by the second. An unmarked direction can tie distinct marks even when all pairings directly between them vanish. The HNF criterion uses ambient extendability, not just edges computed by evaluating tensors between marks.

## 4. A forward factorization use, and the scope distinction

Suppose \(V\) carries a supplied quadratic phase \(q:V\to\mathbb Q/\mathbb Z\), \(q(0)=0\), given by its generator values and known biadditive polar form \(b(x,y)=q(x+y)-q(x)-q(y)\). This model includes characteristic two without requiring division by two. Consider a completely specified weight
\[
 \exp(2\pi i q(x))\prod_i W_i(z_i(x)),\qquad x\in V,
 \tag{4}
\]
where each \(z_i\in V^\vee\) is a nonzero character in additive notation and the \(W_i\) are given rational scalar tables. Use \(V\) and its additive dual \(V^\vee\) as two nodes, the fixed-target pairing \(b\) on \(V\), and the fixed-target evaluation pairing on \(V\times V^\vee\). Mark the \(z_i\)'s in the dual. Balanced evaluation ensures that each mark vanishes on all primal summands except its block. Orthogonality for \(b\) makes \(q\) additive across distinct primal summands. Thus (4) and its sum factor exactly across the recovered primal blocks, even if the original coordinate scopes are dense. If all recovered primal blocks have polynomial order, directly enumerate within those blocks to obtain a polynomial-size **factorized** expression. For a point of order \(d\), \(q(jx)=j q(x)+\binom j2 b(x,x)\) gives \(2d q(x)=0\), so even the cyclotomic order needed inside one block is at most twice its exponent. The expanded compositum representation is not claimed polynomial. The algorithm does not promise that the blocks have small order, or apply to an implicitly unprovided phase.

Operators that transfer across all slots and tensor centers are classical. See [First–Maglione–Wilson](https://arxiv.org/abs/1911.02518) and [Huang, Lu, Ye and Zhang on centers of multilinear forms](https://arxiv.org/abs/2110.07915); [Wilson's Jordan-algebra decompositions](https://www.math.colostate.edu/~jwilson/papers/Central.pdf) describe related self-adjoint families. [Kreuzer–Miasnikov–Walsh](https://arxiv.org/abs/2308.01735) use a scalar ring and its primitive idempotents for an unmarked finite algebra, with possible prime factorization. The [companion marked-module result](https://github.com/mxym/math/blob/7997b26366ef726d540ea52e75530de6899131a5/research/euclidean-tensor-geometry/theoretical-cryptography/marked-module-direct-sums.md) covers unary commuting constraints and uses a scalar-witness **ring**. The increment here is the additive sandwich theorem and its application to joint marked tensor, pairing and quadratic-phase factorization; neither primitive idempotent search nor a characteristic assumption is needed for this marked question. For comparison, already the unmarked multiplication algebra \(\mathbb Z/N\mathbb Z\) requires a nontrivial CRT idempotent to output an arbitrary nontrivial decomposition. This is not an algorithm for finding arbitrary primitive blocks of such an algebra.

These are exact decompositions of fully supplied finite algebra and forward weights, not an inference or key-recovery procedure, and make no assertion about concrete cryptographic systems.
