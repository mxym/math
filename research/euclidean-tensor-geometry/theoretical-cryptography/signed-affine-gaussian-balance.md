# Exact Gaussian balance via signed affine weight enumerators

**Setting.** All lattices, maps and centers below are supplied, not inferred. The questions concern equality of forward laws, not sampling, decoding, an unknown parameter, or the security of a scheme.

**Results.** For a binary Construction-A lattice with the Euclidean metric, a specified binary (hence integral) center, and a specified quotient of order two, deciding whether the two Gaussian masses are equal **at every width** is \(\mathrm C_{=}\mathrm P\)-complete under deterministic polynomial-time many-one reductions. For **each fixed nome** \(0<q<1\), the one-width decision is also complete; if the nome is algebraic, the two languages coincide. Hardness holds even when the displayed generator has uniformly bounded row and column weight; on the hard instances a nonzero imbalance has the same strict sign at every width. In contrast, a supplied width-\(w\) tree decomposition of the generator's incidence graph gives an exact \(2^{O(w)}\operatorname{poly}(\text{input size})\)-bit-time method.

The same mechanism proves \(\mathrm C_{=}\mathrm P\)-completeness of equality of the entire ordinary weight enumerators of two binary linear codes, even when the codes have a supplied common codimension-one subcode. For the point-evaluation problem at any fixed complex \(\alpha\), the classification is P for \(\alpha=0\) or \(\alpha^4=1\), and \(\mathrm C_{=}\mathrm P\)-complete otherwise. These are equalities with yes-instance polarity: in particular they are coNP-hard; NP-hardness of the equality problems is not asserted.

## 1. A finite polynomial behind the Gaussian

Let \(A:\mathbb F_2^k\to\mathbb F_2^N\) be injective, \(c\in\mathbb F_2^N\), and \(\ell:\mathbb F_2^k\to\mathbb F_2\) be a specified nonzero linear functional. Put
\[
 \Lambda=\{x\in\mathbb Z^N:x\bmod2\in\operatorname{im}A\},\qquad
 \phi(x)=\ell(A^{-1}(x\bmod2)).
\]
The inverse is only the inverse on \(\operatorname{im}A\). Thus \(\ker\phi\) has index two. Use the \(0,1\) lift of \(c\) as center and assign weight \(q^{\|x-c\|_2^2}\). Write
\[
 E(q)=\sum_{j\in\mathbb Z}q^{(2j)^2},\qquad
 O(q)=\sum_{j\in\mathbb Z}q^{(2j+1)^2},\qquad
 R(q)=O(q)/E(q).
\]
For a fixed residue \(A v\), coordinate separation gives its total unnormalised mass as \(E(q)^N R(q)^{\mathrm{wt}(A v+c)}\) (all bit arithmetic inside the weight is in \(\mathbb F_2\)). Therefore
\[
 \operatorname{mass}(\phi=0)-\operatorname{mass}(\phi=1)
 =E(q)^N P(R(q)),\qquad
 P(Y)=\sum_{v\in\mathbb F_2^k}(-1)^{\ell(v)}Y^{\mathrm{wt}(A v+c)}.       \tag{1}
\]
The same sign is obtained after dividing by normalizing mass. For every \(0<q<1\), \(0<R(q)<1\): \(E(q)-O(q)=\vartheta_4(q)>0\) by the Jacobi product. Since \(R(q)\to0\) as \(q\downarrow0\) but is strictly positive on the open interval, it has infinitely many values. Hence equality at all widths is equivalent to \(P=0\).

There is no accidental root at an algebraic \(0<q<1\). In the convention \(Q=e^{\pi i\tau}\) for Jacobi constants, take \(Q=q^4\); then \(E(q)=\vartheta_3(Q)\), \(O(q)=\vartheta_2(Q)\). The modular lambda function has \(\lambda(\tau)=R(q)^4\) and
\[
  j(\tau)=256\,\frac{(1-\lambda(\tau)+\lambda(\tau)^2)^3}
                      {\lambda(\tau)^2(1-\lambda(\tau))^2}.
\]
The modular nome for \(j\) here is \(e^{2\pi i\tau}=q^8\). The Mahler–Manin theorem says \(j(\tau)\) is transcendental when this nome is algebraic of modulus strictly between zero and one. Since \(0<R(q)<1\), the denominator is nonzero. It follows that \(R(q)\) is transcendental, so (1) vanishes precisely when the integer polynomial \(P\) vanishes identically. The equivalence with all-width equality can fail at a transcendental \(q\). For example the five-bit word \((1+x_2,x_1+x_2,x_1,1+x_2,x_1+x_2)\) with label \(x_1\) has \(P(Y)=-Y+2Y^2-Y^5\). It changes sign from \(Y=1/2\) to \(Y=3/4\). Indeed \(R(q)\to1\) as \(q\uparrow1\), because \((1-R(q))/(1+R(q))=\vartheta_4(q)/\vartheta_3(q)\le ((1-q)/(1+q))^2\) by the Jacobi products. Continuity and \(R(0+)=0\) give a \(q\) at an interior root of this nonzero \(P\); it cannot be algebraic by the preceding argument.

