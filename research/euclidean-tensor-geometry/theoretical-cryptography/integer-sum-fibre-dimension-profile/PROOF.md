# Integer-sum observations: a dimension–entropy formula for the typical fibre

All logarithms are natural. Let \(S\subset\mathbb Z^d\) be a fixed finite alphabet of distinct vectors, let \(p\) be a probability on \(S\), and write \(D=(S-S)\setminus\{0\}\). Let \(\mathcal L=\{\operatorname{span}_{\mathbb R}E:E\subseteq D\}\), including \(0\), and \(L=\operatorname{span}D\). For a subspace \(V\), write \(\pi_V(a)=a+V\) and put
\[
 h_p(V)=H_p(X\mid\pi_V X),\qquad
 f_{p,c}(V)=h_p(V)-\frac c2\dim V,\qquad
 \Phi_{p,c}(U)=\max_{V\in\mathcal L,\ V\subseteq U} f_{p,c}(V).
\]
The zero subspace is always an option, giving a nonnegative maximum. Coefficients and observations below are over the integers, not over a finite ring. We study abstract finite-alphabet sums. There are no real systems, unknown prime factors, hidden labels taken from actual objects, or computational-security conclusions.

For each \(n\), let \(p_n\to p\) be an \(n\)-type on \(S\), and let \(X\) be a uniform word with type \(p_n\), independent of the measurement matrix \(A\). For \(x\in S^n\) and \(U\in\mathcal L\), write
\[
 Z_U(A,x)=\#\{y:\text{\(y\) has type \(p_n\)},\ Ay=Ax,\ 
                      y_i-x_i\in U\ (1\le i\le n)\}.
\]
Thus \(Z_U\) is the fibre size when the coordinatewise quotient \(\pi_U x\) is also known. Matrix multiplication applies each row to all \(d\) coordinates using the same scalar coefficients.

**Theorem 1 (local and full fibre laws).** Let \(A\) be an \(m=m_n\) by \(n\) matrix of independent Bernoulli entries of mean \(\theta_n\in(0,1)\). Write \(\tau_n=\min(\theta_n,1-\theta_n)\), assume \(\log(n\tau_n)/\log n\to\gamma\in(0,1]\), and suppose \(m\log(n\tau_n)/n\to c\in[0,\infty)\). Then, simultaneously for all \(U\in\mathcal L\),
\[
               \frac{1}{n}\log Z_U(A,X)\ \longrightarrow\ \Phi_{p,c}(U)       \tag{1}
\]
in probability and in \(L^1\). The same lower bound (probability tending to one for every fixed tolerance) holds uniformly over **all deterministic nonadaptive binary matrices** whose rows have at most \(k_n\) ones or at most \(k_n\) zeroes each, where \(\log(k_n+1)/\log(n\tau_n)\to1\) (the side may be chosen per row). For \(\gamma=1\), one may simply take \(k_n=n\), admitting all binary matrices. More generally the deterministic statement stands on its own for any \(1\le k_n\le n\) with \(\liminf\log(k_n+1)/\log n>0\) and \(m\log(k_n+1)/n\to c\). If for every nonzero \(V\subseteq U\) in \(\mathcal L\) one has \(h_p(V)<c\dim(V)/2\), then \(Z_U=1\) with probability tending to one for Bernoulli \(A\). If any \(h_p(V)>c\dim(V)/2\) in this interval, \(Z_U\) is exponential with probability tending to one for every deterministic design in the stated class, uniformly in the design; every decoder for \(X\) given this quotient and type has success tending to zero. No assertion of exact uniqueness is made at equality. Empty sets of nonzero subspaces cause no issue: when \(U=0\), \(Z_U=1\) identically.

**Theorem 2 (canonical subspaces and residual uncertainty).** For each \(U\), the optimal subspaces of \(f_{p,c}\) in \(\mathcal L\cap[0,U]\) have a unique greatest member \(M_c(U)\), and \(c\mapsto M_c(U)\) is decreasing under inclusion. Except at finitely many nonnegative \(c\) where the piecewise-linear envelope changes slope (and allowing \(c=0\) as an exception), the maximizer is unique. The limiting conditional Shannon entropy of the coordinatewise quotient is
\[
 \frac1n H(\pi_U X\mid A,AX,\operatorname{type}(X))\ \longrightarrow\
                    \Phi_{p,c}(L)-\Phi_{p,c}(U).                           \tag{2}
\]
For i.i.d. \(p\) words instead, (2) holds both with and without revealing the type. In that model the same strict exact uniqueness threshold holds among words of a deterministic typical composition class (with all sufficiently typical types allowed), for the finite-family observation model \((A,AX,\pi_U X)\). This is statistical identifiability, not a polynomial-time decoder.

