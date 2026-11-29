# Sharp commutation-graph boundary for homogeneous random bursts

Independently enabled emissions can be identifiable even when each emission is an arbitrary distribution on words of one length. This does not extend to an arbitrary mix of order and commutation. We give the exact graph boundary, with three-letter counterexamples for every mixed graph, and a deterministic sparse recognition algorithm at the fully commutative endpoint.

## 1. Model and statements

Let \(A\) be a finite alphabet with a symmetric irreflexive independence relation \(I\); a pair of different letters in \(I\) commutes, and every other pair is dependent. Write \(\mathcal T\) for the resulting trace monoid. Its algebra has a basis indexed by traces; multiplication concatenates and collects equal traces, and grading is by length.

A homogeneous optional burst is specified by a nonzero nonnegative homogeneous polynomial \(H\) of positive degree. Its empty-normalized factor is \(1+H\). In probabilistic terms its odds are the sum of the coefficients of \(H\), and when it fires its probability distribution is \(H\) divided by that sum. In an ordered product the normalized probability law is obtained by dividing by its total coefficient sum. Equal law is equivalent to equality of the products normalized at their empty coefficients.

**Graph dichotomy.** Every law representable by finite products of such factors is identifiable up to adjacent swaps of commuting factors if and only if the independence graph has no edges or is complete. When the graph has both an independent pair and a dependent pair, there are two two-factor representations of the same law with different unordered multisets of factors. They use just three letters, all four conditional laws have the same length, and that length is at most three. The criterion includes the one-letter and empty cases.

**Commutative recognition.** When all letters commute, a tabulated finite nonnegative law over a given real number field \(K\) can be recognized in deterministic bit time polynomial in the input size and its numerical maximum length \(L\). It returns all \(H\)'s as a multiset, with coefficients described in real algebraic extensions of \(K\) of polynomial degree and height. With explicit words or unary total degree, this is polynomial in the input size. The alphabet size can vary. There is no claim of polynomial time for sparse exponents of exponentially large numerical length or for an arbitrary compressed circuit input. The free endpoint and its stronger compressed theorem are the fixed dependency [F].

A mixed graph's failure of uniqueness does not itself imply any complexity bound for recognizing law membership there. The result also does not contradict uniqueness for a factor that emits one *deterministic* trace when it fires: the mixed-graph witnesses use genuine non-point-mass factors.

## 2. A complete structural boundary

When no letters commute, the exact free homogeneous burst theorem [F] gives the claimed uniqueness up to commuting swaps.

When all letters commute, write the variables \(x_a\) for the letters. Suppose
\[
                  \prod_i (1+H_i(x))=\prod_j(1+G_j(x)).
\]
For every real vector \(t\) with strictly positive coordinates, specialize \(x_a=t_a Z\). Homogeneity gives positive scalar binomials \(1+H_i(t)Z^{\deg H_i}\) and \(1+G_j(t)Z^{\deg G_j}\). Positive scalar binomial products have unique lists of pairs (degree, odds): remove equal factors; among the remaining factors take a largest step \(s\). Its first positive-angle root \(q^{-1/s} e^{i\pi/s}\) is not a root of any smaller step and distinguishes odds by radius among factors of that step, a contradiction if its factor is unmatched. Hence for every degree \(s\) and strictly positive \(t\) the multisets of values \(H_i(t)\), \(G_j(t)\) of this degree agree. In particular
\[
        \prod_{\deg H_i=s}(Y-H_i(x))
             =\prod_{\deg G_j=s}(Y-G_j(x))
\]
as polynomials: compare coefficients in \(Y\) on the open positive orthant. Their linear factors in \(Y\) are unique over the fraction field in \(x\), so the actual homogeneous \(H_i,G_j\) agree as multisets. This argument proves uniqueness for all real coefficients satisfying the signs, not only algebraic coefficients.

