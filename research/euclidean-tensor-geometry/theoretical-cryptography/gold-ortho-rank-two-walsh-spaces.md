# Gold ortho-derivatives on two-dimensional subspaces

For a quadratic almost-perfect-nonlinear (APN) map, an \(n\)-dimensional Walsh-zero space is the row space of a bijective linear projection of its graph. We give a complete classification of the spaces whose projection to the output dual has dimension two for every Gold exponent, in arbitrary dimension. The key is a two-variable factorization forcing the relevant ratios into \(\mathbb F_8\). This completes the two-dimensional part of the compatibility question formulated in Chase–Lisoněk; the question about larger compatible subspaces and the even-dimensional APN permutation problem remain separate.

## 1. Statements

Let \(K=\mathbb F_{2^n}\), \(n\ge2\), \(1\le k<n\), \(\gcd(k,n)=1\), and \(F(x)=x^{2^k+1}\). Use the absolute trace pairing to identify its output dual with \(K\). Its ortho-derivative is
\[
       \pi(0)=0,\qquad \pi(a)=a^{-(2^k+1)}\quad (a\ne0).
\]
For a two-dimensional \(\mathbb F_2\)-subspace \(A\subset K\), the following are equivalent:

* \(\pi\) maps \(A\) bijectively onto a two-dimensional linear subspace;
* \(3\mid n\) and \(A\) is contained in some scalar copy \(a\mathbb F_8\).

Consequently there are no such \(A\) if \(3\nmid n\), and exactly \(2^n-1\) if \(3\mid n\). On each \(a\mathbb F_8\), the restriction of \(\pi\) is linear and injective. More generally these are all the linear restrictions of \(\pi\) on subspaces of dimension at least two: such a subspace is contained in one of the scalar copies.

For any quadratic APN \(F:V\to W\), with \(\dim V=\dim W=n\), each eligible two-dimensional \(A\subset V\) with \(\pi(A)\) a two-dimensional subspace and \(\pi|_A\) bijective contributes **exactly two** Walsh-zero spaces of thickness two, and all such spaces arise uniquely in this way. Here thickness is the dimension of the projection to \(W^*\). So for Gold \(F\) the number of thickness-two spaces is precisely
\[
         t_F(2)=
           \begin{cases}
           2(2^n-1),&3\mid n,\\
           0,&3\nmid n.
           \end{cases}                                          \tag{1}
\]
In particular it is zero in dimensions 8 and 10 for every Gold exponent in this class. This is an exclusion of **one graph-projection thickness**, not an exclusion of arbitrary graph projections, complementary Walsh-zero pairs, or APN permutations in those dimensions.

## 2. Factorization and the three-cycle

Write \(q=2^k\) and \(d=q+1\). A two-plane is \(A=a\langle1,t\rangle_{\mathbb F_2}\) with \(a\ne0\) and \(t\ne0,1\). Its three nonzero images under \(\pi\) sum to zero if and only if
\[
                    1+t^{-d}+(1+t)^{-d}=0.                       \tag{2}
\]
Since each image is nonzero, (2) also forces the three to be distinct, and is exactly the required subspace condition in dimension two, including in even dimension when the global \(\pi\) is not a permutation.

Put \(s=t^q\), and multiply (2) by \(ts(1+t)(1+s)\), which is nonzero. The numerator factors over \(\mathbb F_2\):
\[
\begin{split}
 ts(1+t)(1+s)+(1+t)(1+s)+ts
       &=(ts+t+1)(ts+s+1).
\end{split}                                                       \tag{3}
\]
Thus \(s=g(t)\) or \(s=g^2(t)\), where \(g(t)=1+1/t\) and \(g^2(t)=1/(t+1)\). Both fractional linear maps act on \(K\setminus\{0,1\}\), \(g^3(t)=t\), and \(g\) commutes with Frobenius. If \(t^q=g^j(t)\) for \(j=1\) or 2, iterating gives \(t^{q^3}=t\). Hence \(t\in\mathbb F_{2^{\gcd(3k,n)}}=\mathbb F_{2^{\gcd(3,n)}}\). A solution outside \(\{0,1\}\) requires \(3\mid n\).

