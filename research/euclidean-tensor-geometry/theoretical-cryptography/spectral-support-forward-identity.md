# Exact forward-law identity at fixed modulus: a spectral-support boundary

A fully specified linear image of independent cyclic noise may have exponentially many output values. Exact factorization of such a law nevertheless has a polynomial-time test when the only vanishing Fourier coefficients come from uniform subgroup directions. This condition is automatic at prime modulus for rational scalar tables. At every composite modulus, genuine holes in that support are already enough for coNP-completeness, even with uniform marginal blocks and a single fixed strictly positive scalar law.

No unknown coefficient, observed transcript, or cryptographic target is involved. The decision concerns two supplied forward probability laws, or a supplied law and the product of its marginals. It does not evaluate the probability of a specified output or recover a hidden input.

## 1. Statements

Fix an integer \(q\ge2\), and let \(G\) be a supplied product of cyclic groups of orders dividing \(q\). An input law is
\[
                  Y=\sum_{i=1}^m a_i Z_i\ \in G, \tag{1}
\]
where \(a_i\in G\), \(Z_i\in C_q=\mathbb Z/q\mathbb Z\) are independent, and each scalar law \(\mu_i\) is given by an explicit rational table; multiplication is integer scalar multiplication. A deterministic start can be included as one deterministic term. When asking for block independence, a product decomposition of the output into designated blocks is part of the input.

**Theorem.**

1. Suppose each scalar Fourier support \(\{\chi:\widehat\mu_i(\chi)\ne0\}\) is a subgroup of \(\widehat{C_q}\). Then equality between two such supplied laws is decidable in deterministic polynomial bit time for fixed \(q\). So is exact joint independence of any supplied output blocks. No group-wide table is constructed. The test also applies to arbitrary rational tables when \(q\) is prime.
2. For every fixed composite \(q\), without the support promise, exact independence of two designated blocks is coNP-complete. Hardness holds when all scalar laws are the *same fixed strictly positive rational table*, both output marginals are uniform on their declared blocks, and each supplied direction \(a_i\) has at most four nonzero coordinates. Exact forward-law equality is likewise coNP-complete. These are worst-case statements about supplied sparse linear maps, not claims about special ring-structured matrices or approximate equality.
3. For a prime-power \(q\), an additional structural criterion holds after removing the uniform subgroup. The remaining blocks are independent exactly when each scalar source is nonconstant in at most one block. A precise averaged spectral defect furthermore bounds the distance to the product of the marginals, with sharp first-order factor two; see Section 5.

The polynomial exponent in the general test may depend on \(q\); it does not give the earlier progression-law algorithm's uniformity in a binary-encoded prime for that special class.

## 2. Remove uniform subgroup directions

Use the convention \(\widehat\lambda(\chi)=\mathbb E[\chi(X)]\) for \(X\sim\lambda\). If the support of \(\widehat\mu_i\) is a subgroup, write it as \(\operatorname{Ann}(W_i)\) for a subgroup \(W_i\le C_q\). A law with that support is uniform conditionally within each coset of \(W_i\). This follows directly by Fourier inversion, or from \(U_{W_i}*\mu_i=\mu_i\), where \(U_W\) is the uniform law on \(W\). The scalar law on \(C_q/W_i\) has no Fourier zeros.

The support of the transform of (1) is exactly \(\operatorname{Ann}(W)\), where
\[
                            W=\sum_i a_i W_i. \tag{2}
\]
Indeed \(\widehat Y(\chi)=\prod_i\widehat\mu_i(\chi\circ a_i)\), and \(\chi\circ a_i\) is trivial on \(W_i\) precisely when \(\chi\) is trivial on \(a_iW_i\). For two laws, differing \(W\)'s thus certify inequality. If they coincide, equality is equivalent to equality after projecting to \(G/W\), and every projected term has no Fourier zeros as a function on \(\widehat{G/W}\). This formulation does not require the original scalar tables to be changed. Subgroup generators, quotient coordinates, and arithmetic are obtained by integer Smith computation on the known cyclic-coordinate relations. All required data have polynomial bit size. Testing independence is comparing the supplied law with the law obtained by using fresh independent copies of its sources for each marginal block; all those projected factors retain the same scalar tables. If \(q=p\) is prime, a rational table can vanish at a nontrivial character only when its polynomial of degree at most \(p-1\) is a scalar multiple of \(\Phi_p\), hence when the table is uniform. Thus (2) automatically handles every rational scalar input at a prime.

