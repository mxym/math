# Invariant factors of binary-composed modular linear systems

This note computes the complete finite solution group of an exponentially large but explicitly block-composed system of linear congruences. The output consists of invariant factors with multiplicities in binary. The modulus \(N\) is an ordinary binary integer; its factorization is not an input. The statement concerns the supplied linear system, not arbitrary succinct matrices or a method for recovering components of \(N\).

## 1. Model and theorem

Let \(N\ge2\) and \(R=\mathbb Z/N\mathbb Z\). A block has a finite \(R\)-module \(V\) of solutions and a boundary map \(F:V\to R^b\). The input describes blocks by a finite directed acyclic graph, with nodes of the following two kinds.

* A leaf specifies a homogeneous system of linear congruences on an explicitly dimensioned free module \(R^d\), and a linear map to \(R^b\) giving its boundary. Its module \(V\) is the solution group of the system.
* A binary node specifies two earlier children \((V_1,F_1),(V_2,F_2)\). With \(y=(F_1(v_1),F_2(v_2))\), it imposes \(Cy=0\) and puts the new boundary equal to \(Dy\), where \(C,D\) are given matrices over \(R\). Its module is the subgroup of \(V_1\oplus V_2\) defined by these equations. The two child occurrences have independent variables, including when the two references identify the same graph node.

Additional root boundary conditions are treated in the same way, using a trivial second child. Matrices and widths at each individual node are given explicitly; the sharing concerns repeated child blocks. Let \(w\) bound every boundary size, and let \(d_{\max}\) bound the number of coordinates in any leaf.

**Theorem.** The full invariant-factor list of the root solution group, with trivial factors omitted and repeated equal factors encoded by their binary multiplicities, is computable by deterministic bit operations polynomial in the input bit length, \(w\), \(d_{\max}\), and \(\log N\). There are at most \(\lfloor\log_2 N\rfloor\) distinct nontrivial invariant factors. Each block can be represented, compatibly with its boundary map, as
\[
V \simeq V_{\mathrm{off}}\oplus V_{\mathrm{on}},\qquad
F=(0,F_{\mathrm{on}}),
\]
where \(V_{\mathrm{off}}\) is encoded by its compact invariant-factor list, and \(V_{\mathrm{on}}\) is encoded by at most \(b\lfloor\log_2 N\rfloor\) cyclic generators with their orders and explicit boundary images. The returned root list classifies the solution group; it does not list all the variables or all the embedded generators of the expanded system.

## 2. Compressing the boundary, without assuming a splitting of its kernel

Suppose first that an explicitly sized \(V\) is given by its invariant-factor generators. Each cyclic order \(s\) divides \(N\), and the distinct nontrivial orders occur in a strict divisibility chain. Thus there are at most \(\lfloor\log_2 N\rfloor\) of them. For one order \(s\) of multiplicity \(a\), the restriction of \(F\) to \((\mathbb Z/s\mathbb Z)^a\) has all its column images in
\[
R^b[s]=(N/s)R^b\simeq(\mathbb Z/s\mathbb Z)^b.
\]
Choose integer representatives of the columns divisible by \(N/s\), and divide them by \(N/s\) to get a \(b\times a\) integer matrix \(T\). Its rational row rank \(r\) is at most \(b\). Select an independent row basis of \(T\) and apply column Hermite reduction to that full-row-rank matrix. It has a unimodular column basis change making the final \(a-r\) columns zero in those rows and therefore in every row of \(T\). For \(r=0\) it is already zero. The same change is an automorphism of \((\mathbb Z/s\mathbb Z)^a\). It leaves at most \(b\) cyclic generators whose images have to be tracked. Columns that also become zero modulo \(s\) may be put in the off part too. We do not change the basis of the target \(R^b\).

Perform this operation separately for each order \(s\). The inactive cyclic factors are actual direct summands of \(V\) mapped to zero. This does **not** assert that \(\ker F\) itself splits off. For instance the map \(C_{p^2}\to \mathbb Z/p^2\mathbb Z\) given by multiplication by \(p\) has kernel and image of order \(p\), but \(C_{p^2}\) is not their direct product.

## 3. The explicit kernel at a node has small dimension

