# A bounded radix interface for declared mixed-characteristic forward weights

The digitwise Pascal decomposition in characteristic \(p\) does not survive unchanged at modulus \(p^e\). Nevertheless, for a specified power fiber over a lifted squarefree factor, the losses of the forward and inverse radix changes share the *same* \(p\)-adic budget. This bounds the state space of an exact forward calculation by the lifted reduced degree and \(e\), not by the multiplicities of the factors.

## 1. Input, interface bound, and result

Let \(R_0=\mathbb Z/p^e\mathbb Z\), with \(p\) prime and \(e\ge1\), and suppose the declared modulus has the form
\[
   g(X)=\prod_{\alpha=1}^m f_\alpha(X)^{r_\alpha},
   \qquad r_\alpha\ge1 .
\]
The monic nonconstant \(f_\alpha\) and exponents are supplied. Their reductions modulo \(p\) are squarefree and pairwise coprime. The factors need not be irreducible. Write \(d_\alpha=\deg f_\alpha\) and \(d=\sum_\alpha d_\alpha\).

Given independent coefficients with arbitrary explicit rational probability tables on \(R_0\), form \(Z(X)=\sum_{i=0}^{n-1} Z_i X^i\), and supply a particular \(c\in R_0[X]/(g)\). The task considered here is only the exact probability of this declared remainder. It also applies to a known power-basis product law in any declared polynomial ring whose given query divisor is \(g\) of the specified form.

Pad by deterministic zero coefficients to the smallest \(p\)-power \(N\) at least \(\max(n,\deg g,1)\). In a radix tree, a node corresponds to a residue class \(j\bmod P\) of the indices, where \(P=p^\ell\) divides \(N\). For index set \(I\), write \(V_I\) for the \(R_0\)-span of \(X^i\bmod g\) for \(i\in I\); this algebraic span ignores whether a supplied weight is zero.

**Theorem.**
1. At every radix-tree edge with node \(I=\{i:i\equiv j\bmod P\}\),
   \[
                           |V_I\cap V_{\bar I}|\le p^{d e^2}. \tag{1}
   \]
   A list of this size containing the intersection in explicit quotient coordinates can be generated deterministically in \(p^{de^2}\operatorname{poly}(N,\deg g,\log(p^e))\) arithmetic and bit work, apart from the further polynomial cost of the explicit factor data.
2. The declared probability \(\Pr[Z\bmod g=c]\) is exactly computable in
   \[
                     p^{p d e^2}\operatorname{poly}(\text{input bit length},N,\deg g,\log(p^e)).
                     \tag{2}
   \]
   For fixed \(p,e\) this is polynomial when \(d=O(\log(n+\deg g+1))\). Multiplicities may grow arbitrarily. The query output is a probability, not a choice of a representative with any desired property.
3. The literal lifted power condition cannot be replaced just by a small radical degree modulo \(p\) in the interface conclusion. At \(p=e=2\), for \(g=X^r+2\) with odd \(r\ge3\) and \(N\ge2r\), the even/odd index cut has intersection cardinality exactly \(2^r\), although the reduced radical degree is one. This is a failure of the given radix tree, not a general computational hardness statement.

No secret, decoding goal, or concrete cryptographic system is part of this result.

## 2. Reduce each supplied power to an exact centered nilpotent quotient