## 3. An exact polynomial test for the nonvanishing comparison

After Section 2, write \(D=\widehat{G/W}\) and \(K=\mathbb Q(\zeta_q)\). Equality is equivalent to
\[
        F(x)=\prod_i f_i\big(h_i(x)\big)=1 \quad\text{for all }x\in D. \tag{3}
\]
Here \(h_i:D\to C_q\) is the pullback exponent for its primal direction \(a_i\), and \(f_i\) is a table of Fourier values or inverses of Fourier values from the two inputs. Only reached table entries are used, and all belong to \(K^\times\). We prove a test for (3) even for arbitrary such nonzero tables in \(K\). It uses only field arithmetic, not numerical logarithms, algebraic multiplicative-relation computations, or factoring algebraic numbers.

### 3.1. Separating a listed Fourier support in a small subgroup

If a primal list \(U\subseteq\widehat D\) has size \(B\), construct a subgroup \(D_0\le D\) on which the restrictions of its distinct characters are distinct. Start with the nonzero differences of the listed primal elements. For a uniform dual character evaluation point in \(D\), each surviving nonzero difference is sent to 1 with probability at most \(1/2\). A point that leaves at most half surviving can be found by conditional expectations, assigning its cyclic coordinates one at a time. For a fixed partial assignment and a listed difference, the unassigned sum is uniform on the subgroup generated by its remaining coordinate pairings. The chance of completing to 1 is zero or the reciprocal of its order, computable by a gcd in \(C_q\). Try the at most \(q\) possibilities per coordinate. After \(O(\log(B+1))\) choices, no difference survives all of them. The subgroup they generate has at most \(q^{O(\log(B+1))}\) points, and can be enumerated. For fixed \(q\) this is polynomial. A list of at most one element needs only the trivial subgroup.

Take \(U=\bigcup_i \langle a_i\rangle\) in the quotient, adjoining \(0\). A sum of scalar functions of the \(h_i(x)\) has Fourier support in \(U\): a function on the cyclic target expands on its characters, whose pullbacks are exactly directions in those lines. The same holds for a fixed translate of one of the \(h_i\).

### 3.2. First eliminate the free part

Let \(H\le K^\times\) be the finitely generated multiplicative group generated by the finitely many used table values, and \(T\) its finite torsion subgroup. Map (3) to the rational vector space \(H\otimes_{\mathbb Z}\mathbb Q\), using additive notation there. Each scalar coordinate of the image is a sum of functions of the \(h_i\), supported on the known list \(U\) in Fourier space. If all evaluations on \(D_0\) are equal to 1 in (3), their images vanish. The restricted Fourier characters from \(U\) are distinct and linearly independent on \(D_0\), so every Fourier coefficient of these images is zero. It follows that \(F(x)\in T\) for every \(x\in D\). This is only an argument in the proof; the test does not compute \(H\), its basis, or its torsion.

This verification alone is insufficient. For example, on a binary group an undiscovered sign character can vanish as a phase on a proper tested subgroup while being nontrivial elsewhere.

### 3.3. Test the finite phases without losing carries

A root of unity of order \(b\) in \(K\) satisfies \(\varphi(b)\le [K:\mathbb Q]\). The elementary inequality \(\varphi(b)^2/b\ge1/2\) follows multiplicatively from the factors \(r^{j-2}(r-1)^2\) for prime powers \(r^j\parallel b\). Thus there is a fixed bound \(B_q=2\varphi(q)^2\) on all possible orders. For each prime \(\ell\le B_q\), put \(s=\lfloor\log_\ell B_q\rfloor\); this suffices for every \(\ell\)-part of \(T\). There exists a homomorphism from \(H\) to \(C_{\ell^s}\) that is injective on the \(\ell\)-primary part of \(T\) and zero on the other primary parts: use a decomposition of a finitely generated abelian group and embed the cyclic \(\ell\)-part of its roots of unity. We need not compute the homomorphism. Its image \(g_\ell(x)\) on \(F(x)\) has the form of an additive sum of cyclic table pulls.