Conversely, on \(\mathbb F_8^*\) exponents are modulo 7. If \(3\mid n\), coprimality forces \(k\equiv1\) or \(2\pmod3\). Therefore \(-d\equiv4\) or \(2\pmod7\), respectively. The restriction of \(\pi\) to \(\mathbb F_8\) is a Frobenius map, and scaling the input by \(a\) scales the output by \(a^{-d}\). This proves the classification. More generally if \(\pi\) is linear on a subspace of dimension at least two, fix any nonzero \(a\) therein and apply (3) to each other independent \(b\); all ratios \(b/a\) belong to \(\mathbb F_8\). The converse was just checked.

The scalar copies of \(\mathbb F_8\) meet pairwise only at zero and number \((2^n-1)/7\); each contains seven two-dimensional subspaces. This gives the count. The formula for the Gold ortho-derivative follows directly from
\[
        B_F(a,x)=a x^q+a^q x,\qquad
        a^{-d}B_F(a,x)=(x/a)^q+x/a.
\]
This has trace zero. The kernel of \(x\mapsto B_F(a,x)\) is \(\langle a\rangle\), since the fixed field of \(q\)-Frobenius is \(\mathbb F_2\). The trace-zero hyperplane is therefore its full scaled image and the displayed ortho-derivative is unique.

### Relation to odd-dimensional compatibility

In odd dimension, \(d\) is coprime to \(2^n-1\): a common divisor of \(2^k+1\) and \(2^n-1\) would divide \(2^{2k}-1\) and \(2^n-1\), whose gcd is \(2^{\gcd(2k,n)}-1=1\). Hence \(\pi\) is bijective on \(K\). Chase–Lisoněk call a subspace \(S\) \(k\)-compatible if \(\{s^{-1/d}:s\in S\}\), with zero at zero, is a subspace. Thus \(S\) is compatible in dimension two exactly when \(S=\pi(A)\) for one of the two-planes just classified. The images are again precisely the two-planes inside the scalar copies of \(\mathbb F_8\), because \(\pi\) permutes those copies and restricts linearly on each. In particular, within the odd-dimensional question there are no additional two-dimensional examples beyond their listed subfield-scaled examples, for **all** \(n,k\), not just the range of their exhaustive test.

This does not address larger subspaces whose images are subspaces as *sets* while the restriction of \(\pi\) is not linear.

## 3. Converting eligible two-planes to thickness-two spaces

We supply the derivation to make the count per two-plane and its relation to existing Walsh criteria explicit. Write \(B(u,v)=F(u+v)+F(u)+F(v)+F(0)\). For \(b\in W^*\) let
\[
       L_b=\{u\in V:b(B(u,v))=0\ \forall v\in V\}.
\]
The APN property for a quadratic \(F\) means that \(B(u,\cdot)\) has kernel \(\langle u\rangle\) for \(u\ne0\). Its image is a hyperplane. Thus each \(u\ne0\) belongs to exactly one of the \(L_b\) with \(b\ne0\), namely \(L_{\pi(u)}\). The \(L_b\setminus\{0\}\) are pairwise disjoint.

For \(a\in V^*\), \(b\in W^*\), let \(\mathcal W_F(a,b)=\sum_x(-1)^{a(x)+b(F(x))}\). When \(b\ne0\),
\[
 \mathcal W_F(a,b)\ne0
 \quad\Longleftrightarrow\quad
 a(u)=b(F(u)+F(0))\ \ \forall u\in L_b .                       \tag{4}
\]
Indeed, on squaring the Walsh sum and grouping \(x,y\) by \(u=x+y\), the inner sum in \(x\) vanishes unless \(u\in L_b\); in that case it is \(2^n(-1)^{a(u)+b(F(u)+F(0))}\). On \(L_b\) the exponent is linear, so the squared sum is \(2^n|L_b|\) if it is zero everywhere and zero otherwise. This proves (4).

