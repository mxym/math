# Exact logarithmic gauge measures have the degree of scalar limsup

The Cantor sets in this note are all obtained by the same weighted rotation construction, with geometric weights \(2^{-j}\) and continued-fraction alphabet \(\{1,2,20\}\). The rotation angle, compact set, and invariant mass have interchangeable or directly computable names where stated below. Nevertheless the **exact** Hausdorff mass and centered packing mass, at the same fixed logarithmic gauge, each have the uniform computational content of scalar limsup. The two measures can also carry independent limsups, and their Turing degrees can be prescribed independently among degrees of \(\Pi^0_2\) sets on one computable input.

## 1. The represented spaces and statement

Let \(\mathcal B\) be the set of slopes \(\alpha=[0;a_1,a_2,\ldots]\) with \(a_i\in\{1,2,20\}\). For \(j\geq1\) put \(t_j=\{j\alpha\}\). Define
\[
 F_\alpha(t)=\sum_{j\ge1}2^{-j}{\bf1}_{\{t_j\le t\}},\qquad
 K_\alpha=\overline{F_\alpha([0,1])},\qquad
 \nu_\alpha=(F_\alpha)_*\operatorname{Leb}_{[0,1]} .
\]
The choice at the cuts leaves the closure and measure unchanged. The real representation is by rational approximations with error at most \(2^{-n}\). A compact-set name supplies nonempty rational finite sets within Hausdorff distance \(2^{-n}\), in the ambient interval with its usual metric and orientation. We name probabilities on \([0,1]\) by rational finitely supported probabilities within \(2^{-n}\) in Wasserstein distance of order one. A sequence of rationals is named by giving each term exactly, uniformly in its index.

Use \(h(r)=1/\log(e/r)\) on \(0<r\le1\), with \(h(0)=0\), and set \(\eta=1/\log 2\). The packing convention is Euclidean **centered**, costing \(h(2r)\) for a ball of radius \(r\), and taking the countable outerization of packing premeasure. Write \(H(K)=\mathcal H^h(K)\) and \(P(K)=\mathcal P^h(K)\) with this convention. All the values discussed below are finite and strictly positive.

**Theorem.** Let \(\mathrm{LS}((r_n))=\limsup_n r_n\) for rationals \(r_n\in[0,1]\).

1. \(K_\alpha\) and \(\nu_\alpha\) are uniformly computable from \(\alpha\). Conversely, \(\alpha\) is uniformly computable from \(K_\alpha\) alone on the indicated promise.
2. Each of \(K\mapsto H(K)\), \(K\mapsto P(K)\), and \(K\mapsto(H(K),P(K))\) on this family is equivalent to \(\mathrm{LS}\) under computable preprocessing, one exact evaluation, and computable postprocessing. In each direction the postprocessor can use the exact output name alone, not the original input name. Exact output means that the one evaluation supplies a real name, not just a rational estimate at a chosen tolerance. More strongly, a uniform constructor accepts two independent bounded rational sequences and makes the Hausdorff output decode the first limsup and the packing output decode the second, separately by fixed postprocessors.
3. For every ordered pair \((S_H,S_P)\) of \(\Pi^0_2\) subsets of the positive integers there is a computable \(\alpha\), hence a computable \(K_\alpha\) and \(\nu_\alpha\), such that \(H(K_\alpha)\) has the Turing degree of \(S_H\) and \(P(K_\alpha)\) has that of \(S_P\). Conversely, on computable inputs every output degree, including that of the joint pair, is represented by a \(\Pi^0_2\) set. In particular the uniform \(\mathbf 0''\) upper bound on computable inputs is attained simultaneously by both values on one set, not merely approached by examples of lower degree.

The computability assertions are about names, without a polynomial-time or fixed convergence-rate claim. In part 3 the construction is uniform in indices for decidable predicates defining the two sets, not in oracles for deciding the sets themselves. Sections 2–6 give the individual and joint degrees and the synchronized construction; Section 7 proves the full independent realization.

## 2. The compact set and its inverse name

