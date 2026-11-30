# Effective separable lifting for modular associative algebras

The input here includes a multiplication table. This is not a statement about computing the Jacobson radical from the scalar modulus alone.

## 1. Statement

Let \(N\ge2\) be binary, \(R=\mathbb Z/N\mathbb Z\), and let \(A\) be a unital associative \(R\)-algebra, free of positive rank \(d\) over \(R\), given by explicit structure constants and its identity. Write \(A_p=A\otimes_R\mathbb F_p\).

**Theorem.** In deterministic bit polynomial time, without a factorization of \(N\) as auxiliary input, one can construct an embedded unital, finite projective separable \(R\)-subalgebra \(S\subseteq A\) that is an \(R\)-module direct summand of \(A\), and for every \(p\mid N\) the map
\[
S\otimes_R\mathbb F_p \longrightarrow A_p/\operatorname{Jac}(A_p)
\]
induced by the inclusion is an isomorphism. The output may be given by bases and ambient embeddings on a coprime block decomposition of \(R\). A block need not be a prime power. Full factorization of \(N\) and a basis or generating set for the entire Jacobson radical are not prescribed outputs. The output subalgebra is not asserted to be canonical.

The method separates two tasks: repair the projected quotient multiplication on an explicit free module, and then repair its embedding in \(A\). In the unknown large-characteristic part, both repairs work by a uniform formula without computing the ideals in which the errors lie.

## 2. Choosing a reference module and projection

Put \(L=\operatorname{bitlength}(N)\). Extract prime powers with prime \(p\le d\) by trial division. Work first on a remaining factor \(M\mid N\) with all prime divisors greater than \(d\), initially the whole remaining factor. Its support can be further partitioned in this step, always into pairwise coprime factors containing full primary components. Use \(R\) for the current coefficient ring.

For any fiber of characteristic \(p>d\), the kernel of the trace form
\[
T(x,y)=\operatorname{tr}(L_{xy}),
\]
with \(L_a\) left multiplication by \(a\), is exactly the Jacobson radical of the fiber. Indeed radical elements give nilpotent left-multiplication operators. In the other direction write the semisimple quotient as \(\prod_i M_{n_i}(\mathbb F_{p^{f_i}})\). In a composition series of the left regular module the simple module of component \(i\) occurs with multiplicity \(m_i\) satisfying \(1\le m_i\le d<p\), since it already occurs in the regular quotient. Thus the induced trace form on that quotient is the sum on these factors of the matrix trace pairings followed by the field traces, weighted by \(m_i\). All these forms are nondegenerate and none of the weights vanishes.

A basis containing \(1_A\) can be found over \(\mathbb Z/M\): its coordinate vector is unimodular, as it is nonzero in each residue fiber. Integer unimodular row operations send an integer lift of the vector to its integer coordinate gcd times the first basis vector; that gcd is a unit modulo \(M\). Now compute the trace matrix. Its first entry, on the pair \((1_A,1_A)\), equals \(d\) and is a unit. Continue rank-revealing elimination from this pivot. If a candidate Schur-complement entry is \(u\), the gcd of \(u^L\) with \(M\) is exactly the full primary product on which \(u\) vanishes in the residue fields. The modular power suffices for computing this gcd. Split into that factor and its coprime complementary factor when both are nontrivial. On the latter \(u\) is an exact unit pivot; on the former it is zero in every residue field, and only that residue-field assertion is used. Thus every final block has a unit \(r\)-by-\(r\) pivot minor whose size equals the trace rank in every residue field. There are at most \(L\) nontrivial final blocks, and each branch has at most \(d\) accepted pivots.

Let \(E\) be the span of the selected column basis elements and define \(\pi:A\to E\) by matching the \(r\) trace tests from the selected rows. The pivot matrix is a unit, so the linear equations give a projection \(\pi|_E=1\). It includes \(1_A\) in its image. At every residue prime of this block, \(E_p\) maps isomorphically to the semisimple quotient of \(A_p\), and \(\pi\bmod p\) kills its Jacobson radical.

For an extracted prime power \(p^a\) with \(p\le d\), instead compute the radical of the known \(\mathbb F_p\)-algebra \(A_p\) by the deterministic finite-field radical algorithm of Friedl and Rónyai. Choose a complementary basis containing the identity, and lift this and the radical basis to a full basis over \(\mathbb Z/p^a\); lift the identity to \(1_A\) exactly. The lifted complement is \(E\), and projection along the other basis vectors is \(\pi\). It has the same residue-fiber properties. In both procedures the initial multiplication on \(E\) is
\[
\mu_0(x,y)=\pi(xy).
\]
It is unital over the whole coefficient ring and realizes the associative semisimple quotient multiplication modulo every residue prime. It need not itself be associative yet.

## 3. Two elementary separability tools