For a supplied factor \(f\) of degree \(d_0\), let \(S=R_0[U]/(f(U))\) and \(a=U\bmod f\). All coordinates in \(S\) can be represented on the \(R_0\)-basis \(1,a,\ldots,a^{d_0-1}\). The reduction-squarefree assumption implies \(f'(a)\) is a unit: it is invertible in \(S/pS\), and any inverse there lifts across the nilpotent ideal \(pS\).

There is an explicit \(R_0\)-algebra isomorphism
\[
              R_0[X]/(f^r)\ \longrightarrow\ S[T]/(T^r),
                        \qquad X\longmapsto a+T. \tag{3}
\]
Indeed \(f(a+T)\) is \(T\) times a unit with constant term \(f'(a)\). On the input basis \(X^j f(X)^b\), \(0\le j<d_0,0\le b<r\), the output has first \(T\)-degree \(b\) with block of coefficients \(a^j f'(a)^b\). For fixed \(b\) these coefficients give an \(R_0\)-basis of \(S\). This is a block triangular invertible matrix, proving (3) and giving a polynomial-time conversion without any root finding or irreducible factorization. Coprimeness modulo \(p\) makes the lifted powers comaximal over \(R_0[X]\) as well, by lifting a Bézout relation across the nilpotent ideal. Thus the declared quotient is the direct product of the copies in (3). This decomposition is used to bound the state space, not to assume independence of CRT outputs.

In proving an upper bound for the \(\alpha\)-component of an interface, enlarge each projected \(R_0\)-span to an \(S\)-span. The true intersection projects into the corresponding enlarged intersection. Later we will test membership in the true \(R_0\)-spans in the original combined quotient.

## 3. Two changes of basis share one valuation budget

Fix a component \(S[T]/(T^r)\) and a radix level \(P=p^\ell\). Abbreviate \(X=a+T\) in this section, and put
\[
                Y=X^P-a^P=T^P+pL(T),\qquad \deg L<P.
\]
This identity follows by the Frobenius identity modulo \(p\); choose any coefficientwise divisions by \(p\) in the difference. It is valid also when \(a\) is not a unit. When \(P=1\), take \(L=0\).

The columns of the \(j\)-th residue class, \(X^{j+bP}\) for \(0\le b<N/P\), span exactly the same \(S\)-module as \(X^jY^b\) over this range: the scalar translation \(X^P=Y+a^P\) gives an invertible triangular change in \(b\). The ambient quotient has the basis
\[
               E_{j,b}=X^jY^b,\qquad 0\le j<P,\quad Pb+j<r. \tag{4}
\]
Each basis element is monic in \(T\) of its indicated degree, giving unit triangularity. Write \(k=\lfloor r/P\rfloor\). Thus the blocks of (4) with \(b<k\) are full and indexed by all residues; block \(k\) can be partial or absent.

For a generator \(X^jY^b\) with \(b\ge k\) that may require reduction modulo \(T^r\), two facts hold:
- Its quotient value is divisible by \(p^{b-k}\), and it vanishes for \(b\ge k+e\).
- In the basis (4), every coefficient in block \(b'\) is divisible by \(p^{\max(0,b-b')}\).