For an \(n\)-dimensional subspace \(U\subset V^*\oplus W^*\) of thickness two, let \(H=\operatorname{pr}_{W^*}U\) and \(A=(U\cap V^*)^\perp\); both have dimension two. The possibilities for \(U\) with these two spaces fixed are in bijection with bilinear forms \(\Psi:H\times A\to\mathbb F_2\), by
\[
                    U=\{(a,b):b\in H,\ a|_A=\Psi(b,\cdot)\}.     \tag{5}
\]
Nonzero points of (5) with \(b=0\) are automatically Walsh zeros. For a given \(b\ne0\) in \(H\), the affine fiber in (5) entirely consists of zeros if and only if \(\Psi(b,\cdot)\) and the functional in (4) disagree somewhere on \(A\cap L_b\). In fact, agreement on the intersection is exactly the condition for the two functionals to extend consistently to \(A+L_b\) and hence to all of \(V\), allowing a nonzero Walsh coefficient. This is the thickness-two specialization of the projected Walsh-space criterion.

There are three nonzero \(b\)'s in \(H\), and three nonzero \(u\)'s in \(A\). To have every required disagreement, each \(A\cap L_b\) must contain a nonzero vector. By disjointness it must contain exactly one, and these vectors are all different. This is precisely \(H=\pi(A)\) bijective. Choose bases \(u_1,u_2\) of \(A\) and \(b_i=\pi(u_i)\) of \(H\), so that \(\pi(u_1+u_2)=b_1+b_2\). The three disagreements impose
\[
        \Psi(b,u)=1+b(F(u)+F(0))
          \quad\text{for }(b,u)=(b_1,u_1),(b_2,u_2),(b_1+b_2,u_1+u_2).
\]
These are three independent affine equations on the four entries of a bilinear form: the first two fix the diagonal entries, and the third fixes the sum of both off-diagonal entries. Exactly two choices remain. Distinct forms, or distinct \(A,H\), give distinct \(U\). This proves the claimed conversion and (1).

The same derivation shows that for every quadratic APN map the number \(t_F(2)\) is one third of the number of ordered pairs \(a,b\) of nonzero distinct directions with \(\pi(a)+\pi(b)=\pi(a+b)\): each two-plane contributes six ordered pairs and two spaces. This gives a count using just the ortho-derivative table, rather than enumerating \(n\)-dimensional subspaces among all Walsh zeros.

## Related work and verification

* [Chase and Lisoněk, *Construction of APN permutations via Walsh zero spaces*](https://doi.org/10.1007/s12095-022-00580-9), [arXiv version, §3](https://arxiv.org/abs/2110.15582): the constructions inside scaled \(\mathbb F_8\) in odd dimension are already in Corollary 3.6, and the odd-dimensional two-plane exclusion was checked computationally for \(n\le17\). Their Problem 3.7 asks a broader all-dimensions-of-subspace question. The factorization (3) proves the two-plane necessity for arbitrary \(n,k\) and also gives the even-dimensional input-side classification.
* [Canteaut et al., *Invariants for EA- and CCZ-equivalence of APN and AB functions*](https://doi.org/10.1007/s12095-021-00541-8): the thickness invariant and the ortho-derivative setting. [*Testing CCZ-equivalence to permutations via projections of Walsh zero spaces*, Theorem 8](https://arxiv.org/html/2611.10269v1) gives the general projection/splitting criterion. Section 3 above isolates the two-dimensional consequence and counts its fibers; the general criterion is not claimed as new.
* The companion checker verifies (3) in the binary polynomial ring, compares direct finite-field values with the subfield condition for all coprime exponents in a range of dimensions, and separately enumerates Walsh zeros and the two-plane fibers for small supplied quadratic APN maps. None of the finite checks is needed for the all-dimension proof.