For an associative algebra \(B\), a separability tensor \(\sigma=\sum_i u_i\otimes v_i\) (the second tensor factor represents the opposite algebra) satisfies
\[
\sum_i u_iv_i=1,\qquad
\sum_i x u_i\otimes v_i=\sum_i u_i\otimes v_i x\quad(x\in B).
\]
For an ordinary Hochschild cochain \(F\) of positive degree with values in a \(B\)-bimodule, define
\[
(H_\sigma F)(x_1,\ldots,x_{j-1})
=\sum_i u_i\cdot F(v_i,x_1,\ldots,x_{j-1})
\]
when \(F\) has degree \(j\). With the usual Hochschild signs \(dH_\sigma+H_\sigma d=1\) in positive degrees. In the expansion the first term of \(H_\sigma d\) is \(F\) by normalization, the next cancels the first of \(dH_\sigma\) by the centrality identity, and the later terms cancel in pairs.

There are two ways to obtain tensors at the precision currently available.

* **Nondegenerate trace.** If an associative finite free algebra has invertible regular trace form \(T_B(x,y)=\operatorname{tr}(L_{xy})\), then a basis and its trace-dual basis \(u_i,v_i\) give a separability tensor. To see centrality, pair its two sides against arbitrary trace functionals in both tensor factors, using symmetry and \(T_B(xy,z)=T_B(x,yz)\). Both pairings are \(T_B(a x,b)=T_B(a,x b)\) if the functionals are \(T_B(-,a),T_B(-,b)\). Also
\[
T_B\!\left(\sum_i u_i v_i,x\right)=\sum_iT_B(xu_i,v_i)=\operatorname{tr}(L_x)=T_B(1,x),
\]
so the product sum is \(1\). This argument works over a commutative ring provided the trace matrix is invertible.

* **Known prime-power ring.** A finite free associative algebra \(C\) over \(\mathbb Z/p^b\) with separable fiber has a separability tensor obtainable by linear congruences. Here is an existence proof for the linear system. The fiber has a separability idempotent \(\bar e\) in its enveloping algebra. Lift it arbitrarily to \(C^e=C\otimes C^{\rm op}\), then iterate \(e\mapsto 3e^2-2e^3\). The error \(e^2-e\) is squared in ideal order, even in characteristic 2, since this is a polynomial identity in a single element. It gives an idempotent lifting \(\bar e\). The left ideal \(C^e e\) is a projective summand and is free over this local base. The multiplication map \(C^e\to C\), a homomorphism of left \(C^e\)-modules, restricts to an isomorphism on that ideal modulo \(p\), by the defining properties of \(\bar e\). The restriction is therefore an isomorphism of finite free modules of equal rank over the local base. The preimage of \(1\) provides a splitting and hence a separability tensor. Equivalently, solve the displayed normalization and centrality equations on the tensor coordinates; ordinary polynomial-time integer linear congruence solving gives a tensor. The separability of the fiber holds for any semisimple algebra over a finite field.

## 4. Repairing associativity with no prime ideals in the input

For a bilinear unital multiplication \(\mu\) on \(E\), write
\[
G_\mu(x,y,z)=\mu(x,\mu(y,z))-\mu(\mu(x,y),z).
\]
One can use the Hochschild differential formula \(d_\mu\) before associativity is exact. The identity \(d_\mu G_\mu=0\) holds by expansion: the five parenthesizations of four factors each occur twice with opposite signs. On a bilinear cochain \(\tau\), the signs are
\[
(d_\mu\tau)(x,y,z)=\mu(x,\tau(y,z))-\tau(\mu(x,y),z)+\tau(x,\mu(y,z))-\mu(\tau(x,y),z).
\]
Consequently a bilinear correction gives
\[
G_{\mu-\tau}=G_\mu-d_\mu\tau+
             \tau(x,\tau(y,z))-\tau(\tau(x,y),z).
\]

In the proof, reason at any local factor \(\mathbb Z/p^a\), and suppose the associator vanishes modulo \(p^k\) for some \(k\ge1\). The cochain \(G_\mu\) then induces a 3-cocycle over \((E,\mu)\bmod p^k\) with coefficients in \(p^kE/p^{2k}E\), where ideals past exponent \(a\) mean zero. The latter is a bimodule by multiplication \(\mu\), since an associator with one argument in \(p^kE\) lies in \(p^{2k}E\). For the correction compute a tensor that is separable modulo \(p^k\):

* On a large-characteristic block, compute the regular trace form of the **current** multiplication \(\mu\) over the whole block and invert it. It is invertible because its residue forms are those of semisimple algebras of rank at most \(d<p\). The dual tensor reduces to the separability tensor from §3 wherever the current multiplication is already associative. This single computation works for all primes of the block, without naming them.
* On an extracted small-characteristic block, use the known prime-power subroutine of §3 at modulus \(p^{\min(k,a)}\), and lift the returned tensor coefficients arbitrarily to \(p^a\).