## 2. Signed local compilation

Let \(\chi_a(u)=(-1)^{a\cdot u}\). For a predicate \(f:\mathbb F_2^r\to\{0,1\}\), \(0\le r\le5\), integer Walsh inversion writes
\[
 32 f(u)=\sum_{a\in\mathbb F_2^r} b_a\chi_a(u),\qquad
 b_a=2^{5-r}\sum_{v\in\mathbb F_2^r} f(v)\chi_a(v).
\]
For each nonzero \(a\), \(2|b_a|\) copies of the bit \(1+a\cdot u\) if \(b_a>0\), or \(a\cdot u\) if \(b_a<0\), have combined weight \(|b_a|+b_a\chi_a(u)\). The concatenation has weight \(B_f+32f(u)\), where \(B_f=\sum_{a\ne0}|b_a|-b_0\). If this constant is negative, append \(-B_f\) constant-one bits and replace it by zero. This realizes the function as an exact unweighted affine Hamming cost with a fixed number of coordinates per truth table, allowing repeated coordinates.

Given any specified predicates \(D_j(x)\in\{0,1\}\) of arity at most four, attach one private bit \(t_j\) to each, and compile \(f_j(x,t_j)=t_jD_j(x)\) by the rule above. Then
\[
 \sum_{t_j}(-1)^{t_j}Y^{B_j+32t_jD_j(x)}
       =Y^{B_j}(1-Y^{32})\,D_j(x).                                  \tag{2}
\]
This is a polynomial identity, not just an evaluation or comparison of a single coefficient. For injectivity, append a pair \((v_i,1+v_i)\) for every input bit \(v_i\), including marker bits. The pair contributes a fixed one to Hamming weight, and the first member reveals the input bit in the affine word, so the linear part has full column rank. For any extra sign \((-1)^{b\cdot x}\), use \(\ell(v)=b\cdot x+\sum_j t_j\). Multiplication of (2) for fixed \(x\), followed by summation over \(x\), proves
\[
 P(Y)=Y^B(1-Y^{32})^m
       \sum_x(-1)^{b\cdot x}\prod_{j=1}^m D_j(x),                   \tag{3}
\]
where \(m\) is the number of compiled predicates and \(B\) includes the injectivity-pair weights. The overhead is linear in the number of predicates and variables when encoded by scope lists, and hence polynomial also for explicit dense matrices. In (2) cancellation removes violations even though every coefficient of the underlying *unsigned* mass arises from positive weights.

## 3. Exact counting completeness, including sparse instances

Use Equality-#3SAT as the source: the yes case is equality of the two counts. This is \(\mathrm C_{=}\mathrm P\)-complete. Indeed \(\mathrm C_{=}\mathrm P\) is the zero test for the difference of two #P functions; each computation can be encoded as a Boolean verification circuit on its guessed bits and then as a 3-CNF with uniquely determined gate variables (gate biconditionals and the final output unit). Thus the mapping is parsimonious for each count individually. There is always a fixed polynomial-length witness representation; if a machine halts without using some guesses, require its unused guess suffix to be zero. Reserve a common set of \(n\) formula variables by renaming and padding the shorter variable list with variables forced to zero. Counts are then over that common \(n\), with their original values. Clauses of width one or two are allowed.

