# Pfaffian weight gaps and radical counts in quadratic APN maps

**Main results.** For any quadratic binary vectorial map with \(2k\) input variables, its full non-bent component indicator is a word in \(\mathrm{RM}(k,m)\), for output dimension \(m\ge k\). The Reed–Muller gap below \(3/2\) times the minimum weight gives a negative answer to Bénéteau–Goluboff–Kölsch–Vaghasiya's Open Problem VI.4. For a quadratic almost perfect nonlinear (APN) map from \(\mathbb F_2^{2k}\) to itself, \(k\geq3\), we show the stronger bound
\[
  \#\{\text{nontrivial non-bent components}\}\ \geq\ 2^{k+1}+1 .
\]
In eight dimensions this raises the necessary minimum from \(21\) to \(33\), excluding the first three candidate distributions in their Theorem IV.5. The extra step beyond the Reed–Muller weight gap uses formal higher derivatives of a Pfaffian on a coefficient-space flat and a moment-rank argument. This is a result about quadratic maps, not nonquadratic APN maps, APN permutation existence, or any concrete cryptographic scheme.

## 1. The coefficient-space indicator

Let \(X=\mathbb F_2^{2k}\), \(Y=\mathbb F_2^m\), with \(k\geq1\). Fix bases and use the dual space \(Y^*\) for output masks. Write \(f_y(x)=y(F(x))\), where \(F\colon X\to Y\) has algebraic degree at most two. The vector polar form
\[
 B(a,x)=F(a+x)+F(a)+F(x)+F(0)
\]
is alternating bilinear. The scalar polar form \(B_y=y\circ B\) has an alternating \(2k\)-by-\(2k\) matrix, denoted by the same symbol, with entries linear in \(y\). Write \(R_y=\ker B_y\) for its radical.

For every input mask \(u\) the Walsh sum \(W_y(u)=\sum_x(-1)^{f_y(x)+u(x)}\) satisfies
\[
 W_y(u)^2
 =2^{2k}\sum_{a\in R_y}(-1)^{f_y(a)+f_y(0)+u(a)}.                \tag{1}
\]
Indeed, split the square by the difference \(a\) of the inputs; the sum over the other input vanishes unless the character \(x\mapsto (-1)^{B_y(a,x)}\) is trivial. On \(R_y\) the function \(a\mapsto f_y(a)+f_y(0)\) is linear. If \(R_y=0\), (1) gives \(|W_y(u)|=2^k\) for every \(u\), which is the definition of bent. Otherwise (1) is nonzero only when \(u\) restricts to that linear function on \(R_y\), so the component is not bent. Its nonzero Walsh amplitude is then \(2^{(2k+\dim R_y)/2}\).

Use the ordinary, homogeneous polynomial \(Q(y)=\operatorname{Pf}(B_y)\) over \(\mathbb F_2\); its expansion is the sum over perfect matchings. Its degree is at most \(k\) and \(Q(0)=0\). The identity \(\det B_y=Q(y)^2\) follows directly in characteristic two: determinant terms with a fixed point vanish, and terms with a cycle of length at least three cancel by reversing the first such cycle (ordered by smallest vertex). The surviving permutations are perfect matchings and give exactly the square of the matching sum. Thus on the binary points \(Q\) is the bent indicator. Consequently
\[
 P(y)=1+Q(y)\quad(y\in Y^*)
\]
is the non-bent indicator including the zero mask. Boolean multilinearization does not increase degree, hence \(P\in\mathrm{RM}(k,m)\) for \(k\le m\). If \(N\) counts only nonzero masks, then \(\operatorname{wt}(P)=N+1\). The term “component” here counts masks, as in the source, even if two distinct masks give identical functions.