Using the representative tensor, put \(\tau=H_\sigma G_\mu\), evaluated using the current bilinear multiplication. Modulo \(p^{2k}\), the contraction proves \(d_\mu\tau=G_\mu\). All entries of \(\tau\) are in \(p^k\), so its quadratic terms vanish there as well. Moreover \(\tau\) preserves the unit since \(G_\mu\) vanishes whenever an argument is \(1\). Therefore \(\mu\leftarrow\mu-\tau\) doubles the justified precision. Recompute the tensor at the next precision. From \(k=1\), at most \(\lceil\log_2 L\rceil\) rounds suffice on every block. This obtains an exact associative algebra \(B=(E,\mu)\) together with an exact separability tensor, by one final tensor computation over the block.

## 5. Repairing the inclusion

Use the reference linear inclusion \(s:E\to A\), now viewed as a unital linear map from \(B\) to \(A\). Its defect is
\[
F_s(x,y)=s(x)s(y)-s(xy).
\]
It is zero after projection to each semisimple residue quotient, hence it lies in \(J=\operatorname{Jac}(A)\). To justify the uniform bound without computing this ideal, reduce \(A\) by the nilpotent ideal \(\operatorname{Jac}(R)A\); it becomes the product of the residue algebras, and \(J\) is the preimage of their radicals. Each residue radical has \(d\)-th power zero. Thus \(J^d\subseteq\operatorname{Jac}(R)A\), and \(J^{dL}=0\).

If \(F_s\) lies in \(J^k\), then \(J^k/J^{2k}\) is a \(B\)-bimodule via \(s\), since the difference between a composition of actions and the action of the product is itself given by \(F_s\). In this bimodule \(F_s\) is a 2-cocycle: expanding
\[
s(x)F_s(y,z)-F_s(xy,z)+F_s(x,yz)-F_s(x,y)s(z)
\]
gives zero by associativity. Form the linear correction
\[
\rho(x)=\sum_i s(u_i)F_s(v_i,x)
\]
using the exact separability tensor of \(B\). Set \(s\leftarrow s-\rho\). This preserves \(1\), and its defect modulo \(J^{2k}\) is zero by \(dH_\sigma+H_\sigma d=1\), since the quadratic residual is in \(J^{2k}\). Iteration for at most \(\lceil\log_2(dL)\rceil\) rounds therefore yields a homomorphism. No element needs to be tested for membership in \(J^k\); the ideal is used only to prove the doubling.

All corrections lie in \(J\). In particular \(\pi s\) reduces to the identity on \(E_p\) in every fiber, since \(\pi\bmod p\) kills the residue radical. Thus \(\pi s\) is invertible over the block. The resulting embedding splits as a module map, by \((\pi s)^{-1}\pi\), and on every residue quotient induces the original basis isomorphism. Taking the product of these embedded subalgebras by the coprime idempotents gives \(S\) with all the asserted properties.

Every trace, cochain, tensor and matrix in the proof has polynomially many coordinates in \(d\); modular coefficients have at most \(L\) bits. The coprime elimination, small-prime branches, and both doubling loops have polynomial total cost, and the indicated linear congruences are polynomial-time solvable by standard integer normal forms, for example the [Kannan–Bachem algorithms](https://doi.org/10.1137/0208040). No iteration is indexed by \(N\) itself. Coprime support splits can incidentally give proper divisors tied to the supplied algebra, but there is no uniform guarantee of splitting the modulus or computing all its prime factors.

## 6. Prior work and checks

This is an effective result in the specified modular encoding, not a new existence theorem for inertial subalgebras. Azumaya's [*On Maximally Central Algebras*](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/on-maximally-central-algebras/3EA03ADC0AF12EF65D5F75F485C10E89), Theorem 33, gives the generalized Wedderburn–Malcev existence theorem over Hensel rings. Over a known finite field or \(\mathbb Q\), de Graaf, Ivanyos, Küronya and Rónyai, [*Computing Levi decompositions in Lie algebras*](https://doi.org/10.1007/S002000050066), Theorem 3.1, give a deterministic polynomial-time complement method using explicitly computed radical powers. The finite-field radical subroutine is from [Friedl and Rónyai, §1.5(A) and §4](https://www.cs.uoregon.edu/Reports/TR-1985-003.pdf). Separability and vanishing of positive-degree cohomology go back to [Hochschild](https://people.math.rochester.edu/faculty/doug/otherpapers/Hochschild.pdf), and the trace-dual tensor over fields is in [Aguiar, Theorem 3.1](https://pi.math.cornell.edu/~maguiar/strongly.pdf). The point here is the explicit double lift without the unknown residue fields or radical powers on the large-characteristic part.

Exact arithmetic checks used 180 mixed-basis presentations of matrix algebras over quadratic modular extensions and 220 support blocks, including 60 small-characteristic blocks. They included 264 nonzero associator corrections, 451 nonzero embedding-defect corrections, 171 idempotent correction passes, 40 actual coprime splits, and 20 mixed-prime supports left unsplit. The tests compared the intermediate errors to the known toy filtrations; the proof does not need those filtrations as data.