For a mixed graph, there is a triple with at least one independent pair and at least one dependent pair. Indeed, start with an independent pair. If some third vertex fails to be independent of both, there is such a triple. Otherwise take any dependent pair outside that initial pair; with either initial vertex this gives such a triple. There are two possible induced cases up to renaming.

* If \(a,b\) are independent and \(c\) depends on both, take the length-three traces
\[
                     X=acb,\qquad V=bca,\qquad Z=aca .
\]
Then \(ZV=acabca\) and \(XZ=acbaca\) are the same trace by swapping the central \(a,b\). But \(X\ne V\): retaining only the dependent letters \(a,c\) distinguishes \(ac\) and \(ca\).
* If \(b\) is independent of both \(a,c\), and \(a,c\) are dependent, take length-two traces
\[
                     X=ac,\qquad V=ca,\qquad Z=ab .
\]
Then \(ZV=abca\) and \(XZ=acab\) are the same trace because \(b\) can slide across \(a,c\). Again \(X\ne V\) by the dependent-pair projection.

In both cases the identity is
\[
                   (1+X)(1+V+Z)=(1+X+Z)(1+V),                       \tag{1}
\]
since their only different quadratic terms would be \(XZ\) and \(ZV\). Each side has one factor of odds 1 and one of odds 2, and the conditional emissions have fixed common length. Their total coefficient sum is 6 on both sides. The sole odds-1 factor is \(1+X\) on one side and \(1+V\) on the other; hence no permutation of factors can account for the identity. The original larger alphabet cannot identify \(X,V\), since the distinguishing dependent-pair projection is still well defined. This completes the graph dichotomy.

## 3. Deterministic support tags at the commutative endpoint

Normalize the given sparse observation \(P(x)\) by its empty coefficient (reject if that coefficient is zero). The identity polynomial needs no factors. In every genuine factorization each support exponent \(\alpha\) of every \(H_i\) belongs to the support \(S\) of \(P\): choosing this term and the constants of all other factors contributes a positive amount, and there is no cancellation. Let \(N=|S|\) and \(L=\max_{\alpha\in S}|\alpha|_1\). A genuine factorization has at most \(L\) factors and every exponent in a factor has length at most \(L\), because degrees add under multiplication.

Choose positive integer weights \(w_a\) such that \(e(\alpha)=w\cdot\alpha\) is injective on \(S\), with each weight at most \(1+\binom N2\). To do so order the coordinates, and assign weights in that order. For a pair of distinct exponents charge their noncollision condition to their last differing coordinate. At that point the equation imposing equality is a nonconstant linear equation in the one unknown weight; later coordinates cancel. There are at most \(\binom N2\) forbidden choices at each step, so the asserted range suffices and can be searched deterministically. Put \(M=\max_{\alpha\in S} e(\alpha)=O(LN^2)\). This is an injective compression only of a known support, not a substitution presumed injective on all polynomials of degree \(L\).

Make the substitution
\[
  x_a=T^{w_a} Z,\qquad P^\dagger(T,Z)
       =\sum_{\alpha\in S} P_\alpha T^{e(\alpha)} Z^{|\alpha|_1}.
\]
For a true degree-\(s_i\) factor \(H_i\), write its tagged odds
\[
  h_i(T)=\sum_{\alpha\in\operatorname{supp}H_i} (H_i)_\alpha\,T^{e(\alpha)},
  \qquad H_i^\dagger(T,Z)=h_i(T) Z^{s_i}.
\]
Every \(h_i\) then has numerical degree at most \(M\) and is strictly positive at every positive \(T\).

At \(LM+1\) distinct positive integers \(t\), run the fixed exact scalar positive binomial recognition algorithm [S] on the dense degree-at-most-\(L\) polynomial \(P^\dagger(t,Z)\). A negative answer rules out a true decomposition. The algorithm lists \((s_i,h_i(t))\), including multiplicities; at a true input the lists obtained in each degree have constant cardinalities. Reject if those cardinalities vary. It is not necessary to pair individual roots from different samples, and values can collide at a sample.

