# Exact sparse additive spectra on finite-algebra networks

## The theorem

The input is a finite set V. Each variable v has a finite-dimensional unital commutative \(\mathbb Q\)-algebra \(A_v\), given by an explicit basis, unit and multiplication table with rational coefficients. We also have a supplied tree decomposition: for each tree node a bag \(B_t\subseteq V\), every variable occurs, and bags containing any given variable form a connected subtree. A local constraint is an element \(q\in A_S=\bigotimes_{v\in S}A_v\) with \(S\subseteq B_t\) in a specified bag; impose \(q=0\). A local observable is an element \(\theta_j\in A_{S_j}\) in a specified bag. Each constraint or observable is assigned once. A configuration is a tuple of complex characters \((\chi_v:A_v\to\mathbb C)\). Select the configurations satisfying all constraints, and observe the sum \(\Theta=\sum_j \chi_{S_j}(\theta_j)\), where \(\chi_S=\bigotimes_{v\in S}\chi_v\). Distinct characters remain distinct choices even when some of their input observables agree. The empty tensor is \(\mathbb Q\).

Suppose a bound \(D\ge 0\) is supplied and promised to bound the number of distinct feasible values of \(\Theta\). Let \(S_{\rm in}\) be the total bit length of the explicit local and tree data, \(R=\max(1,\max_v\dim A_v)\), and \(w+1\) the largest bag size. There is a deterministic algorithm with bit cost \(\operatorname{poly}(S_{\rm in},D,R^{w+1})\) which outputs a monic squarefree polynomial \(C\in\mathbb Q[T]\) of degree \(r\le D\) and \(M\in\mathbb Q[T]\) of degree \(<r\), such that the roots of \(C\) are exactly the feasible values \(\alpha\) and \(M(\alpha)\) is the number of feasible configurations with sum \(\alpha\). For no configurations use \((C,M)=(1,0)\). No bound on the support of an intermediate partial sum is needed. In particular, ignoring the constraints can give exponentially many values, and the global tensor algebra may have exponential dimension. The algorithm uses only exact rational linear algebra and polynomial arithmetic, not complex root enumeration, irreducible decompositions or numerical approximations.

There is an optional real-spectrum refinement. If the feasible values of \(\Theta\) are all real, the same computation detects whether \(r>D\); doubling D until successful gives an algorithm polynomial in the actual output support size r and the other parameters. An easily checked sufficient condition is that each local observable has entirely real spectrum in its own algebra.

## 1. Reduced local algebras, zero sets and trace pushforward

We may replace each \(A_v\) by its reduced quotient. One computes the nilradical as the radical of the trace pairing \((x,y)\mapsto\operatorname{Tr}(M_{xy})\), where \(M_u\) denotes multiplication. To verify the formula, extend scalars to \(\mathbb C\) and decompose the finite algebra into its local Artinian factors. On a factor of dimension \(\ell\), \(M_{xy}\) is \(\chi(x)\chi(y)I\) plus a nilpotent. The trace pairing is therefore \(\sum_\chi\ell_\chi\chi(x)\chi(y)\), and the character values form a surjective map onto the product of one copy of \(\mathbb C\) per factor. In characteristic zero each \(\ell_\chi\ne0\), so the radical is precisely the common kernel of the characters. This computes the quotient and the maps on all supplied data by rational basis reduction. A zero variable algebra has no configuration, so handle it separately. From here all bag algebras are finite étale: their complexifications are products of copies of \(\mathbb C\) indexed by tuples of local characters. No decomposition has to be computed.

In a reduced algebra A supplied by a table, compute the mask \(e_q\) for \(q=0\) as the multiplicative identity of the ideal \(\ker M_q\). Over \(\mathbb C\) the kernel is precisely the product of character coordinates with \(\chi(q)=0\); in the original rational algebra it has a unique identity. If \(u_i\) is a rational vector-space basis of the kernel, solve \(e_q\in\ker M_q\) and \(e_q u_i=u_i\) for all i. The zero ideal has identity 0 in this convention. Thus \(e_q\) takes the values 0 and 1 at exactly the intended characters, including reducible and entirely infeasible cases. Products of masks encode all constraints assigned to a bag.