Let \(F_m\) be the sum using \(1\le j\le m\). The first \(m\) cuts have distinct computable locations in \((0,1)\), so sorting them terminates by strict comparisons. The range of \(F_m\) is the finite rational set of partial sums of the weights in angular order, including \(0\). Every value is attained on a subinterval of positive length. The uniform pointwise estimate
\[
   |F_\alpha(t)-F_m(t)|\le 2^{-m}
\]
gives the Hausdorff estimate between that finite range and \(K_\alpha\), including points that are only one-sided limits. The same uniform estimate, applied with one uniform angular random variable to both images, bounds the Wasserstein distance between the two pushforwards by \(2^{-m}\). The truncated pushforward has rational support and computable masses (successive gaps in the sorted angular cuts). One can approximate these by nonnegative rational probabilities with total one and arbitrarily small total variation error: for example round the first finitely many masses down and assign the leftover to the last point, using rational lower approximations. On \([0,1]\) total variation bounds Wasserstein distance, proving the forward claims.

The complementary intervals inside \([0,1]\) of \(K_\alpha\) are exactly
\[
 (F_\alpha(t_j-),F_\alpha(t_j)), \qquad j\ge1.
\]
Indeed \(F_\alpha\) is a right-continuous increasing function, is strictly increasing since the cuts are dense, and has jumps exactly at those cuts, of size \(2^{-j}\). Both endpoints of every jump belong to \(K_\alpha\); the interior is omitted. Conversely for a value in \((0,1)\), the first angular point where the function reaches or exceeds it brackets it between the left and right values there. Unless the value is strictly inside a jump it belongs to the closure; the endpoints \(0,1\) are included. Every jump interval is interior to \([0,1]\), since there are cuts on both sides, and ordering these intervals on the real line gives the order of the corresponding angular cuts.

Here is an effective way to locate the gap labelled by \(j\) without being given the weights' positions or a measure name. Let \(w=2^{-j}\) and choose a rational \(0<\epsilon<w/4\). Dovetail rational quadruples \(0\le a<b<c<d\le1\) until
\[
\begin{gathered}
 [b,c]\cap K_\alpha=\varnothing,\qquad
 (a,b)\cap K_\alpha\ne\varnothing,\quad (c,d)\cap K_\alpha\ne\varnothing,\\
 c-b>w-\epsilon,\qquad d-a<w+\epsilon .
\end{gathered}
\]
The first three tests are semidecidable from Hausdorff approximations: respectively certify positive distance from the closed interval, or a compact-set point in the given open interval by locating a net point inside with room for its error. The actual gap of length \(w\) supplies such a quadruple by putting \(b,c\) just inside it and \(a,d\) just outside its endpoints. A certified quadruple bounds the length of the true gap containing \([b,c]\) between \(c-b\) and \(d-a\); the only possible geometric gap length in this range is \(w\). Its left and right endpoints are respectively in \((a,b)\) and \((c,d)\); these brackets have lengths less than \(2\epsilon\). This yields uniformly arbitrarily accurate brackets.

For positive integer \(M\), order the first \(M\) gaps relative to the gap of length \(1/2\). Distinct gaps have distinct endpoints, so strict comparisons eventually succeed. The number on its left is
\[
 \#\{j\le M:t_j<\alpha\}
 =\sum_{j=1}^M(\lfloor j\alpha\rfloor-\lfloor (j-1)\alpha\rfloor)
 =\lfloor M\alpha\rfloor .
\]
For the middle equality, adding \(\alpha\) crosses an integer exactly if the resulting fractional part is \(<\alpha\). At \(j=1\) the fractional part equals \(\alpha\) and is not counted. Dividing the count by \(M\) approximates \(\alpha\) to \(1/M\). The inverse algorithm uses only the oriented ambient compact-set name.

## 3. Exact geometric inputs and the upper reduction

We use the exact logarithmic gauge formulas for weighted rotation ranges proved in the pinned predecessor [Exact Hausdorff and centered packing gauges](UPSTREAM.md). Put
\[
 u_k=q_{k-1}/q_k=[0;a_k,\ldots,a_1],\qquad v_k=[a_{k+1};a_{k+2},\ldots] .
\]
Here \(q_k\) is the denominator of the \(k\)-th convergent. The predecessor's geometric theorem and the classical angular formulas give
\[
\begin{aligned}
 H(K_\alpha)&=\eta/D(\alpha), & P(K_\alpha)&=\eta\,L(\alpha),\\
 D(\alpha)&=\limsup_k D_k,&
 D_k&=\max_{0\le j<a_{k+1}}
       \frac{(j+2+u_k)(v_k-j)}{v_k+u_k},\\
 L(\alpha)&=\limsup_k L_k,& L_k&=v_k+u_k .
\end{aligned} \tag{1}
\]
In (1), \(D(\alpha)\) is the limsup of the largest full angular gap times the number of angular cuts, including zero as a cut; \(L(\alpha)\) is the conventional upper Lagrange value, not its reciprocal. The angular formula for \(D\) takes the full longest gap before its removal in each three-gap block. Formula (1) is the geometric input; neither this geometric theorem nor the angular formulas are claimed here as new.