Suppose the two children have the representations from §2. The node's conditions and new boundary are independent of their off parts. Thus the new group is the direct sum of the two old off parts and a subgroup
\[
K=\ker(J:W\longrightarrow R^c),\qquad
W=V_{1,\mathrm{on}}\oplus V_{2,\mathrm{on}},
\]
with new boundary induced by \(D\) on \(W\). Here \(J\) is the map on \(W\) obtained by composing the known boundary columns with \(C\). The group \(W\) has at most \(2w\lfloor\log_2 N\rfloor\) cyclic generators. A leaf is the same calculation with \(W=R^d\).

For completeness, let \(W=\mathbb Z^h/Q\mathbb Z^h\) where \(Q=\operatorname{diag}(s_1,\ldots,s_h)\) and all \(s_i\mid N\). Use an integer representative of \(J\). The lattice
\[
L=\{z\in\mathbb Z^h:Jz\equiv0\pmod N\}
\]
contains \(Q\mathbb Z^h\), since \(J\) is defined on \(W\). It has an exact basis readily described by Hermite reduction. Let \(H\) be a column Hermite basis for the full-rank lattice generated by the columns of \([J^{\mathsf T}\mid NI_h]\). Then \(Jz\equiv0\pmod N\) for integer \(z\) exactly when \(H^{\mathsf T}z\in N\mathbb Z^h\). As \(NI_h\mathbb Z^h\subset H\mathbb Z^h\), the matrix \(B=NH^{-\mathsf T}\) has integer entries, so this criterion gives \(L=B\mathbb Z^h\). In particular
\[
K=L/Q\mathbb Z^h \simeq \mathbb Z^h/(B^{-1}Q)\mathbb Z^h.
\]
Here \(B^{-1}Q\) is integer and nonsingular. If \(U(B^{-1}Q)W'=\operatorname{diag}(e_i)\) is an integer Smith reduction, a Smith generator in original congruence coordinates is the corresponding column of \(BU^{-1}\). Applying the new boundary matrix to those columns, then reducing modulo \(N\), tracks the boundary of \(K\). If \(h=0\) the calculation is vacuous. Finally apply §2 to \(K\) and append its discarded direct factors to the off parts. All these matrix operations are applied to explicitly small matrices. Standard polynomial-bit integer Hermite and Smith reductions with multipliers suffice; the column Hermite reduction in §2 only requires the full-row-rank rectangular case.

## 4. Merging long invariant-factor chains without expanding them

It remains to combine the off groups canonically. Write the two lists in descending divisibility order as \(a_1,\ldots,a_u\) and \(b_1,\ldots,b_v\), and formally set \(a_0=b_0=N\). The \(k\)-th factor in the descending merged list, including any trailing trivial entries, is
\[
c_k=\operatorname{lcm}_{\substack{0\le i\le u,\ 0\le j\le v\\i+j=k}}\gcd(a_i,b_j),\qquad 1\le k\le u+v.
\]
Indeed, for each prime the valuation of the right-hand side is the maximum of the minima of the \(i\)-th and \(j\)-th valuations in the two lists, where index zero places no restriction. At any valuation threshold, a pair \(i+j=k\) meets the threshold exactly when the two lists between them have at least \(k\) entries meeting it. This is the \(k\)-th largest valuation in the union. Matching these primes' valuations in descending order is exactly the invariant-factor decomposition. The proof uses prime valuations; the computation of \(c_k\) uses only gcd and lcm.

For the compact computation, a run of equal factors in the first list has a binary index interval \([i_0,i_1]\); a run in the second has \([j_0,j_1]\). This pair contributes the same gcd to every \(k\) in \([i_0+j_0,i_1+j_1]\), and to none outside. Every integer in that interval is a sum of two allowed indices. The same rule covers the singleton sentinel intervals \([0,0]\). The lcm is constant between interval start and end-plus-one events. There are only \(O((1+\log N)^2)\) events, so one can sort them, evaluate the lcm on each intervening interval, combine adjacent identical factors, and drop trailing factors \(1\). No index interval is expanded. Small off lists from §3 can be combined by the same operation.

Each resulting order divides \(N\), so all orders retain \(O(\log N)\) bits. All explicit boundary coefficients are reduced modulo \(N\) before the next operation. With \(s\) nodes, the expanded graph has at most \(2^{s+1}\) occurrences, and the number of cyclic generators of any solution group is at most \(d_{\max}2^{s+1}\). For the last fact one may use that a subgroup of \(R^m\) has at most \(m\) invariant-factor generators, by lifting to a full-rank integer lattice and taking its quotient by \(N\mathbb Z^m\). Hence run multiplicities have \(O(s+\log(2+d_{\max}))\) bits. Processing each node just once yields the asserted polynomial bound, even for definitions that reuse a child twice. The same canonical merge at the root accounts for any remaining on part.

## 5. Examples and the active-width limitation

A cyclic scalar recurrence
\[
\sum_{j=0}^{h} a_{i,j} x_{i+j}=0\pmod N,\qquad i\bmod m
\]
is included whenever the sequence of its coefficient rows has the specified block-composition description. A leaf has \(h+1\) coordinates, with \(h\) overlap coordinates at each end. Concatenation identifies the overlaps, and the final condition joins the ends. The same construction works when \(m<h\): the terminal overlaps impose \(x_{m+j}=x_j\) for \(0\le j<h\), i.e. precisely the repeated coordinates of that cyclic window. A fixed coefficient row repeated \(m\) times has such a description of size \(O(1+\log m)\) by binary doubling. In particular one may take \(m=N\) and fix all coefficients in advance. No leading coefficient has to be a unit. As a simple nonunit check, \(a(x_{i+1}-x_i)=0\) on an \(m\)-cycle gives \(C_N\oplus C_{\gcd(a,N)}^{m-1}\): all coordinates share one residue modulo \(N/\gcd(a,N)\), and the first coordinate and the remaining differences in the kernel of multiplication by \(a\) are otherwise free.

The logarithmic dimension in §2 cannot in general be replaced by a constant for the stated representation, even at \(b=1\). For fixed \(p\), take \(N=p^{2r-1}\) and \(V=\bigoplus_{j=1}^{r}C_{p^{2j-1}}\). In the dual \(\operatorname{Hom}(V,\mathbb Z/N\mathbb Z)\), whose \(j\)-th coordinate has order \(p^{2j-1}\), let the boundary map correspond to the element \(x\) with \(j\)-th coordinate \(p^{j-1}\) times a generator. For \(0\le t<r\), the nonzero coordinates of \(p^t x\) are those indexed by \(j\ge t+1\). Its height, the largest \(h\) with \(p^t x\in p^h V^\vee\), is \(\min_{j\ge t+1}(t+j-1)=2t\). In any cyclic coordinates a nonzero coordinate of original valuation \(v\) contributes \(t+v\) to the minimum for as long as it survives. The \(r\) different values of \(\operatorname{height}(p^t x)-t\) therefore require at least \(r\) nonzero cyclic coordinates in every cyclic decomposition of the dual. If a direct summand of \(V\) is mapped to zero by the boundary, the dual element has zero components on that summand's dual. Thus at least \(r=\Omega(\log N)\) cyclic summands must stay on. This is a restriction on retaining the whole boundary map in cyclic direct-factor coordinates, not a lower bound for other data structures or general computational models.

## Antecedents and checks

- [Forney and Gluesing-Luerssen, *Codes on Graphs: Observability, Controllability and Local Reducibility*](https://arxiv.org/abs/1203.3115), and [*Codes on Graphs: Fundamentals*](https://arxiv.org/abs/1306.6264), treat linear and group realizations on graphs, fragments, and their boundary behavior. The gluing of finite group behaviors is standard. The additional claim here is polynomial-bit evaluation of the canonical invariant-factor profile of a binary-composed system, retaining nontrivial boundary extensions rather than only behavior or fiber size.
- [Kannan and Bachem, *Polynomial Algorithms for Computing the Smith and Hermite Normal Forms of an Integer Matrix*](https://doi.org/10.1137/0208040) supply the small-dimensional integer operations and their bit bounds. [Dutta and Prasad, *Degenerations and orbits in finite abelian groups*](https://arxiv.org/abs/1005.5222), §§3–5, give the classical orbit framework behind marked-coordinate elimination and the one-boundary obstruction. The argument in §5 uses a height sequence directly.
- Internal checks compared 900 small cyclic-system tests (886 distinct systems) with 3,200 direct-enumeration counts of elements killed by a specified scalar; 105 cyclic examples of length \(2^{96}\) matched the closed form in §5. A separate 4,000-pair test of the run-length merge compared 36,055 prime-power valuation thresholds. These checks are separate from the proof. This note has not been externally refereed.