For \((F_0,F_1)\), use a selector \(s\). For each clause \(C\) of \(F_b\), the predicate is \(D_{b,C}(x,s)=[s\ne b]\ \lor\ C(x)\). It involves at most four variables. Use additional sign \((-1)^s\); the sum in (3) is exactly
\[
 \#F_0-\#F_1 .
\]
No equal clause count is required because the inactive predicate equals one. The output character is nonzero since its coefficient on \(s\) is one. Equation (3) proves hardness: \(Y^B(1-Y^{32})^m>0\) at every \(0<Y<1\). In particular the same reduction works for every \(0<q<1\) in (1), and an unequal input pair cannot accidentally become equal at any such width.

To bound both degrees, make a separate copy of each formula variable at each clause where it appears and chain its copies by binary equality predicates, all active in both modes. Unused declared variables may be retained as unconstrained bits. Replace the common selector in each clause by its own copy and chain the copies to a separate selector \(s_0\); the sign uses \(s_0\). Every consistent original assignment and selector has exactly one consistent extension, so the signed count is unchanged. Each non-marker variable now participates in at most one conditional clause and two equality predicates, each marker in a single compiled predicate. Every output coordinate sees at most five bits and every input bit belongs to a bounded number of coordinates: each truth table costs a constant number of coordinates and the extra injectivity pair adds two. The sign is specified separately, not as a row or column of the generator incidence graph.

**Membership.** Each coefficient \(a_j=[Y^j]P(Y)\) is the difference of counts of strings of sign 0 and 1 with computed weight \(j\), so is a GapP function. A single GapP zero test is available: \(\sum_{j=0}^N a_j^2\). Equivalently, guess two strings independently, discard pairs of unequal computed weight, and use the product of their signs. Polynomially detectable malformed encodings can be rejected first. This proves membership for all-width equality and, by Section 1, any one fixed algebraic \(q\). In fact for every fixed \(q\) this is a \(\mathrm C_{=}\mathrm P\) language: if \(R(q)\) is transcendental, (1) is the same zero-polynomial test; if \(R(q)\) is algebraic, apply the fixed-algebraic-point GapP test below to \(P\). This is a classification for one fixed parameter at a time; it does not supply a uniform real-parameter algorithm when \(q\) is part of the input.

## 4. An ordinary binary-code consequence

For a signed polynomial obtained above let \(H=\ker\ell\) and choose \(v_1\) with \(\ell(v_1)=1\). In \(\mathbb F_2^{N+1}\), let the common subcode be \(L=\{(Ah,0):h\in H\}\) and define two binary linear codes
\[
 C_0=L+\langle(c,1)\rangle,\qquad
 C_1=L+\langle(c+Av_1,1)\rangle.
\]
Bases of \(H\) and \(L\) are found by binary linear algebra. These codes share \(L\) as a codimension-one subcode, are distinct by injectivity of \(A\), and have the same length/dimension. Their last-coordinate-zero slices match. The last-coordinate-one slices are exactly the two desired affine cosets; hence
\[
 W_{C_0}(Y)-W_{C_1}(Y)=Y P(Y).                                     \tag{4}
\]
This is a deterministic polynomial-time many-one reduction. For membership, replace arbitrary input generators by bases, use a difference of two #P functions for each coefficient, and again sum the squares. The homogenization is necessary: merely citing hardness for computing individual weight coefficients or evaluating an entire enumerator would not prove hardness for equality of entire polynomials.

### 4.1. Fixed-point membership and hardness off the small roots of unity

For every fixed algebraic \(\alpha\), membership of an integer signed-enumerator zero test at \(\alpha\) follows by working in the fixed rational power basis of \(\mathbb Q(\alpha)\). Let \(T\) represent multiplication by \(\alpha\) and take a fixed positive integer \(D\) with \(DT\) integral. For polynomials of degree at most \(N'\), the vector of \(D^{N'}\alpha^j\) is the integer vector \(D^{N'-j}(DT)^j e_0\), computable with \(O(N'+1)\)-bit entries. Each coordinate of the scaled difference is GapP: integer weights of polynomial bit length can be implemented by counting auxiliary strings below the absolute weight and using its sign. Sum the squares of these coordinates to get one zero test. This works equally for the signed affine polynomials of Section 1.

If \(\alpha\ne0\) and \(\alpha^{32}\ne1\), evaluating (4) on the reduced inputs already proves hardness. It remains to consider exact orders \(r=8,16,32\). For these points use the same signed-enumerator reduction (4) but a different local compilation.