Write \(D=D_\ell\times D'\), where \(D_\ell\) contains its \(\ell\)-primary cyclic coordinates and \(D'\) its complementary primary coordinates. Use explicit CRT coordinates within each cyclic factor. Construct \(D'_0\le D'\) separating the projection of \(U\) on \(\widehat{D'}\), by Section 3.1. Put \(v=v_\ell(q)\) and \(L=\ell^v s\). Test the original equality \(F(x)=1\) on all points of
\[
 \big\{z\in D_\ell:\text{at most }L-1\text{ of its cyclic coordinates are nonzero}\big\}
                              \ \times\ D'_0 . \tag{4}
\]
This is a polynomial list at fixed \(q\), including when \(v=0\) and \(D_\ell=0\).

For each fixed \(z\) on the left of (4), the function \(g_\ell(z,\cdot)\) still has Fourier support within the listed projection of \(U\), now in coefficients modulo \(\ell^s\), a characteristic coprime to \(|D'|\). More explicitly, use \((\mathbb Z/\ell^s)[u]/(\Phi_Q(u))\) with \(Q\) the exponent of \(D'\), whose constants embed faithfully by monicity. Orthogonality and inversion work for \(D'\) and its subgroups: nontrivial character sums are zero over \(\mathbb Z[\zeta_Q]\) before reduction and group orders are units modulo \(\ell^s\). Distinct restricted characters therefore remain linearly independent over this coefficient ring. Equality on (4) implies \(g_\ell(z,y)=0\) for all \(y\in D'\) and every listed \(z\).

For fixed \(y\), each summand of \(g_\ell(\cdot,y)\) factors through a translate of a homomorphism to \(C_{\ell^v}\), with target coefficients modulo \(\ell^s\). In the group algebra of \(C_{\ell^v}\) over \(\mathbb Z/\ell^s\), writing \(T_1\) for translation by one, \((T_1-1)^{\ell^v}\) is divisible by \(\ell\), since modulo \(\ell\) it equals \(T_1^{\ell^v}-1=0\). Hence the \(L\)-th augmentation power is zero. Every mixed finite difference of order \(L\) of the summand vanishes, since each translation difference is divisible by \(T_1-1\). The same holds for the sum. To evaluate the sum at any coordinate tuple \(z\), expand its total translation as the product of \(1+\Delta_i\) for its individual coordinates and apply at zero. All terms using \(L\) or more coordinate differences vanish. The rest use only values of the sum at tuples with at most \(L-1\) nonzero coordinates, already proved zero. Therefore \(g_\ell=0\) everywhere. After testing all the finitely many primary phase lists, \(F(x)=1\) everywhere.

The number of probes is polynomial in the dimension and number of given factors at fixed \(q\). Each can be evaluated exactly by multiplying Fourier table values in the fixed cyclotomic field and cross-multiplying the two products in (3); exact rational bit lengths grow at most polynomially. This proves the upper bound.

## 4. Hardness when zeros do not form a subgroup

The complement of equality has a polynomial witness: a character at which the two products of Fourier values differ. Likewise the complement of independence uses a character at which the joint transform differs from the product of the projected transforms. With \(q\) fixed, check these witnesses by exact cyclotomic arithmetic. Thus both decisions are in coNP.

### 4.1. Composite prime powers

Let \(q=p^e\), \(e\ge2\), and use the same positive table
\[
         \mu=U_{C_q}+\frac{1}{2q}(\delta_0-\delta_{p^{e-1}})
\]
for every source. Its transform at an exponent \(w\ne0\) is \((1-\exp(2\pi i w/p))/(2q)\), so its support consists exactly of \(0\) and the units modulo \(q\). Write \(A(w)\) for this predicate. A listed linear form \(L\) on a dual frequency vector is implemented by adding its coefficient vector as a source direction in (1). The joint nonzero support is therefore the simultaneous truth of the listed \(A(L)\).

Reduce from positive ONE-IN-THREE SAT, with at least one clause. Use dual variables \(t\in C_q\) and \(x=(x_1,\ldots,x_n)\in C_q^n\); the two blocks are \(t\) and \(x\). Include \(A(t)\), and for each variable include
\[
\begin{split}
 &A(p^{e-1}x_i+t),\\
 &A(x_i-jt)\quad(0\le j<p),\\
 &A(x_i-jt+pt)\quad(2\le j<p).
\end{split} \tag{5}
\]
At \(t=0\), the first condition in (5) forces \(p\mid x_i\), and the second with \(j=0\) then forces \(x_i=0\). If \(t\) is a unit, exactly one \(j\in\{0,\ldots,p-1\}\) has \(p\mid x_i-jt\), and its condition forces \(x_i=jt\) modulo \(q\). For \(j\ge2\) the additional condition is impossible at that value because \(pt\) is a nonzero nonunit. Conversely \(x_i=0\) and \(x_i=t\) satisfy all of (5) for unit \(t\).

For a clause \((i,j,k)\), put \(L=x_i+x_j+x_k-t\) and include \(A(L)\) and \(A(p^{e-1}L)\). Together they require \(L=0\) in \(C_q\). For unit \(t\) and the two allowed values for each \(x_i\), this is exactly one true variable, since the integer coefficient of \(t\) belongs to \(\{-1,0,1,2\}\) and \(q\ge4\). A nonzero admissible joint frequency exists exactly when the formula is satisfiable. Neither marginal can have a nonzero admissible frequency: \(t=0\) forces \(x=0\), and \(x=0\) fails a clause at every unit \(t\). Thus both marginals are uniform and independence holds exactly when the formula is unsatisfiable. Each direction has at most four nonzero coordinates.

### 4.2. Two different prime divisors

Suppose instead that \(q\) has two different prime divisors. Select \(p\ge3\) and \(r\ne p\) dividing \(q\). Use a common positive table
\[
        \mu=U_{C_q}+\frac{1}{2q}(\delta_0-\delta_r)*(\delta_0-\delta_p).
\]
The four positions \(0,r,p,p+r\) are distinct modulo \(q\). On the dual exponents \(h=(q/p)L+(q/r)t\) with \(L\in C_p,\ t\in C_r\), this table is nonzero exactly when both \(L,t\) are zero or both are nonzero. At \(h=0\) it is 1; otherwise the product of the two differences vanishes exactly when one of the two prime-field coordinates is zero. The use of the shifts \(r,p\), not \(q/p,q/r\), ensures this still works if \(q\) has repeated prime factors.

Reduce from \(p\)-colorability of connected simple graphs with a designated anchor vertex and at least one edge. For fixed \(p>3\), join a clique of size \(p-3\) to a 3-coloring instance. Connectedness for any \(p\ge3\) can be ensured by adjoining an anchor adjacent to one vertex of each original component, since colors within separate components can be permuted independently. Choose the anchor's color \(0\) without loss. Let the first output block be \(C_p^{V\setminus\{0\}}\) and the other \(C_r\). Each edge \(uv\) supplies the source with direction \(+1\) at \(u\), \(-1\) at \(v\) (omit the anchor coordinate), and \(1\) in \(C_r\). Therefore for dual variables \(x,t\) the two components in the queried exponent are \(L=x_u-x_v\) and \(t\). At \(t=0\), all \(L\)'s must be zero, so \(x=0\) by connectedness and the anchored coordinate. At \(x=0\), any \(t\ne0\) fails on every edge. At \(t\ne0\), every edge requires \(x_u\ne x_v\), exactly proper \(p\)-colorability. Again both marginals are uniform and exact independence holds iff there is no valid coloring. The directions have at most three nonzero coordinates. This exhausts composite \(q\).

Finally a supplied product of the marginals is a second presentation of type (1), using independent copies of the same single table with projected directions. Consequently the same reductions also give coNP-hardness of equality, without needing a different scalar table in the comparator.

## 5. Quantitative rigidity for a prime power after removing uniform directions

This part does not need rational tables once \(q\) is a prime power. Under the support promise, exact independence of the original blocks implies \(W=\prod_j \pi_j W\): by (2), the support of a product of its marginals is \(\prod_j\operatorname{Ann}(\pi_jW)\), while the joint support is \(\operatorname{Ann}(W)\). If \(W\) splits in this manner, quotient by it, retain the same designated blocks, and denote by \(\lambda\) the projected joint law with marginals \(\lambda_j\). The original law is uniform on each affine \(W\)-coset, hence exact independence of \(\lambda\) is also sufficient. Total variation between the original law and the product of its marginals is unchanged by this quotient, since both conditional lifts use the same uniform coset kernel.

Write \(K_{ij}\) for the subgroup of the \(i\)-th scalar dual reached by characters of projected block \(j\). These groups are linearly ordered by inclusion within each \(i\), since the scalar dual is cyclic of prime-power order. On each of them the scalar transform is nonzero. Put
\[
D_i(K)=-\mathbb E_{\chi\sim U_K}\log|\widehat\mu_i(\chi)|.
\]
The origin has modulus one and every modulus is at most one, so \(D_i(K)\ge0\). For \(x=(x_j)\) uniform on the projected product of dual groups, the reached scalar character from the joint group is uniform on the largest \(K_{ij}\), since summing independent uniforms on subgroups gives the uniform on their sum. Choose an index \(j_i\) reaching a largest one. It follows that the averaged multiplicative defect is exactly
\[
  \mathcal D=\mathbb E_x\log\frac{|\widehat\lambda(x)|}
                                   {\prod_j|\widehat{\lambda_j}(x_j)|}
             =\sum_i\sum_{j\ne j_i}D_i(K_{ij}). \tag{6}
\]
Zero of \(D_i(K_{ij})\) is equivalent to the \(i\)-th source contribution to block \(j\) being constant: by exact Parseval, the average squared modulus on \(K_{ij}\) is the collision probability of that projected contribution. If the blocks are independent, (6) vanishes, hence all nonowner contributions are constant. Conversely if each \(i\) is nonconstant in at most one block, the disjoint random sources and deterministic shifts make the blocks independent.

To obtain a robust version, keep each original source for its selected largest block and use fresh independent copies for every other block contribution. This couples the joint output to the product of its original marginal laws. In a nonowner position with projected law \(\nu_{ij}\), the mismatch probability is \(1-\sum_u \nu_{ij}(u)^2\). By Parseval and \(-\log r\ge(1-r^2)/2\) for \(0<r\le1\), this is at most \(2D_i(K_{ij})\). Hence
\[
               \|\lambda-\bigotimes_j\lambda_j\|_{\rm TV}
                                \le \min(1,2\mathcal D). \tag{7}
\]
For a Bernoulli with rare value of probability \(\epsilon\) shared by two identical binary blocks, the ratio of TV to \(\mathcal D\) tends to \(2\) as \(\epsilon\to0\): TV is \(2\epsilon(1-\epsilon)\), while \(\mathcal D=-\tfrac12\log(1-2\epsilon)\). This demonstrates the sharp first-order factor. It is an averaged relative spectral bound, not a claim about tests given noisy evaluations.

The ordered subgroup argument is specific to prime powers. For example, on \(C_2\times C_3\) take two independent strictly positive laws whose Fourier values on the two nontrivial axis types are both \(1/5\), and whose common mixed-frequency values are respectively \(1/10\) and \(2/125\). Such positive rational laws follow by Fourier inversion: their densities relative to uniform have the forms \(1+(1/5)A+(1/5)B+cAB\), with \(A\in\{-1,1\}\), \(B\in\{-1,2\}\), and \(c\) the given mixed value. Neither is split across the two factors, while their convolution is split because the mixed value becomes \(1/625=(1/25)^2\). The general algorithm in Section 3 does not require nested subgroups or the absence of such cancellation.

## Prior work and scope

- [Mazur, The Skitovich-Darmois theorem for finite Abelian groups](https://arxiv.org/abs/1106.4134) treats automorphism coefficients in independence characterizations. Section 5 uses a related characteristic-function averaging idea with the nested pullback subgroups for possibly singular cyclic-to-block maps. The results in Sections 3–4 are tests and complexity boundaries for declared forward models, not a claim of priority for the classical independence equation.
- [Clark and Schauz, Functional Degrees and Arithmetic Applications I](https://arxiv.org/abs/2201.02763), with the underlying Aichinger–Moosbauer framework, studies the augmentation-ideal degree bound used in the phase test. The elementary nonsharp nilpotence proof above is included only to make the combined sparse-support and torsion tests self-contained.
- [Schaefer](https://doi.org/10.1145/800133.804350) supplies the positive ONE-IN-THREE SAT hardness; [Garey–Johnson–Stockmeyer](https://doi.org/10.1016/0304-3975(76)90059-1) supplies the graph 3-colorability starting point. Neither is a claim about the scalar-law uniformity gadget itself.
- [Earlier progression-law identity](vector-progression-law-identity.md) uses a different, bit-uniform method over a variable prime for potentially very long progressions. It already removes uniform primal lines. Here scalar data are explicit arbitrary rational tables, \(q\) is fixed, general composite \(q\) and torsion are included, and the tractability boundary proved above is for testing independence or full-law equality, not evaluating a point mass.

The accompanying verifier checks bounded artificial Fourier tables, phase sampling, and hardness reductions, not cryptographic parameters or systems.