Continued-fraction digits of an irrational are uniformly computable from its real name by strict comparisons to integers at each reciprocal step. The same formulas give effectively converging rational approximations to the tails: for any common first \(m\) positive digits, the two numbers with zero integer part differ by at most \(1/Q_m^2\), with \(Q_m\) the common convergent denominator. This follows by writing the number with next complete quotient \(z\) as \((P_m z+P_{m-1})/(Q_m z+Q_{m-1})\) and using the consecutive determinant \(\pm1\). The denominators grow at least as fast as the corresponding Fibonacci sequence irrespective of the slopes. Thus both sequences \(D_k,L_k\) are uniformly computable, and both are between \(1\) and \(22\): \(L_k\le 22\), and in the definition of \(D_k\) the ratio is at most \(1\) and the first factor at most \(22\). The term \(j=0\) gives \(D_k\ge1\), since \(v_k\ge1\) and \(u_k\in[0,1]\).

Recover \(\alpha\) from \(K_\alpha\) by Section 2, divide the desired sequence by \(22\), and give \(\mathrm{LS}\) rational terms with pointwise error at most \(2^{-k}\), clamped to \([0,1]\). Vanishing perturbations preserve the limsup, and (1) is a fixed computable conversion of the scalar answer. This proves the individual upper reductions. The joint upper reduction is given in Section 6.

## 4. A separated marker for both observables

We need a way to read binary sequences from a limsup without discontinuous extraction of binary digits of an arbitrary real. For a binary sequence \(z=(z_i)_{i\ge1}\), set
\[
 c_i(z)=\begin{cases}2-z_i,&i\text{ odd},\\1+z_i,&i\text{ even},\end{cases}
 \qquad \Xi(z)=[0;c_1(z),c_2(z),\ldots] .
\]
This is a strictly increasing continuous injection in lexicographic order. At the first differing position \(i\), the complete quotients in the disjoint open intervals \((1,2)\), \((2,3)\) are ordered by that digit. In the zero-integer-part fraction the direction is decreasing for odd \(i\) and increasing for even \(i\): the derivative of the map from the complete quotient at \(i\) has sign \((-1)^i\) by the consecutive determinant. Alternating the digit coding gives the stated order. The common-prefix-width bound of Section 3 gives effective continuity. From a real name in the image, the binary sequence is uniformly computable by the irrational continued-fraction algorithm. The image is compact. For a finite binary word \(w\), let \(\Xi(w0^\infty)\) denote padding by zeros before applying this map.