Build a polynomial-size Boolean circuit for the selector-controlled truth value \((s=0\land F_0(x))\lor(s=1\land F_1(x))\), over AND, XOR and NOT. An assignment to the formula variables and selector uniquely determines all wire values. Introduce one quadratic equation \(p_j=0\) over \(\mathbb F_2\) per gate on its output and input bits, and one equation requiring the final value to be 1. A gate equation is obtained by equating its output bit with its operation; its degree is at most two. Let \(\widetilde p_j\) be the corresponding ordinary integer sum of constant, linear and quadratic monomials with coefficients 0 or 1, so its reduction modulo two is \(p_j\). Repeated variables can first be collapsed using \(x^2=x\). For a fresh marker \(t_j\), compile the integer cost \((r/2)t_j\widetilde p_j\), up to a constant, into unweighted affine bits. This is possible because \(r/2\) is divisible by four and
\[
 2uv=u+v-(u\oplus v),\qquad
 4uvw=u+v+w-(u\oplus v)-(u\oplus w)-(v\oplus w)+(u\oplus v\oplus w).
\]
The sum of affine bits with negative coefficients can be converted to unweighted affine bits plus a fixed shift by replacing every copy of \(-b\) by \(1-b\). Hence the Hamming cost is the desired expression plus a constant \(B_j\), with constant overhead per gate for each fixed \(r\). Append the same injectivity pairs as before. The sign functional for this compilation is just \(s\). Using \(\alpha^{r/2}=-1\), conditional summation over each marker now gives
\[
 \sum_{t_j=0}^1 \alpha^{(r/2)t_j\widetilde p_j}
  =1+(-1)^{p_j}=2\, [p_j=0].
\]
If there are \(m\) constraints, the resulting signed enumerator at \(\alpha\) is exactly
\[
 \alpha^{B}2^m(\#F_0-\#F_1),
\]
where \(B\) contains all constant shifts. There is no multiplicity from the wire variables because the circuit has a unique consistent evaluation for each input. Inserting this polynomial into (4) gives the remaining point-evaluation hardness. The reductions do not assume algebraicity; it was used only in the first membership argument.

### 4.2. The polynomial-time points

At \(\alpha=0\) every binary linear code has value one. At \(\alpha=1\) the value is \(2^{\dim C}\). At \(\alpha=-1\) the sign is a linear character, so the value is \(2^{\dim C}\) if every generator has even weight and zero otherwise.

At \(i\), first choose a generator basis. The weight of the resulting word, as a function of the input bits, is a quadratic modulo four:
\[
 Q(x)=Q_0+\sum_j a_jx_j+2\sum_{j<l} b_{jl}x_jx_l\pmod4.
\]
This follows by expanding each xor as a sum of its bits minus twice the sum of their pairwise products modulo four. The value \(\sum_x i^{Q(x)}\) can be computed exactly by eliminating bit variables. For an odd \(a_j\), write its coupling to the other variables as \(2x_j L(x)\) with \(L\) a binary linear form. Summation over \(x_j\) uses
\[
  1+i^{a_j}(-1)^{L(x)}
   =(1+i^{a_j})\,i^{-a_j L(x)}.
\]
The new phase is still quadratic modulo four because the parity \(L\) has the same modulo-four expansion. When all \(a_j\) are even, factor off \(i^{Q_0}\) and use a binary quadratic form in an ordinary sign sum. If it has a cross term \(xy\), eliminate its two variables by
\(\sum_{x,y=0}^1(-1)^{xy+xA+yB}=2(-1)^{AB}\), where \(A,B\) are affine bits in the other variables. The remaining form is again quadratic. If there is no cross term, the sign sum factors over individual bits. This uses a polynomial number of coefficient updates and multiplications of Gaussian integers of polynomial bit length. At \(-i\) use complex conjugation. These five exceptional values exhaust the fixed-point classification: at any fixed transcendental point, equality of the integer polynomials' values is simply equality of the polynomials. As with a fixed Gaussian nome, this is one language per point, not a uniform procedure taking an arbitrary complex number as input.

## 5. What structure makes the forward decision tractable?

The generator-incidence graph is the bipartite graph on the \(k\) input bits and \(N\) output coordinates, with an edge for a nonzero entry of \(A\). It is the graph of the supplied generator, not a minimum over alternative code presentations. Given a width-\(w\) tree decomposition, use a rooted nice decomposition with empty root and leaves, inserting one introduce-edge node for each edge at a bag containing its two endpoints. At each bag keep one bit for each input vertex (its assigned value) and one bit for each output vertex (the xor of the input values on its edges introduced in the subtree). For each such state store an integer polynomial: sum over assignments to the input bits forgotten in that subtree, with the factors from precisely the vertices forgotten there.

An introduced input chooses its bag value, and an introduced output starts with parity zero. At the introduce-edge node add the input value to the output parity modulo two; forget an output by multiplying by \(Y^{c_i+\mathrm{parity}}\) (the exponent is a bit), and forget an input \(v_j\) by multiplying by \((-1)^{\ell_j v_j}\). Both forget steps sum over the forgotten state bit. At a join match bag input assignments, xor the two partial parity vectors and multiply the child polynomials, summing resulting contributions to the same state. Each edge is processed once; an output has all edges processed when it is finally forgotten. Connectedness of decomposition bags containing a vertex ensures that vertices outside the bag in the two child subtrees are disjoint, and the prescribed factors are counted once. Thus the empty root gives exactly \(P\). At most \(2^{w+1}\) states appear; even a naive pair loop at joins uses at most \(4^{w+1}\) operations on degree-\(N\) integer polynomials. At every bag each assignment contributes at most one signed monomial to any state, giving \(O(k+1)\)-bit coefficients, with polynomially bounded arithmetic. Hence the method takes \(2^{O(w)}\operatorname{poly}(\text{input size})\) bit operations without evaluating a theta function. For all-width equality, or at a fixed \(q\) with transcendental \(R(q)\), test the resulting polynomial for zero; at a fixed algebraic \(R(q)\), evaluate it in the fixed field by ordinary exact arithmetic as in §4.1. The algorithm is polynomial for supplied width \(O(\log(\text{input size}))\), even if an individual coordinate has high degree. Low degree alone is not a substitute for low incidence width by Section 3.

## Source boundaries and replay

- The Construction-A theta substitution is standard; see [Bollauf–Lie–Ling, §4](https://opencryptology.org/2025/087/versions/20260428T172000Z.pdf). The new step here is the signed local cancellation and the resulting equality classification, not the substitution.
- The modular transcendence input is [Barré-Sirieix–Diaz–Gramain–Philibert](https://doi.org/10.1007/S002220050044), also a consequence of [Nesterenko, Theorem 1](https://www.mathnet.ru/eng/sm158). For theta/lambda normalization see [DLMF §23.15](https://dlmf.nist.gov/23.15). The proof above reduces the binary case to one scalar ratio rather than assuming all theta constants are algebraically independent.
- [Fenner–Fortnow–Kurtz](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) supplies the standard GapP conventions. [Vyalyi, arXiv:cs/0304044](https://arxiv.org/abs/cs/0304044), §§1.1–1.2, gives a Gate-CSP marker sign-sum precursor (equations 6–7) and an eighth-root phase encoding into a weight enumerator (equation 12) as parts of Turing reductions for computing/evaluating a single enumerator. The finite-root step of §4.1 should be read in that lineage, not as a new marker or phase-sum idea. The formal identity (3), simultaneous Gaussian statement, and explicit pair comparison (4) do not follow merely from numerical evaluation hardness. [Barvinok, Computing the Theta Series](https://www.theoryofcomputing.org/articles/v022a009/) gives approximation under specified spectral assumptions, not exact equality of these two masses. No approximation hardness follows from (3).
- [MathOverflow 498913](https://mathoverflow.net/questions/498913/is-it-hard-to-decide-if-two-codes-have-the-same-weight-enumerator-polynomial) asks the binary polynomial comparison and point-evaluation questions, also indexed as [TheoremDB P2928](https://www.theoremdb.org/statements/P2928/). Section 4 addresses the exact counting classification and coNP-hardness; the stronger NP-hardness wording in that question is not asserted. Its code-equivalence promise question is not addressed. No global priority claim is made.
- The incidence-decomposition recurrence is an adaptation of standard finite-state joint contraction, e.g. the incidence-treewidth model-counting framework of [Samer–Szeider](https://arxiv.org/abs/cs/0610174); it is not a new general treewidth algorithm.

The companion checker uses only Python 3 standard library and exact integers. It verifies finite truth-table identities, complete generated signed-polynomial and homogenization cases, the copy-path signed contraction, the order-eight phase proof, and the mod-four elimination. It does not substitute for the all-dimension proof or the modular transcendence theorem.