For each sample and each step \(s\), the recovered scalar odds of that step are stable by conjugation over \(K\), with multiplicity. We use this part of the scalar theorem: its representation is a collection of \(K\)-orbits of positive real roots and steps, verified by products of the corresponding univariate norm blocks. Thus the polynomial
\[
                        B_{s,t}(Y)=\prod_{i:s_i=s}(Y-h_i(t))
\]
is obtained over \(K\) by multiplying the irreducible odds polynomials with their multiplicities, without a compositum. Interpolate its coefficients in \(t\) to form \(B_s(T,Y)\in K[T,Y]\) at degree at most \(LM\). If the input is valid, it is exactly
\[
                        B_s(T,Y)=\prod_{i:s_i=s}(Y-h_i(T)).           \tag{2}
\]
Indeed each coefficient in the true right side has degree at most \(LM\) and agrees on the full interpolation grid by scalar uniqueness. This also proves that the a priori real coefficients of each \(h_i\) are algebraic: its values at more than \(M\) sample points are real algebraic, so its coefficients are finite rational linear combinations of them. The algorithm will not form the extension containing all those values.

All dimensions and coefficient heights used so far are polynomial. In particular \(t\) has polynomial magnitude, powers to exponents at most \(M\) have polynomial logarithmic height, and the scalar factoring, root tests and normalized products are bounded-degree computations over the supplied \(K\). Dense interpolation at \(LM+1\) small integers has polynomial bit complexity, for example by the explicit Vandermonde system and determinant bounds.

## 4. Lift one distinct polynomial root at a time

For each nonempty degree group take the monic squarefree part \(B^{\rm sf}_s\) in \(Y\) over \(K(T)\), using a gcd with the derivative. Its coefficients lie in \(K[T]\): the roots of the original monic \(B_s\) are integral over \(K[T]\), so the coefficients of their squarefree product are integral and lie in \(K(T)\); the polynomial ring \(K[T]\) is integrally closed. Standard dense gcd with subresultants, or the associated finite coefficient linear systems over polynomial ratios, has polynomial degree and height bounds here. In particular its discriminant in \(Y\) is a nonzero polynomial in \(T\) of polynomial degree. Choose a positive integer \(t_0\) that avoids its zeros, by checking a grid longer than its degree. One can treat each degree group separately.

Factor \(B^{\rm sf}_s(t_0,Y)\) over the supplied number field, deterministically. Require that all of its roots in the chosen real embedding of \(K\) are real and positive (otherwise an actual (2) is impossible). For a monic irreducible factor \(g\) use the individual field \(E=K[a]=K[Y]/(g)\), with all its real embeddings above the chosen embedding given by the individual ordered roots of \(g\). There is a unique formal solution with \(h(t_0)=a\) to
\[
                             B^{\rm sf}_s(T,h(T))=0,
\]
because the derivative in \(Y\) at \((t_0,a)\) is a unit in \(E\). Compute this solution through order \(M\) in \(T-t_0\) by coefficient comparison: the next coefficient enters linearly with that derivative. Read the truncated series as a polynomial \(h(T)\). Verify the displayed identity as a polynomial, not only to the truncated order. If it fails, reject. If (2) was genuine, each simple specialized root arose from a polynomial \(h_i\) of degree at most \(M\), so the formal uniqueness makes this procedure recover it, not an unrelated branch. In an invalid input the verified branches are still exact actual roots of the inferred \(B^{\rm sf}_s\).