For a unital map \(\iota:A\to B\) of reduced finite rational algebras, define the unnormalized trace pushforward of \(f\in B\) to be the unique \(m\in A\) with
\[
\operatorname{Tr}_{A}(ma)=\operatorname{Tr}_{B}(f\,\iota(a))\quad(a\in A).
\tag{1}
\]
Nondegenerate trace pairing gives the unique solution. After extending to \(\mathbb C\), choosing each coordinate idempotent as a test function in (1) proves that \(m(\alpha)=\sum_{\beta:\beta\circ\iota=\alpha}f(\beta)\). This holds even for a noninjective map and gives 0 for an empty fibre. For bag-to-separator maps the inclusion is tensoring with units; \(A_B=A_S\otimes A_{B\setminus S}\), so pushforward also equals \(\operatorname{id}_{A_S}\otimes\operatorname{Tr}_{A_{B\setminus S}}\). In particular there is no division by fibre sizes, and restriction maps are never treated as choices that multiply the count.

## 2. Approximation-free moments with no partial-support promise

Temporarily scale all observables by a common positive integer \(s\); its construction and uniform size bounds are given in §3. Use a jet of order \(2D\) at each bag. A jet is a vector of coefficients expressed in the divided-power basis, with product
\[
(a*b)_j=\sum_{i=0}^{j}\binom ji a_i b_{j-i}.
\tag{2}
\]
It is the ring of truncated power series written as \(\sum_j a_j t^j/j!\). The jet \(J(z)=(1,z,z^2,\ldots,z^{2D})\) obeys \(J(z)*J(z')=J(z+z')\). Treat any mask \(e_q\) as the constant jet \(e_q\).

Root the tree. At a node t combine all local masks and jets \(J(s\theta_j)\) assigned there with all child jets pulled back by the corresponding separator embeddings. Apply (1) component by component from the bag to its intersection with the parent, or to \(\mathbb Q\) at the root (empty external separator). Denote by \(V_t\) the variables occurring in the subtree at t and by \(S_t\) its external separator. The j-th output coordinate at a fixed character of \(A_{S_t}\) equals
\[
\sum_{\substack{\chi_{V_t}\text{ extends that character}\\
                 \text{all subtree constraints hold}}}
\left(\sum_{\theta_i\text{ assigned in the subtree}}s\chi(\theta_i)\right)^j ,
\tag{3}
\]
with \(z^0=1\) including z=0. Indeed the variable sets of different child subtrees are disjoint outside the current bag, and a child shares exactly its separator with that bag. Otherwise a repeated occurrence would violate the connected-bag property for some variable. Thus, after conditioning on the bag, the sets of child extensions form a Cartesian product. Multiplying their jets counts ordered combinations once, with (2) forming powers of the sum. Summation over the bag characters agreeing with the parent proves (3). The same argument describes messages partway through combining a subset of local data and children.

At the root the j-th scalar is \(m_j=\sum_\alpha n_\alpha(s\alpha)^j\), for \(0\le j\le2D\), where \(n_\alpha\) is the desired number of configurations. In particular \(m_0\) detects the empty case. Only \(O(D)\) coefficients per bag element were kept, even if (3) summed exponentially many distinct underlying partial values.

## 3. Rational bit-size control independent of depth

Two quantitative observations bound the coefficient size of all messages.

**Trace coordinate bound.** Let \(A\) be any reduced rational algebra of dimension a, with arbitrary explicit rational basis \(u_1,\ldots,u_a\). Choose a common positive integer \(\delta\) clearing the denominators of all matrices \(M_{u_i}\). The matrices \(M_{\delta u_i}\) are integral. Their bit lengths are polynomial in the dimension and input length of the table. Every character value \(\chi(\delta u_i)\) is an algebraic integer with absolute value at most a times the maximum absolute matrix entry, since it is an eigenvalue. The Gram matrix \(G_{ij}=\operatorname{Tr}_A((\delta u_i)(\delta u_j))\) is nonsingular, integral, and of polynomial entry bit length.