For any sequence of nonempty finite binary words \(w_n\) of lengths \(m_n\to\infty\), concatenate the following digit blocks to define a slope:
\[
 1^{m_n}\;20\;c_1(w_n)c_2(w_n)\cdots c_{m_n}(w_n)\;1^{m_n}.        \tag{2}
\]
The slope has a computable name uniformly in the word sequence; for a requested precision a finite enough prefix suffices, and no rate for \(m_n\to\infty\) is needed. Write
\[
 x_*=\limsup_n \Xi(w_n0^\infty),\qquad u_*=(\sqrt5-1)/2 .
\]
At the score index just before marker \(20\) in block \(n\), \(u_k\to u_*\) by the preceding run of \(m_n\) ones. Also \(v_k=20+x_n'\), where \(x_n'\) shares its first \(m_n\) digits with \(\Xi(w_n0^\infty)\). Hence their difference tends to zero uniformly in the words. Nonmarker indices satisfy \(L_k<4\) and \(D_k<4\), because the root digit there is at most two, \(v_k<3\), and for \(D_k\) one only has \(j=0\) or \(1\), with the ratio factor at most one. At marker indices \(L_k\ge20\); testing \(j=10\) gives \(D_k\ge120/22>4\) even allowing the broader ranges \(0\le x_n',u_k\le1\).

For \(0\le x\le1\), define the computable function
\[
 f(x)=\max_{0\le j<20}
       \frac{(j+2+u_*)(20+x-j)}{20+x+u_*} .
\]
It is strictly increasing with a computable inverse on its range. Indeed each term has derivative
\[
 \frac{(j+2+u_*)(j+u_*)}{(20+x+u_*)^2}
 \ \ge\ \frac{2u_*}{22^2} \ >\ 1/500 .
\]
The finite maximum inherits this uniform lower bound on positive secant slopes, by keeping a maximizing term at the left endpoint. This bound and computable forward evaluations permit inversion by finite meshes: approximate all values on an increasingly fine mesh and compare to the answer with prescribed shrinking errors, using the lower slope bound to ensure that near matches are near the unique inverse. No exact comparisons at real ties are required. Compactness, continuity and monotonicity move the limsup through this finite maximum function. More explicitly, taking \(u_*\) instead of \(u_k\) and the padded value instead of \(x_n'\) produces a vanishing score error by uniform continuity on the relevant compact rectangle; \(x_*\) is the largest cluster point. Thus for the full sequence we have
\[
 L(\alpha)=20+u_*+x_*,\qquad D(\alpha)=f(x_*).                     \tag{3}
\]
Consequently either exact measure on this constructed set alone recovers \(x_*\); conversely \(x_*\) computes both, by (1). The marker occurs only in (2), since every other digit is one or two.

## 5. The lower uniform reduction, including dyadic endpoints

Suppose an arbitrary sequence of rationals \(r_n\in[0,1]\) is given. Use \(m_n=n\) and take \(w_n\) to be the \(n\)-bit expansion of \(\min(\lfloor 2^n r_n\rfloor,2^n-1)\) as a nonnegative integer (allow leading zeros). Write
\[
 B(z)=\sum_{i\ge1}z_i\,2^{-i}.
\]
This is a computable continuous nondecreasing map of lexicographically ordered binary sequences, although it is not strictly increasing. We have \(|B(w_n0^\infty)-r_n|\le2^{-n}\), even for \(r_n=1\). The function \(B\circ\Xi^{-1}\) is continuous and nondecreasing on the compact image of \(\Xi\), so it maps the largest cluster point \(x_*\) to the limsup of the binary values. It is computable there by Sections 3 and 4. Thus either exact measure of the set constructed by (2) yields \(\limsup_n r_n\) using only the returned name. The construction of the set from the rationals is computable by Section 2. This is the desired single-evaluation reduction in the lower direction for each measure and therefore for their pair. In particular the proof does not require choosing a continuous binary representation of an arbitrary real; the possibly adjacent dyadic encodings decode to the same answer.

## 6. Joint upper reduction and the fixed-input degree

We first state an elementary event-stream observation. Suppose an input supplies enumerations of a sequence of sets \(W_e\) of nonnegative integers, with only finitely many elements and active indices processed at any finite stage. Let \(S=\{e\ge1: W_e\text{ is infinite}\}\). Dovetail the pairs of an integer \(m\ge1\) and a subset \(A\subseteq\{1,\ldots,m\}\); emit each pair once upon verifying \(\#W_e\ge m\) for every \(e\in A\). This is uniform in the enumerations. Empty subsets guarantee an infinite output stream, and lengths \(m\) tend to infinity along it because only finitely many pairs have bounded \(m\). Regard each emitted \(A\) as the word of its first \(m\) indicator bits. For every fixed \(k\), eventually no false member of \(\{1,\ldots,k\}\) occurs in any emitted \(A\), since the finitely many such sets have bounded size. For every \(m\ge k\), the pair with \(A=S\cap\{1,\ldots,k\}\) eventually emits. Therefore, for every \(k\), all sufficiently late words have prefix of length \(k\) at most \(1_S|_k\) lexicographically, while arbitrarily late words match that prefix. For any continuous strictly increasing encoding of binary sequences, the limsup of the encoded words padded by zeros is the encoding of \(1_S\). One can see this by taking the greatest cluster point in the compact binary image: no larger point can be a cluster point by the eventual prefix bound, and successively matching prefixes approach the specified point.

For the joint upper reduction apply this observation to the two rational score sequences constructed in Section 3. For each sequence index \(i\in\{1,2\}\) and rational \(b\in\mathbb Q\cap[0,1]\) use one \(W_e\) consisting of term indices \(n\) with \(r_{i,n}>b\). Use a fixed computable indexing of these pairs. Encode the emitted finite words by the rational ternary map
\[
 J(w0^\infty)=\sum_{j=1}^{m}2w_j3^{-j}.
\]
The infinite ternary map is continuous and strictly increasing; it has a computable inverse on its compact image because the two choices at the next finite prefix are in disjoint closed subintervals separated by an explicit open gap. One call to \(\mathrm{LS}\) therefore recovers the full membership vector of \(S\). If \(b\) is below the relevant score limsup then \(W_e\) is infinite; if \(b\) is above, it is finite; equality may give either answer. This determines two names uniformly even at rational equality, for example by testing a finite dyadic mesh and bracketing between the largest affirmative and smallest negative values, with \(0,1\) as default endpoints. Because the only uncertain test occurs at equality, the bracket width is at most twice the mesh step. This postprocessing uses only the scalar answer, and (1) converts the two limsups to the desired measures.

Now let \(S\) be any fixed \(\Pi^0_2\) set, so \(e\in S\) means \(\forall m\,\exists t\,R(e,m,t)\) for a computable predicate \(R\). Enumerate \(k\) into \(W_e\) when witnesses have been verified for every \(m\le k\). Then \(W_e\) is infinite exactly for \(e\in S\). Feed the event-stream words into (2). The slope is computable independently of a decision procedure for \(S\). The preceding observation, with encoding \(\Xi\), yields \(x_*=\Xi(1_S)\); its degree is exactly that of \(S\) since \(\Xi\) and its inverse on its image are computable. By (3), each of the two measure values has that degree. In particular \(S=\{e:W_e\text{ is infinite}\}\) for a standard universal c.e. enumeration is \(\Pi^0_2\)-complete by the just given finite-witness reduction, and has degree \(\mathbf 0''\).

For the converse, if \((r_n)\) is a computable sequence of bounded rationals with limsup \(r\), its strict upper rational cut is \(\Sigma^0_2\), by
\[
 r<b \quad\Longleftrightarrow\quad
 \exists j\ge1\ \exists N\ \forall n\ge N:\quad r_n\le b-2^{-j}.
\]
The cut computes a real name; for an irrational \(r\), the name computes the cut by strict comparisons. For a fixed rational \(r\), both the name and cut are computable (this last assertion is about pointwise degrees, not a uniform rationality test). Thus the degree of \(r\) is represented by the complement of a \(\Sigma^0_2\) cut. The same argument with the disjoint join of two cuts gives the statement for the joint pair of exact score limits. Formula (1) transfers these Turing degrees to the measure values and proves the uniform \(\mathbf 0''\) upper bound. The one-call equivalences in Sections 3–6 are separate, uniform assertions and do not rely on the nonuniform rational exception in this pointwise statement.

## 7. Independent limsups in the two measures

The two values need not carry the same information. We now construct a single set whose packing mass can read one arbitrary limsup and whose Hausdorff mass can read **another**, independently. It is still the same family with alphabet \(\{1,2,20\}\).

At a marker \(20\), write \(v=20+x\). As a quadratic in the index \(j\), the numerator of the dispersion score in (1) is strictly concave with real maximizer \(j=9+(x-u)/2\). For actual \(u,x\in(0,1)\) its unique nearest integer is \(9\), so the two scores are
\[
 \ell(u,x)=20+u+x,\qquad
 d(u,x)=\frac{(11+u)(11+x)}{20+u+x}.                                    \tag{4}
\]
Both functions are increasing separately in \(u,x\). For example
\(\partial d/\partial x=(11+u)(9+u)/(20+u+x)^2>0\), and the other derivative follows by symmetry. Thus a modest increase in the sum \(u+x\) combined with a different split can rank two markers oppositely for the two scores. Here is a fixed rational certificate, including room for encoding either input in a whole tail cylinder.

For a string of positive digits \(b\) write \(I(b)\) for the closed interval of zero-integer-part continued fractions that start with \(b\), allowing the fractional tail after \(b\) anywhere in \([0,1]\). The endpoints follow by applying the map \(t\mapsto 1/(a+t)\) for each digit from right to left to \(0,1\). Use the following four length-18 intervals (the exponent notation denotes a repeated digit):
\[
\begin{array}{c|c|c}
& b & I(b)\\ \hline
U_1 &2\,1^{17}&[2584/6765,\;4181/10946]\\
U_2 &2\,2\,1^{16}&[4181/9959,\;6765/16114]\\
X_1 &1^7\,2\,1^{10}&[3741/6050,\;6053/9789]\\
X_2 &1\,1\,2\,1^{15}&[3571/6155,\;5778/9959].
\end{array}
\]
Put \(U_i^\pm=\min/\max U_i\) and similarly \(X_i^\pm\). In these exact rational intervals the differences have lower bounds
\[
\begin{split}
 \ell(U_1^-,X_1^-)-\ell(U_2^+,X_2^+)
     &=\frac{9347734702}{29855172610725}>\frac1{4000},\\
 d(U_2^-,X_2^-)-d(U_1^+,X_1^+)
     &=\frac{101914382698233}{362070081676262986}>\frac1{4000}.
\end{split}                                                            \tag{5}
\]
Monotonicity then proves that every marker with the first pair of cylinders has larger Lagrange score than every marker with the second, while every second kind has larger dispersion score than every first kind. The numerical checks are just the displayed endpoint arithmetic; they can also be regenerated by the two maps \(t\mapsto 1/(1+t)\), \(t\mapsto 1/(2+t)\).

Fix \(u_1=[0;2,\overline{1}]\) and \(u_2=[0;2,2,\overline{1}]\) for the backward limiting tails. For \(i=1,2\), let \(b_i\) be the length-18 string of \(X_i\) in the table, and define \(T_i(t)\) by applying its eighteen maps from right to left to \(t\). Then \(T_i\) maps \([0,1]\) onto \(X_i\), is strictly increasing (even length), and has a computable inverse there, since it is a fixed fractional linear transformation with nonzero determinant. Take two streams of finite binary words \(w_{i,n}\) of lengths \(m_{i,n}\to\infty\). Instead of (2), alternate the blocks of modes \(i=1,2\) at each \(n\) as
\[
 \operatorname{rev}(\text{first }m_{i,n}\text{ digits of }u_i)
   \;\;20\;\;b_i\;\;c_1(w_{i,n})\cdots c_{m_{i,n}}(w_{i,n})
   \;\;1^{m_{i,n}} .                                                    \tag{6}
\]
The pre-marker tail converges to \(u_i\) along mode \(i\). Its first eighteen digits belong to the indicated \(U_i\) as soon as \(m_{i,n}\ge18\), and the marker's fractional right tail lies in \(X_i\) for every such block. By the same common-prefix bounds as in Section 4, the right tail differs by \(o(1)\) from \(T_i(\Xi(w_{i,n}0^\infty))\). Both modes lie above all nonmarker scores as before. Let \(\xi_i=\limsup_n\Xi(w_{i,n}0^\infty)\). Equations (4)–(5), continuity and monotonicity give the separate exact formulas
\[
 L(\alpha)=\ell(u_1,T_1(\xi_1)),\qquad
 D(\alpha)=d(u_2,T_2(\xi_2)).                                           \tag{7}
\]
The first right-hand side is strictly increasing and computably invertible in \(\xi_1\). The second is also: \(d(u_2,x)\) is strictly increasing with a positive explicit derivative bound on \([0,1]\) and \(T_2\) is invertible. Thus the packing output recovers \(\xi_1\) with no need for the other measure, while the Hausdorff output recovers \(\xi_2\) without the packing output. Each, in turn, is computable from its own \(\xi_i\) alone. Using the rational input words of Section 5 in the two modes and applying \(B\circ\Xi^{-1}\) after inversion proves the two-stream assertion of the theorem. Neither postprocessor needs either original stream or a name of the input set.

Likewise use two independent event enumerations from Section 6, one producing the characteristic-sequence limsup for an arbitrary \(\Pi^0_2\) set \(S_P\) in mode 1, and the other for \(S_H\) in mode 2. The resulting computable set has
\[
    \deg_T P(K_\alpha)=\deg_T S_P,\qquad
    \deg_T H(K_\alpha)=\deg_T S_H .
\]
Both enumerations are effective with no oracle for either set; even highly irregular output rates do not matter when alternating the successive words, because each enumeration has infinitely many emissions. This proves the independent degree classification, with the degree of the pair equal to the join of the two specified degrees. The same construction can make one exact measure computable and the other degree \(\mathbf 0''\), in either order.

## 8. Scope

The logarithmic gauge, ambient normalization, exponential weight ratio and three-digit alphabet are fixed. The result concerns ordinary exact real numerical masses from a compact-set name, not effective Hausdorff dimension, a finite arithmetic formula, or a generic estimate about arbitrary compact sets. In particular the computable natural probabilities on these very same instances do not supply an effective normalization of the exact gauge measures. The two reductions use the special geometry only through (1) and the width-labelled gap order; the order encoding and the event-stream argument are purely scalar.