If \(X'\) is a fresh draw from the posterior of \(X\) given \((A,AX,\operatorname{type}(X))\), then, the proportion of coordinates in which \(\pi_{M_c(L)}X'_i\ne\pi_{M_c(L)}X_i\) tends to zero in probability. For \(c>0\) off the finitely many walls and any \(U\) not containing \(M_c(L)\), every estimator of \(\pi_U X\) from these data has a normalized expected Hamming error bounded away from zero. This last assertion concerns the quotient words, not a lower bound on exact computational complexity.

## 1. The finite geometry of frequent differences

Given two words \(x,y\) on \(S\), use the empirical pair law \(q(a,b)=n^{-1}\#\{i:x_i=a,y_i=b\}\). Set \(b_n=\max(1,\lfloor n/(\log n)^2\rfloor)\) for large \(n\). For each nonzero difference \(v=y_i-x_i\) count its occurrences. Define the frequent subspace \(V\) to be spanned by differences occurring at least \(b_n\) times. Then
\[
   \#\{i:y_i-x_i\notin V\}<|D|b_n,\qquad V\subseteq U
                        \quad\text{if }y_i-x_i\in U\text{ for all }i.      \tag{3}
\]
For fixed \(x\) and an empirical pair law \(q\), the number of choices of \(y\) is a product of multinomial coefficients and is at most \(\exp(nH_q(Y\mid X))\). This follows within each \(x\)-class by evaluating the probability of that count vector under the corresponding empirical conditional distribution, whose total probability is at most one. The number of pair laws is at most \((n+1)^{|S|^2}\). If the two words have type \(p_n\), then
\[
 H_q(Y\mid X)\le H_q(Y\mid\pi_V X)
 \le h_{p_n}(V)+H_q(\pi_VY\mid\pi_VX)
 \le h_{p_n}(V)+\varepsilon_n,\qquad\varepsilon_n\longrightarrow0.         \tag{4}
\]
The last estimate is uniform over all pair laws, by (3): indicate the disagreement first, at cost at most the binary entropy of \(|D|b_n/n\) for large \(n\), and then encode the quotient class when it disagrees at cost at most \(\log |S|\). In the first inequality, conditioning on \(X\) can only reduce entropy. The second inequality expands using \(\pi_VY\) and drops extra conditioning. The same bound holds with the **candidate's** type on the right for nonconstant typical compositions. Because \(\mathcal L\) is finite, entropy continuity makes all of these estimates uniform as the candidate type approaches \(p\).

For \(V\ne0\) with \(r=\dim V\), choose \(r\) linearly independent frequent differences \(v_1,\ldots,v_r\) and exactly \(b_n\) distinct indices of each. In a Bernoulli row, expose every entry outside these index sets. The remaining sum is \(\sum_{j=1}^r v_j B_j\) with independent \(\operatorname{Bin}(b_n,\theta_n)\) scalars \(B_j\). Since the vectors are independent, hitting **any** specified vector then requires at most one tuple of binomial counts. For general \(\theta\), the maximum binomial atom is at most \(C/\sqrt{b\theta(1-\theta)}\) for an absolute \(C\): use Fourier inversion, bound \(|1-\theta+\theta e^{it}|^b\le \exp(-2b\theta(1-\theta)\sin^2(t/2))\), and integrate its Gaussian upper bound on \([-\pi,\pi]\). Thus
\[
 \Pr[Ay=Ax]\le \bigl(C^r(b_n\theta_n(1-\theta_n))^{-r/2}\bigr)^m
                =\exp\bigl(-nr c/2+o(n)\bigr).                           \tag{5}
\]
Here \(\log(b_n\theta_n(1-\theta_n))=\log(n\tau_n)-O(\log\log n)\), and \(m=O(n/\log n)\). This upper bound is uniform in the word pair, also when \(c=0\). No local limit assumption or aperiodicity over the ambient integer lattice is needed.

When \(V=0\), (3) bounds the support of \(y-x\) by \(|D|b_n\); the number of such candidates is bounded by \(\sum_{j\le |D|b_n}\binom nj(|S|-1)^j\), whose logarithm is \(O(n\log\log n/(\log n)^2)=o(n/\log n)\), by the binary entropy bound. This is enough when \(c=0\). When \(c>0\), a candidate with \(j>0\) changed coordinates admits a direction repeated at \(k\ge j/|D|\) positions. Expose the other entries. The maximum atom of \(\operatorname{Bin}(k,\tau_n)\) is at most \(1-a\min(1,k\tau_n)\) for an absolute \(a>0\), and complementation gives the same bound for \(\theta_n\). For \(k\tau_n\le1\) this follows from the atoms at zero and one, each of size at least \(e^{-2}k\tau_n\), since \(\tau_n\le1/2\); for \(k\tau_n>1\) keep only \(\lceil(2\tau_n)^{-1}\rceil\le k\) independent trials and condition on the others. Therefore the collision probability over \(m\) rows is at most \(\exp[-a' m\min(1,j\tau_n)]\), with \(a'\) depending only on \(D\). For \(j\tau_n\le1\), the log number of candidates with that \(j\) is at most \(j\log(e n\max(1,|S|-1))\), and \(m\tau_n/\log n\to\infty\). The total of these collision bounds is consequently \(o(1)\) by a geometric series. For \(j\tau_n>1\), use the bound \(\exp(-a'm)\) times the entire \(V=0\) candidate count, also \(o(1)\). Thus the sparse differences do not obstruct uniqueness. If \(D\) is empty there are no distinct candidates.

## 2. Upper bound on the typical fibre and exact identification

For fixed \(x\) of type \(p_n\), let \(N_V(A,x)\) count colliding words with frequent subspace \(V\); set aside the planted word if desired. By (4)–(5), for \(V\ne0\),
\[
                    \mathbb E_A N_V(A,x)
                    \le \exp\{n(f_{p,c}(V)+o(1))\}.                      \tag{6}
\]
The bound is uniform in \(x\). Include the \(V=0\) subexponential term and sum over \(V\subseteq U\). Markov's inequality gives the upper probability bound in (1), at every fixed positive tolerance. Because \(\log Z_U\in[0,n\log |S|]\), this and the lower bound proved next give \(L^1\) convergence. If all nonzero \(f_{p,c}(V)\) in \([0,U]\) are strictly negative, a union bound on expected colliding competitors in (6) and the separate sparse estimate prove \(Z_U=1\) with high probability. If \(U\ne0\) this strict hypothesis forces \(c>0\). The proof with a common vanishing tolerance for empirical compositions shows the i.i.d. version: select the unique competing typical word when it exists, where e.g. the types within \(n^{-1/4}\) of \(p\) are the accepted types. Conditional-profile entropy is independent of this decoder's complexity.

## 3. Lower bound by counting only concentration-scale outputs

Fix \(V\in\mathcal L\) with \(V\subseteq U\). Give the verifier the exact word \(z=\pi_V X\) and the type. Conditional on \(z\), the input is uniform on a product of multinomial classes, permuting the specified symbols independently within each quotient stratum. The total number \(T(z)\) of these words satisfies, uniformly in compatible \(z\),
\[
                  \log T(z)=n h_{p_n}(V)+O_{|S|}(\log(n+1)).            \tag{7}
\]
Indeed the stratum counts are already fixed by the overall type; Stirling or elementary type-class bounds give (7), including zero counts.

For any specified binary row of \(A\), calculate on its shorter side (the vector sum of all letters is known from the type). For each ambient coordinate reveal the permuted labelled copies in its at most \(k_n\) selected positions, within each stratum independently. Any two choices of the next copy have coupled continuations by a single transposition, altering the selected sum by at most \(2\max_{a\in S}\|a\|_\infty\). The conditional expectation of the shorter-side sum has therefore a Doob martingale of at most \(k_n\) increments bounded by that constant. The exponential martingale inequality shows that the row sum is within \(R_n=\lceil \sqrt{k_n}\log(n+2)\rceil\) of its conditional mean except with probability \(\exp(-\Omega((\log n)^2))\). If the row is constant or all coordinates vanish the bound is trivial. A union bound over \(dm=O(n)\) coordinates gives failure \(o(1)\), uniform in \(z\) and the allowed deterministic \(A\). For the independent Bernoulli model, the count of the minority symbol per row has law \(\operatorname{Bin}(n,\tau_n)\), and all such counts are at most \(k_n=\min(n,\lceil 2n\tau_n\rceil)\) with probability \(1-o(1)\), by the exponential binomial tail and \(n\tau_n=n^{\gamma+o(1)}\). The logarithm of this \(k_n\) is asymptotic to \(\log(n\tau_n)\).

For each row, its quotient modulo \(V\) is fixed by \(z\). Choose \(r=\dim V\) coordinate axes whose projection is injective on \(V\); such axes exist by a nonzero minor. Each compatible output lying in the above concentration box therefore has at most \((2R_n+2)^r\) possibilities per row. Consequently at most \(B=(2R_n+2)^{rm}\) complete outputs in this box are possible. Define \(Z_V\) in this conditional model, counting all words mapping to their row output. The number of compatible words having typical row output and lying in a fibre of size at most \(T(z)e^{-u}/B\) is at most \(T(z)e^{-u}\). Thus with probability at least \(1-e^{-u}-o(1)\),
\[
             \log Z_U(A,X)\ge \log Z_V(A,X)
             \ge n h_{p_n}(V)-rm\log(2R_n+2)-O(\log(n+1))-u.             \tag{8}
\]
Here \(\log(2R_n+2)=\tfrac12\log(k_n+1)+O(\log\log n)\). Choose \(u=\sqrt n\), maximize over the finite set of \(V\subseteq U\) and take a finite union in \(U\). The lower half of (1) follows, uniformly for deterministic matrices; the same bound applies after averaging independent random matrices. Given \(A,AX,\pi_U X,\operatorname{type}(X)\), the input is uniform on its size-\(Z_U\) fibre. If this size tends to infinity in probability, any exact decoder's unconditional success is at most \(\mathbb E[1/Z_U]\to0\). This argument does not assume independence across output coordinates after conditioning or apply to adaptively selected rows.

## 4. A nested family of determining subspaces

On \(\mathcal L\) the join is \(V+W\) and the meet is \(V\land W=\operatorname{span}(D\cap V\cap W)\). The latter gives exactly the same partition on \(S\) as the true intersection. The two quotient labels \(\pi_V X,\pi_W X\) jointly determine, and are determined by, \(\pi_{V\land W}X\). Their common deterministic function \(\pi_{V+W}X\) has entropy at most their mutual information. Hence
\[
 H(\pi_VX)+H(\pi_WX)\ge H(\pi_{V\land W}X)+H(\pi_{V+W}X).
\]
Subtract from \(2H(X)\) to get supermodularity of \(h_p\). Also \(\dim(V\land W)+\dim(V+W)\le\dim V+\dim W\). For \(c\ge0\), \(f_{p,c}\) is therefore supermodular on each interval \([0,U]\), with a join-closed optimizing family and a greatest member. If \(c_1<c_2\), \(V=M_{c_1}(U)\), \(W=M_{c_2}(U)\), supermodularity and \(\dim (V\land W)\le\dim W\) give
\[
 f_{p,c_1}(V)+f_{p,c_2}(W)
       \le f_{p,c_1}(V+W)+f_{p,c_2}(V\land W).
\]
The right side cannot exceed the optimizing left side. In particular \(V+W\) also maximizes at \(c_1\), so \(W\subseteq V\). Where the finite upper envelope has a unique slope, all maximizers have the same rank; two distinct ones would have a join of strictly greater rank also maximizing. That proves uniqueness away from the walls.

For the entropy formula, set \(T=\operatorname{type}(X)\). Given \((A,AX,T)\), \(X\) is uniform on its full compatible fibre, and conditional on a quotient the corresponding smaller fibre is uniform as well. The chain rule therefore gives exactly
\[
 H(\pi_U X\mid A,AX,T)=\mathbb E[\log Z_L(A,X)-\log Z_U(A,X)].
\]
Equation (2) follows from (1). For i.i.d. sources the same limit after conditioning on type follows from \(p_n\to p\) in probability and the uniform estimates above, or by applying them along each sequence of types approaching \(p\) and using boundedness. Removing the type changes the entropy by at most \(\log((n+1)^{|S|})\).

To see the posterior Hamming statement, let \(M=M_c(L)\). If there are subspaces not contained in \(M\), their objective values are below \(\Phi_{p,c}(L)\) by a positive gap, because \(M\) contains all maximizers and there are finitely many subspaces. With probability tending to one, (6) and Markov bound the number of colliding words in their union by \(\exp(n(\Phi_{p,c}(L)-\epsilon))\) for some \(\epsilon>0\), whereas (8) bounds \(Z_L\) below by \(\exp(n(\Phi_{p,c}(L)-\epsilon/2))\). If the union is empty the conclusion is automatic; if its nonempty span gap is such that the first exponential is below one, Markov simply says there are no such words with high probability. All the remaining words differ from \(X\) outside \(M\) in at most \(|D|b_n=o(n)\) coordinates by (3). The posterior is uniform in the fibre, which proves the assertion. In particular, picking a value of largest posterior mass at each position gives an estimator with expected normalized Hamming error tending to zero for \(\pi_M X\), and also for any coarser quotient \(\pi_U X\), \(U\supseteq M\). The coordinatewise maximizer has no greater conditional Hamming risk than a fresh posterior sample.

Conversely, if the maximizing subspace is unique and not contained in \(U\), the right side of (2) is strictly positive. For any proposed word estimate, condition on the observed data, describe error indicators, then the corrected symbols, at mean cost at most \(n[H_{\rm bin}(\bar e)+\bar e\log |S|]\) by entropy subadditivity and concavity, where \(\bar e\) is normalized expected Hamming error. Additional decoder coins independent of the inputs may be conditioned on as well. A positive limiting conditional entropy per letter thus excludes \(\bar e\to0\). No polynomial-time computation of the posterior marginals is assumed.

## 5. Consequences and examples

1. **One-hot pooling.** For \(S=\{e_1,\ldots,e_k\}\), a span of differences \(e_i-e_j\) is exactly the sum of the zero-sum spaces on the connected components of the associated graph on \([k]\). Its rank is \(k-\#\text{components}\) and its entropy term is \(H(p)-H(\text{component masses})\). For a given rank \(r\), the smallest component-mass entropy is achieved by merging the \(r+1\) largest probabilities and leaving all others separate. To verify this, take the \(t\) largest components in any partition into \(k-r\) blocks. Their union can contain at most \(r+t\) vertices, since at least one vertex must remain in each other block. Their mass is at most the sum of the \(r+t\) largest probabilities, achieved by the proposed partition. Thus its sorted mass vector majorizes all the others and concavity of \(-x\log x\) gives the assertion. In this simplex case the exact uniqueness constant agrees with Scarlett–Cevher's known threshold, and the positive part of the typical fibre exponent agrees with the numerical expression in the annealed formula of El Alaoui et al. (a statement about \(\log\mathbb E(Z-1)\), not about the observed fibre). Here the same projection principle holds for arbitrary dependent integer-vector alphabets and all quotient profiles.

2. **Independent coordinates in any invertible integral embedding.** Suppose \(X=\sum_{i=1}^d a_i X_i\), the vectors \(a_i\in\mathbb Z^d\) are linearly independent, and the \(X_i\) are independent, each taking at least two values in a fixed finite set. Let \(H_i=H(X_i)\). If \(\dim V=r\), choose \(d-r\) coordinate directions with independent images modulo \(V\). Conditional on the others, \(\pi_VX\) is an injective function of the chosen coordinates; its entropy is thus at least their sum, at least the sum of the \(d-r\) smallest entropies. It follows that \(h_p(V)\le\) the sum of the \(r\) largest entropies, attainable by discarding their coordinate directions. Consequently \(\Phi_{p,c}(L)=\sum_i(H_i-c/2)_+\). In particular a non-coordinate line may be the final ambiguity: for \(a_1=(1,1)\), \(a_2=(1,-1)\), take \(X_1\) fair binary and \(X_2\) independently binary with mean \(1/8\). The scalar estimate \(2H(X)/\dim L\) understates the threshold \(2\log 2\). A rule using only the two displayed coordinate axes can miss the controlling line.

3. **Finite calculation of the rate.** There are at most \(\sum_{j=0}^{d}\binom{|D|}{j}\) candidate spans to enumerate before deduplication. Quotient equality among symbols is exact rational linear algebra. For fixed \(d\), the numbers of candidates and rank computations are polynomial in the size of an explicitly supplied alphabet; for rational \(p\), all affine intercepts can be approximated to prescribed additive accuracy using rational interval evaluations of the logarithm. For arbitrary \(d\) this enumeration need not be efficient. This computes the information profile, not a word satisfying the observations.