Suppose \(z\in A\) and every \(\chi(z)\) is an algebraic integer of absolute value at most H, with H at least one. The right sides \(\operatorname{Tr}_A(z\,\delta u_i)\) are rational algebraic integers (sums of products of algebraic integers), hence integers, and have absolute value at most \(aH\max_\chi|\chi(\delta u_i)|\). Solve with G for the coordinates in the basis \((\delta u_i)\), then rescale to the original one. Hadamard's determinant bound applied to G and to the augmented matrix gives numerator and denominator bit lengths polynomial in the table input length, a and \(\log H\). In fact the only denominators needed in the integral-scaled basis divide the fixed \(\det G\), independently of the network. This bound does not increase with the number of prior eliminations.

**Scale and apply.** For each observable take its multiplication matrix in its reduced local algebra. The product of all their rational entry denominators serves as s, with bit length polynomial in \((S_{\rm in},R^{w+1})\). All \(s\chi(\theta_i)\) are then algebraic integers. Each has magnitude at most a bound \(Q\ge1\) whose logarithm is polynomial in \((S_{\rm in},R^{w+1})\), from the row-sum bound for integral multiplication matrices. Let J be the number of observables, and \(U=\prod_v\dim A_v\) (after reduction). For every character of any separator or bag, any completed j-th combination or message coordinate is a sum of at most U algebraic integers, each a j-th power of a sum of at most J scaled values. It is itself an algebraic integer with magnitude at most \(U\max(1,JQ)^j\). The logarithm of this bound is \(O(\log U+D\log\max(1,JQ))\) and \(\log U=\sum_v\log\dim A_v\). The trace-coordinate lemma therefore gives uniform polynomial coefficient bit length at all these steps. Within any one multiplication, pushforward or elimination, exact rational arithmetic can be performed with polynomial bit growth in the sizes of its currently bounded inputs (for matrix operations use integer-cleared fraction-free elimination). The number of steps is polynomial in the supply of bags and local items, the jet length and the largest explicit bag dimension. Each fixed tensor table and its embeddings can be built from the reduced local tables in polynomial time in \((S_{\rm in},R^{w+1})\); only at most \(w+1\) local factors are multiplied in each table entry. This yields the promised bit cost without a rational-coefficient height recurrence along the tree.

All root moments themselves are now rational algebraic integers, hence integers, though the algorithm does not require this for manipulating them.

## 4. Recovering roots and all multiplicities exactly

Group identical scaled feasible values into distinct \(\lambda_1,\ldots,\lambda_r\), with positive integer weights \(n_i\). For any k let \(H_k=(m_{i+j})_{0\le i,j<k}\). Under the promise \(r\le D\), the largest \(k\le D\) with nonzero determinant is r, taking r=0 for the empty configuration case. In fact \(H_k=V_k\operatorname{diag}(n_i)V_k^{\mathsf T}\), where \((V_k)_{ij}=\lambda_j^i\). For k=r, \(V_r\) is square and invertible; for k>r the rank is at most r. Some matrices below r may be singular for complex values, so do not stop at the first singular leading matrix. Solve
\[
 H_r(c_0,\ldots,c_{r-1})^{\mathsf T}=-(m_r,\ldots,m_{2r-1})^{\mathsf T}.
\]
The coefficients of \(\prod_i(T-\lambda_i)\) satisfy this relation because each \(\lambda_i\) is a root. The system has a unique solution, so \(C_s(T)=T^r+\sum_i c_iT^i\) is exactly that product. It is squarefree.

In \(\mathbb Q[T]/(C_s)\), solve the trace-pairing equations
\[
 \operatorname{Tr}_{\mathbb Q[T]/(C_s)}(M_s T^j)=m_j \quad (0\le j<r).
\]
Multiplication traces after complexification are sums over the roots, with each root represented once. The system is nonsingular since \(C_s\) is squarefree. Its solution satisfies \(M_s(\lambda_i)=n_i\) by the invertible Vandermonde matrix. Return \(C(T)=s^{-r}C_s(sT)\) and \(M(T)=M_s(sT)\). All basis powers, trace matrices and exact solves through this step have polynomial bit cost by the same minor and denominator estimates. This is a Prony or sparse-interpolation reconstruction, not a new moment inversion theorem.