For completeness the truncated formal lifts have polynomial bit height, including on subsequently rejected inputs. Write \(U=T-t_0,\ V=h-a\) and Taylor-expand the equation in \(E[U,V]\):
\[
                   b V+\sum_{(i,j)\notin\{(0,0),(0,1)\}}
                                       c_{ij}U^i V^j=0,\qquad b\ne0 .
\]
The coefficient recursion for \(V=-b^{-1}\sum c_{ij}U^i V^j\) can be expanded by rooted ordered trees. Each node has \(j\) children and contributes \(i\) to the degree in \(U\). Nodes with \(i=0\) have at least two children, whereas leaves have \(i\ge1\). In degree \(n\) at most \(n\) nodes have positive \(i\), and the number of remaining branching nodes is at most the number of leaves minus one. Hence each term uses at most \(2n-1\) coefficients \(-c_{ij}/b\). Their common denominators can be raised to \(2n-1\), their coordinate multiplications in the fixed extension \(E\) have polynomial logarithmic bounds, and the number of such trees and coefficient labels has logarithm polynomial in \(n\) and the dense input size. This bounds each intermediate coefficient. Coefficient comparison uses polynomially many finite polynomial operations in degrees at most a polynomial in \(M,L\); it does not enumerate trees.

Determine the multiplicity of each verified \(h\) by exact division by \(Y-h(T)\) in \(B_s(T,Y)\) over \(E[T,Y]\), and check that the required number of roots with multiplicities is accounted for. Conjugates of \(a\) give distinct branches at \(t_0\), with the same multiplicity among one \(g\)-orbit. A branch must have nonzero coefficients only at tags \(e(\alpha)\) for \(\alpha\in S\) of total degree \(s\). Decode those tags into a polynomial \(H\) over \(E\). Require coefficientwise nonnegativity for every real embedding of \(E\) above the given embedding of \(K\). A nonzero coefficient stays nonzero under conjugacy, so all conjugates have the same support; after checking signs, every nonzero coefficient is strictly positive. The root value at \(t_0\) ensures that \(H\ne0\). Standard exact real isolation and sign tests in a supplied power-basis extension apply, with extension degree bounded by \(L\). This supplies concrete algebraic descriptions of the candidate \(H\)'s, separately per orbit.

## 5. Verify the product, not just the tagged observation

The tag \(e\) is injective on \(S\) but not necessarily on terms that arise in a false candidate product. It is essential to check that no unwanted term is hidden by the tag. For a candidate orbit of degree \([E:K]\) and multiplicity \(m\) we know the exact support of all its conjugate \(H\)'s. Because all coefficients in all factors are nonnegative, the support of their full product is the iterated Minkowski sum of their supports with the origin added for each factor. Compute these supports iteratively with cap \(N\), and reject if any exponent appears outside \(S\): subsequent factors with constant 1 cannot remove it, and no coefficient can cancel. For example, under weights \((1,2,3)\) the candidate \((1+x)(1+z)\) matches both tags of \(1+x+z+y^2\), even though \(xz\) is not in its support. This is ruled out by the support check. Checking exact support containment is polynomial time, since there are at most \(L\) factors and at most \(N\) terms per candidate, with each intermediate support stopped at the cap. The test may be applied independently of expanding any coefficients. In particular all comparisons of degree and coefficient height are now in the bounded regime.

Then compute for each orbit
\[
                \operatorname{Norm}_{E/K}(1+h(T))^m\in K[T].
\]
The norm is the determinant of multiplication by \(1+h(T)\) on the \(K\)-basis of \(E\), extended by \(T\); it can be computed by dense polynomial arithmetic, or by univariate interpolation at a degree bound \([E:K]\deg h\). Multiply the norms and compare exactly with \(P^\dagger(T,1)\). Their degrees and heights are polynomial. The verified candidate's multivariate support lies in \(S\); there the tag is injective, so this equality implies equality of the actual multivariate polynomials. This certifies the genuine positive factorization. On a valid input each step has just been proved necessary, so the algorithm cannot falsely reject. Exact verification avoids any assumption that a matching set of a few tagged surrogate products suffices by itself.

The positive commutative specialization, support tagging, grouped interpolation and simple-root lift together prove the stated endpoint result. This is not general sparse polynomial factorization: the proof crucially uses known support containment for *positive* factors, a one-variable characterization of positive homogeneous binomials, and the known highest numerical degree bound. Mixed graphs may have genuinely distinct fibres even with degrees two or three, by (1).