An immediate consequence is the answer to [Bénéteau–Goluboff–Kölsch–Vaghasiya, arXiv:2510.12008v3, Open Problem VI.4](https://arxiv.org/pdf/2510.12008v3). Put \(d=2^{m-k}\); the question assumes \(m-k\geq3\). The minimum nonzero Reed–Muller weight is \(d\). For \(k\geq2\), the Kasami–Tokura theorem states that the weights \(w\) with \(d\le w<2d\) have the form \(2d-2^{m-k+1-\mu}\) for integers \(\mu\geq1\), so no weight lies strictly between \(d\) and \(3d/2\). For \(k=1\), the only positive weights of an affine Boolean function are \(d\) and \(2d\). In particular any map with \(N\ne d-1\) has \(N\ge 3d/2-1\). The requested \(N=11d/8-1\) lies in the excluded interval. No APN assumption is needed for this result, and no assertion is made that \(3d/2-1\) is attained for all \(k,m\).

## 2. APN partition and the only candidate below \(2d+1\)

Now let \(m=2k\), \(k\geq3\), and \(d=2^k\). Recall that APN means that for each \(a\ne0\) every fiber of \(F(x+a)+F(x)\) contains at most two points. This derivative is affine in \(x\) with linear part \(B(a,x)\) whose kernel contains \(0,a\). Thus it has rank \(2k-1\). Its image has a unique nonzero annihilator \(y\in Y^*\), so every nonzero \(a\) belongs to exactly one of the nonzero-mask radicals \(R_y\). In particular the radicals of distinct nonzero masks meet only at \(0\). Their nonzero parts partition \(X\setminus\{0\}\), giving
\[
 d^2-1=\sum_{\substack{y\ne0\\ R_y\ne 0}}(2^{\dim R_y}-1),
 \qquad N\equiv1\pmod4 .                                      \tag{2}
\]
The congruence follows because nonzero radicals have even positive dimension. These partition and congruence facts are prior results (ibid., Theorems II.4, II.8 and III.8); this derivation makes the hypothesis explicit.

Hence \(\operatorname{wt}(P)\equiv2\pmod4\). In the low-weight range, Kasami–Tokura permits \(2d-2^j\); the congruence forces \(j=1\). The minimum weight \(d\) is divisible by \(4\). So the only candidate with \(N<2d+1\) is \(N=2d-3\).

In that candidate there is no full-dimensional radical: by (2) it would make \(N=1\). If \(k\) is odd, the following alternatives all contradict (2):
- If the largest radical dimension is at most \(k-1\), the sum is at most \((2d-3)(d/2-1)<d^2-1\).
- If it is \(k+1\), every other dimension is at most \(k-1\) by the trivial-intersection property. The sum is at most \((2d-1)+(2d-4)(d/2-1)=d^2-2d+3<d^2-1\).
- If it is at least \(k+3\), every other dimension is at most \(k-3\), and the largest one is at most \(2k-2\). The bound \(d^2/4-1+(2d-4)(d/8-1)<d^2-1\) suffices. For \(k=3\) this alternative cannot occur.

If \(k\) is even (\(k\geq4\)), any radical of dimension at least \(k+2\) similarly gives the upper bound \(d^2/4-1+(2d-4)(d/4-1)<d^2-1\). In this case we may assume that all nonzero-mask radicals have dimension at most \(k\).

## 3. Geometry of the remaining candidate

For \(N=2d-3\), the weight \(2d-2\) has Kasami–Tokura parameter \(\mu=k\). Here we use the affine normal forms, not just the list of weights. In \(\mathrm{RM}(r,m)\) there are two shapes below twice the minimum. In the sum-of-quadratic-pairs normal form, a product of \(r-2\) coordinates multiplies the sum of \(\mu\) disjoint pairs, requiring \(2\mu\le m-r+2\). In our case \(r=k,m=2k,\mu=k\), so this cannot occur for \(k\ge3\). The other normal form has a common product of \(r-\mu\) coordinates times a sum of two products of \(\mu\) disjoint coordinates. In the present case the common product is absent, and this is a sum of products of two disjoint groups of \(k\) affine coordinates.

It follows that the support of \(P\) is the symmetric difference of two affine \(k\)-flats whose directions are complementary and which meet in exactly one point \(p\). Since \(P(0)=1\), exactly one flat contains \(0\), so it is a linear subspace \(S\). The other flat is \(p+T\), where \(T\) complements \(S\) and \(p\in S\setminus\{0\}\). In particular, on each of these flats \(Q=1+P\) is nonzero only at \(p\).

Of the nonzero masks in \(S\), at most two have radical dimension \(k\). Indeed, if \(y,z\) are distinct such masks, their radicals are disjoint \(k\)-planes and hence form a direct sum of \(X\). Relative to that decomposition, \(B_y\) is zero on its radical and nondegenerate on the other summand; the same statement with the summands reversed holds for \(B_z\). The sum \(B_{y+z}\) is therefore nonsingular. This forces \(y+z=p\), the sole bent mask in \(S\). Each such \(y\) has at most one other such \(z\).

## 4. A multiplicity bound on the other flat

We record the polynomial argument in a form independent of APN. Let \(A(t)\) be an affine family of alternating \(2k\)-by-\(2k\) matrices in \(k\) binary parameters \(t=(t_1,\ldots,t_k)\), and let \(q(t)=\operatorname{Pf}(A(t))\) be the ordinary polynomial. Suppose \(q\) on the binary cube is the indicator of a single point. For \(0\le h\le k\), write \(U_h\) for the set of binary points where the matrix corank is at most \(2h\). Then
\[
  |U_h|\ \ge\ \sum_{i=0}^{h}\binom{k}{i}.                      \tag{3}
\]

First, at a point \(t\) of corank \(s\), the expansion \(q(t+z)\) in ordinary formal variables \(z\) has no terms of degree below \(s/2\). To see this, choose a binary basis whose last \(s\) vectors span the radical at \(t\). All entries incident with those indices have zero constant term. Each perfect matching has at least \(s/2\) incident edges. Congruence by a binary invertible change of basis preserves the Pfaffian here: both resulting Pfaffians have the same square by the determinant identity and the coefficient-ring Frobenius is injective. Therefore all squarefree mixed ordinary partials \(\partial_J q(t)\), \(J\subseteq\{1,\ldots,k\}\) with \(|J|\le h\), vanish outside \(U_h\). This uses derivatives of the ordinary polynomial, not derivatives taken after Boolean reduction of the function.

Second, for every \(J\), the Boolean reduction of \(g_J=\partial_Jq\) has degree at most \(k-|J|\), and its only monomial of this degree is \(t_{J^c}=\prod_{i\notin J}t_i\), with coefficient one. In fact the unique top squarefree monomial of \(q\) is \(t_1\cdots t_k\), with coefficient one because its cube evaluation is a singleton. Any nonsquarefree degree-\(k\) monomial that survives applying \(\partial_J\) is still nonsquarefree: differentiating a variable of exponent two kills the term in characteristic two, while a surviving exponent of at least three leaves at least two. Such a term drops degree under Boolean reduction. Lower-degree terms cannot contribute at degree \(k-|J|\).

Summing over the binary cube in \(\mathbb F_2\) extracts the top multilinear coefficient. Therefore for \(I\subseteq\{1,\ldots,k\}\) with \(|I|\le|J|\),
\[
    \sum_{t\in\mathbb F_2^k} t_I\,g_J(t)
    =\begin{cases}1,& I=J,\\0,& I\ne J.\end{cases}             \tag{4}
\]
If a nonzero linear combination of the squarefree monomials of degree at most \(h\) vanished on \(U_h\), take \(J\) of maximal size among its nonzero coefficients. Pairing it with \(g_J\) gives zero by support, but gives one by (4). Their restrictions to \(U_h\) are thus independent, proving (3).

Apply (3) to \(B_{p+t}\) along \(p+T\) with even \(k\) and \(h=k/2-1\). The only points not of corank at most \(k-2\) have corank \(k\), because all radicals in this affine flat have dimension at most \(k\). Thus if \(H\) is the number of nonzero masks of radical dimension \(k\) among all \(N=2d-3\) non-bent masks, then
\[
 H\ \le\ 2+d-\sum_{i=0}^{k/2-1}\binom{k}{i}
 =2+\frac{d+\binom{k}{k/2}}2.                                \tag{5}
\]
Every other nontrivial radical has dimension at most \(k-2\). Their capacity in (2) implies
\[
 d^2-1\le H(d-1)+(2d-3-H)(d/4-1),
 \qquad H\ge \frac{2}{3}d+\frac{11}{3}-\frac{16}{3d}.           \tag{6}
\]
For \(k=4\), (5) gives \(H\le13\) whereas (6) gives \(H\ge14\). For every even \(k\ge6\), \(\binom{k}{k/2}/2^k\le5/16\), since its value at \(k=6\) is \(5/16\) and increasing \(k\) by two multiplies it by \((k+1)/(k+2)\). Hence (5) gives \(H\le2+21d/32\), strictly below (6): the lower bound minus this upper bound is \(d/96+5/3-16/(3d)>0\). This excludes the candidate \(N=2d-3\) in every even \(k\) as well. By (2), the next possibility is \(N\ge2d+1\).

## 5. Consequences and scope

- In dimension six the lower bound is \(17\) and is attained: the known spectrum with \(46\) bent components, \(16\) components of radical dimension \(2\), and one of dimension \(4\) is recorded in [Bénéteau et al., §II-C(1)](https://arxiv.org/pdf/2510.12008v3). Sharpness in general dimensions does not follow.
- In dimension eight the Theorem IV.5 family \([0^{238-4i},2^{5i},4^{17-i}]\), where superscripts are multiplicities and entries are radical dimensions, has \(N=17+4i\). The cases \(i=1,2,3\) are impossible for quadratic APN maps, improving the necessary bound on this family to \(i\ge4\). The exceptional \([0^{190},2^{64},6^1]\) is not excluded. The source's Open Problem VI.1 has broader wording than the quadratic theorem leading into it; here the exclusion is only for its **quadratic** cases and does not decide \(4\le i\le12\).
- The general non-bent gap and the APN radical count use an exact indicator on output masks. They do not carry over simply by replacing the quadratic assumption by plateauedness; the ordinary polynomial and its multiplicity at high-corank matrices matter. No solver, attack, or implementation claims are made.

## References and replay

- S. H. Bénéteau, N. Goluboff, L. Kölsch and D. Vaghasiya, [*On the Walsh spectra of quadratic APN functions*, arXiv:2510.12008v3](https://arxiv.org/abs/2510.12008v3), especially Theorems II.4, III.7–III.9, IV.5 and §VI.
- T. Kasami and N. Tokura, [*On the weight structure of Reed-Muller codes*](https://doi.org/10.1109/TIT.1970.1054545), IEEE Trans. Inf. Theory 16(6), 752–759 (1970), for the low-weight affine normal forms. See [C. Carlet and P. Solé, arXiv:2301.13497, Theorem 2](https://arxiv.org/pdf/2301.13497) for the low-weight list. These established code-theoretic facts are inputs, not novelty claims.

Run `python3 verify_quadratic_apn_pfaffian_weight_gap.py` from this directory for exact small checks with binary matrices and polynomials, including a direct evaluation of the mixed-derivative moment and its corank support. The proof above, not the finite check, establishes the general claims.