If the \(\lambda_i\) are real the real matrix \(H_{D+1}\) is the Gram matrix of \(V_{D+1}\operatorname{diag}(\sqrt{n_i})\), so its rank is \(\min(D+1,r)\), including when \(r>D\). This proves the stated real-spectrum rejection and output-sensitive variant. Local spectra that are all real can be certified by comparing each squarefree characteristic polynomial's degree with its exact rational Sturm real-root count. No analogous above-bound detection is claimed for general complex sums.

## 5. Host-cover consequence and scope

Fix an integer radix \(b\ge2\). Suppose such a network, of bounded width and polynomial total bit size, is generated from N alone, and that its feasible additive spectrum obeys a polynomial bound D. If each prime \(p\ge b\) dividing N has a root of its canonical base-b digit polynomial in that spectrum, the recovered C is an effective host for all those primes. The arbitrary-radix Cohn theorem gives irreducibility of each digit polynomial, so having one root in common suffices over \(\mathbb Q\). Factor C over \(\mathbb Q\), retain digit-shaped factors whose values at b are primes dividing N, and read off multiplicities by exact division; handle the finitely many primes below b separately. If only some true primes satisfy coverage, this obtains exactly those and the remaining cofactor. The hypothesis about observable coverage is part of the proposed use, not a result for unrestricted N.

In contrast to using a single bag observable, no given small algebra has to contain any one of these final values as a character value. For an exact illustration take separate domains of square roots \(x^2=2\), \(y^2=3\), and a Boolean h with \(h(h-1)=0\). For each \(i=0,\ldots,n-1\), add two Boolean variables \(u_i,v_i\) in a bag and the constraint \(u_i=v_i\). Use separate singleton bags for x, y and h; connect all bags into a tree through empty separators. The sum is
\[
\Theta=x+y-4-2h+\sum_{i=0}^{n-1}2^i(u_i-v_i).
\]
Its feasible support has eight values, each of multiplicity \(2^n\). The equality constraints cancel the binary contributions, whereas without them at least \(2^n\) distinct values already arise by fixing x, y, h and all v. The two minimal polynomials are \(P_4(T)=(T+4)^4-10(T+4)^2+1\) and \(P_6(T)=(T+6)^4-10(T+6)^2+1\). The four roots of each are distinct, and the groups are disjoint: equality across groups would require 2 to equal an integer combination of \(2\sqrt2,2\sqrt3\) with coefficients from \(\{-1,0,1\}\), impossible by the basis of \(\mathbb Q(\sqrt2,\sqrt3)\). The sum \(x+y\) is nonzero, and \(1/(x+y)=y-x\) because \(y^2-x^2=1\); both original square roots can thus be recovered rationally from their sum. Every root of either polynomial has degree four, so no one bag (whose algebra is a product of fields of degrees one or at most two) contains it as a character value. The root polynomial is \(C=P_4P_6\), with constant multiplicity polynomial \(M=2^n\). In radix \(b=952\) these two polynomials' coefficients are ordinary digits and give respectively \(835269872737\) and \(842281582057\), both prime by exact trial up to square root. For the finite product \(703532429853469412680009\) they are consequently its two digit factors recovered by the host. This verifies representability and cover in one toy family of presentations; no asymptotic prime pattern or unrestricted factoring is claimed.

The method combines standard tree-decomposition sum-product, trace descent in finite étale algebras, and exact sparse moment reconstruction. The quantitative assertion is their synthesis on explicit rational finite-algebra inputs: the nonlocal projection needs only a small final feasible support, carries a dense exact multiplicity polynomial, and has a depth-independent rational bit-size estimate. Prior chordal elimination and chordal networks already use bounded graphical width for ordinary coordinate projection and total zero count; this statement does not claim those tasks as new.