To verify them, expand \(Y^b=(T^P+pL(T))^b\). A term using \(h\) lower copies \(pL(T)\) is divisible by \(p^h\); after multiplying by \(X^j\) its \(T\)-degree is at least \(P(b-h)\). To survive reducing modulo \(T^r\) it therefore needs \(h\ge b-k\). This proves the first fact. To reexpress a surviving monomial \(p^h T^{Pq+v}\), \(0\le v<P\), in (4), use \(T^{Pq+v}=(Y-pL)^q T^v\). Here \(q\ge b-h\); a term using \(t\) copies of \(-pL\) has a factor \(p^{h+t}Y^{q-t}\). Expand the remaining factor \(T^v L(T)^t\) by repeated monic division by \(Y\) and change its degree-\(<P\) remainders from \(T^j\) to \(X^j\) triangularly. This only adds nonnegative powers of \(Y\); thus every resulting block obeys \(b'\ge q-t\ge b-h-t\). Degree never increases in this triangular conversion, so the representation uses (4). The divisibility \(p^{h+t}\), which retains both valuation costs, implies the second fact. Terms with \(h+t\ge e\) are zero. Counting the two basis changes separately would miss this common bound.

## 4. Size of the true overlap

At residue \(j\), write its enlarged span as \(L_j+H_j\). Here \(L_j\) is the span of its full basis elements \(E_{j,b}\) for \(b<k\), and \(H_j\) is the span of the remaining supplied generators \(X^jY^{k+t}\). Only \(0\le t<e\) can contribute to \(H_j\), and the \(t\)-th generator is divisible by \(p^t\). Thus \(H_j\) can be enumerated using at most
\[
                        p^{d_0 e(e+1)/2}
\]
coefficient choices: multiplication of a \(p^t\)-divisible vector only depends on its coefficient modulo \(p^{e-t}S\). Truncate this list if \(k+t\) is past the available range \(N/P\).

If \(z\) lies in the intersection of the enlarged \(j\)-span and its complement, write \(z=\ell+u\) with \(\ell\in L_j,u\in H_j\). In any full block \(b<k\) the \(j\)-residue coordinate of \(z\) coming from the complement can only arise from high generators, since other full coordinates of (4) are different basis vectors. By Section 3 it is divisible by \(p^{k-b}\). The coordinate of \(u\) is divisible by the same power. Therefore
\[
   \ell\in D_j:=\sum_{1\le t\le\min(k,e-1)} p^t S\,E_{j,k-t},
   \qquad z\in D_j+H_j . \tag{5}
\]
In (5) even the formerly unrestricted low coordinates acquire a valuation condition. The number of elements in \(D_j\) is at most \(p^{d_0 e(e-1)/2}\) because \(S\) is free of rank \(d_0\) over \(R_0\). The sum of these two triangular exponents is \(d_0 e^2\).

For the original quotient, generate (5) in each component of (3), take their Cartesian product, convert back to quotient coordinates, deduplicate, and retain only the elements actually in both \(R_0\)-spans. Its size before filtering is at most \(p^{de^2}\). Membership in a given \(R_0\)-module generated by columns in known coordinates is decidable by ordinary rational-integer-ring elimination: choose a pivot of minimum \(p\)-valuation, normalize its unit factor, clear the row and column by divisible coefficients, and recurse. This gives diagonal divisibility tests in polynomial bit time. It is exact even when there are torsion pivots; extending to \(S\) merely overcounts candidates and does not change the final membership test. This proves (1).

## 5. Exact positive computation using the interface

Read \(c\) as its completely known polynomial of degree below \(\deg g\), pad this representative with zeros independently of the input weights, and let \(c_I\) denote the sum of its terms with indices in \(I\), reduced modulo \(g\). The feasible partial labels at node \(I\) are
\[
         \mathcal C_I=V_I\cap(c-V_{\bar I})
                      =c_I+(V_I\cap V_{\bar I}). \tag{6}
\]
The translation \(c_I\) is just a part of the supplied polynomial, not an inference about any random coefficient. It remains valid if a particular padding location is deterministic zero in the input, since the algebraic span can safely contain more values than the input supports.

For each node store the total product weight of its draws for each label in (6). At a leaf sum only over its supplied scalar weight table. At an internal node sum products of child entries whose labels add to the parent label. A contribution to a feasible parent label \(w\) cannot be missed by retaining only feasible labels in each child: for a child sum \(w_i\), \(c-w_i\) equals \(c-w\) plus the other child sums, and those terms are supported on the complement of that child. Thus \(w_i\in\mathcal C_{I_i}\). The root keeps just \(c\). This is the standard sum-product calculation on a tree, with the small actual state lists proved above.

There are \(O(N)\) nodes with at most \(p\) children and at most \(p^{de^2}\) states per edge. Iterating child tuples yields (2). An exact common denominator for each entry can be taken as the product of the denominators on its independent leaves. Because the weights are nonnegative probabilities, each numerator is bounded by this denominator. Hence these exact calculations have polynomial bit lengths outside the displayed state factor.

## 6. Why a small reduced radical alone is insufficient for this tree

Let \(p=e=2\), \(g=X^r+2\) with odd \(r\ge3\), and take padding length \(N\ge2r\). For \(0\le j<r\) one has \(X^{r+j}=-2X^j\). The two powers \(X^j\) and \(X^{r+j}\) belong to different residue classes modulo 2. Consequently \(2X^j\) belongs to both spans, and the whole \(2R_0[X]/(g)\) module is in their intersection. Reducing modulo 2, their images have disjoint even/odd low-coordinate supports in \(\mathbb F_2[X]/(X^r)\), so any intersection element reduces to zero. It follows that the intersection is exactly this subgroup of size \(2^r\). Indeed its reduced radical would force any declared lifted-power representation to have one linear factor \(X-a\); the vanished \(X^{r-1}\) coefficient would give \(ra=0\bmod4\), hence \(a=0\), contradicting the constant term. A promise about the radical of its reduction is not a replacement for the assumption of the theorem.

## Prior and scope

- Forney, [Codes on Graphs: Normal Realizations](https://doi.org/10.1109/18.910573), gives the canonical state-space and sum-product viewpoint for finite group codes; Kashyap, [On Minimal Tree Realizations of Linear Codes](https://arxiv.org/abs/0711.1383), gives the linear tree state precedent. Equation (6) and exact tree sum-product are not claimed as new. The contribution is the explicit \(p\)-adically graded state bound in (1) on the prescribed radix tree and its lifting to the declared polynomial powers.
- The [earlier finite-field repeated-root result](repeated-root-forward-compression.md) handles arbitrary query polynomials via reduction to a padded repeated-root envelope in characteristic \(p\). Here the additive valuation costs across two monic changes of basis are essential, and the example shows why the same radical-only statement is not inferred in mixed characteristic.
- [Support periods of polynomials and support-primitive decomposition of constacyclic codes over Galois rings](https://arxiv.org/abs/2610.29284) treats direct interleaving and support-period structure. A bounded shared interface is not a claim of an interleaving into independent coordinate blocks. The present result counts arbitrary supplied positive product weights on an affine fiber, with explicit multiplicity and ring-bit dependence, rather than classifying constacyclic ideals.

**Replay:** `verify-mixed-characteristic-radix-width.py` verifies the graded basis, cut and exact counting identities on bounded artificial coefficient data. It is not a decoder or an implementation intended for real systems.
