# Covariance and spectral fluctuations of sparse fixed-size sum counts

Let two sparse subsets of a finite abelian group be chosen independently with their sizes fixed. The collection of representation counts of all group elements looks locally Poisson, but the usual independent-site comparison misses a term of the same order as the variance of an aggregate. There are two different corrections: fixing the number of pairs removes a first Poisson difference, and involutions restore a second-difference term. If only a prescribed set of output locations is used, its Fourier weights can also make the conditional covariance remain random even as the group grows. Finally, changing just one input from sampling without replacement to independent draws adds an independent Poisson displacement to the central-scale nonlinear count.

This note studies a fully specified forward sampling model. There are no keys, chosen inputs, particular security parameters, or decoding experiments. The covariance results do not provide rare-event or decoder failure probabilities.

## 1. Model and main results

For a finite abelian group \(G\) of order \(n\), let \(A,B\) be independent uniform subsets of respective sizes \(w,t\), where
\[
 a=\frac{w}{\sqrt n},\qquad b=\frac{t}{\sqrt n},\qquad
                   \lambda=ab=\frac{wt}{n}.
\]
The parameters \(a,b\) lie in a fixed compact subset of \((0,\infty)\), and may vary with \(n\). Let
\[
 C_x=|\{(u,v)\in A\times B:u+v=x\}|,\qquad
 S_{W,f}=\sum_{x\in W}f(C_x)
\]
for any deterministic \(W\subseteq G\). Write \(P_\lambda\) for a Poisson random variable, and define
\[
 D_jf=\mathbb E\!\left[\sum_{i=0}^j(-1)^{j-i}\binom ji f(P_\lambda+i)\right].
\]
For a nonzero offset \(h\) put \(W_h=|W\cap(W+h)|\), and define
\[
 \theta=|W|/n,\qquad
 \beta_W=n^{-2}\!\!\sum_{\substack{h\ne0\\2h=0}}W_h .
\]
Use unnormalized Fourier transforms \(\widehat U(\chi)=\sum_{u\in U}\chi(u)\) of indicators, and set
\[
 m_n=\frac{n-w}{n-1},\qquad
 X_W(A)=\sum_{\chi\ne1}\frac{|\widehat W(\chi)|^2}{n^2}
                     \left(\frac{|\widehat A(\chi)|^2}{w}-m_n\right).
\tag{1}
\]
All expectations in a conditional covariance below sample \(B\) after \(A\) is fixed. In particular the one-site law of \(C_x\) does not depend on \(A\): it is \(\operatorname{Hypergeom}(n,w,t)\).

**Theorem 1 (local and aggregate covariance).** Uniformly over \(G\), nonzero \(h\in G\), and real functions \(f,g\) bounded in absolute value by one,
\[
 n\operatorname{Cov}\big(f(C_0),g(C_h)\big)
   =-\lambda D_1fD_1g+
       {\bf1}_{2h=0}\frac{\lambda^2}{2}D_2fD_2g+O(n^{-1/2}).
\tag{2}
\]
For any deterministic \(W\), the conditional covariance satisfies
\[
\begin{split}
 \frac1n\operatorname{Cov}(S_{W,f},S_{W,g}\mid A)
   ={}&\theta\operatorname{Cov}\big(f(P_\lambda),g(P_\lambda)\big)\\
     &+\lambda\big(X_W(A)-\theta^2\big)D_1fD_1g
       +\beta_W\frac{\lambda^2}{2}D_2fD_2g+R_n(f,g),
\end{split}
\tag{3}
\]
where \(\mathbb E_A\sup_{\|f\|_\infty,\|g\|_\infty\le1}|R_n(f,g)|=O(n^{-1/4})\). For \(W=G\), \(X_W=0\) identically. For general \(W\), (1) has mean zero, so taking the expectation in (3) gives the unconditional covariance with the random term removed. This last observation uses the exactly deterministic conditional means.

In particular write \(O_G=\sum_{x\in G}{\bf1}_{C_x\ {\rm odd}}\) and \(\beta=(|G[2]|-1)/n\). In \(L^1\) over \(A\),
\[
 \frac{\operatorname{Var}(O_G\mid A)}{n}
   =\frac{1-(1+4\lambda)e^{-4\lambda}}4+
                    2\beta\lambda^2 e^{-4\lambda}+o(1).
\tag{4}
\]
This has the same leading covariance as allocating a fixed \(\lambda n\) pairs independently to sites when \(G\) is cyclic, since a cyclic group has at most one nonzero involution. It need not have that covariance when a positive fraction of elements are involutions. Neither statement equates the entire law of the counts to an occupancy law.

**Theorem 2 (spectral criterion and a forward limit law).** Group the nontrivial characters into conjugacy classes. Assign each class spectral weight \(\omega=|\widehat W(\chi)/n|^2\) for a real character, and \(\omega=2|\widehat W(\chi)/n|^2\) for a nonreal pair. Then \(\sum\omega=\theta(1-\theta)\). The fluctuations \(X_W\) converge to zero in \(L^2\) exactly when the maximum class weight tends to zero. More generally, along any subsequence with pointwise limits of the nonincreasing lists of real and nonreal class weights, \(X_W\) converges in distribution to
\[
           X=\sum_i \omega^{\rm r}_i(Z_i^2-1)
                       +\sum_j\omega^{\rm c}_j(E_j-1),
\tag{5}
\]
with mutually independent standard real normals \(Z_i\) and mean-one exponentials \(E_j\). The series converges in \(L^2\).

For the unbounded but linear statistic \(L_W=\sum_{x\in W}C_x\), define \(Y_n=(L_W-\lambda |W|)/\sqrt n\). For any fixed real \(u\), its conditional characteristic function satisfies
\[
 \mathbb E[e^{iuY_n}\mid A]
   =\exp\left(-\frac{u^2\lambda}{2}
          \big(m_n\theta(1-\theta)+X_W(A)\big)\right)+o_{L^1}(1).
\tag{6}
\]
Consequently, when \(\lambda\to\lambda_0>0\) and \(\theta\to\theta_0\in(0,1)\), vanishing maximum weight gives a centered normal with variance \(\lambda_0\theta_0(1-\theta_0)\). In every subsequential limit in (5), the limit law in (6) is a centered normal with random variance \(\lambda_0(\theta_0(1-\theta_0)+X)\), mixed over \(X\). It is not normal if any limiting weight is positive, by strict convexity of the Laplace transform in the variance.

For example, if \(W\) is a coset of a fixed index-\(k\) subgroup, \(k\ge2\), the annihilator supplies \(k-1\) equal nontrivial character weights before pairing. Here (5) reduces to \(k^{-2}(\chi^2_{k-1}-(k-1))\). Thus \(Y_n\) tends to a scale mixture with variance \(\lambda_0\chi^2_{k-1}/k^2\). In particular an index-two block can give a product of two independent real normals (scaled), even in cyclic groups. This is a limit for the linear count and not a central limit theorem for odd counts.

**Theorem 3 (collision correction for a with-replacement input).** Suppose \(a\to a_0>0,\ b\to b_0>0\) and let \(\lambda_0=a_0b_0\). Keep \(A\) uniform of fixed size, and draw a multiset \(B^{\rm iid}\) by \(t\) independent uniform draws. For any fixed bounded \(f\), its whole-group statistic can be coupled to the fixed-size statistic so that
\[
 \frac{S_{G,f}(A,B^{\rm iid})-S_{G,f}(A,B)}{\sqrt n}
    = a_0 \big(D_2 f\big)_{\lambda_0} J_n+o_{L^1}(1),
       \qquad J_n\ \Longrightarrow\ {\rm Poisson}(b_0^2/2),
\tag{7a}
\]
where \(J_n\) is independent of \((A,B)\). Consequently, along every subsequence with a central-scale fixed-size limit, the independent-draw statistic with the same centering has the convolution of this limit and the independent Poisson displacement in (7a). With each model centered by its own expectation, replace \(J_n\) in the limit by the centered Poisson variable. For the odd-count function the jump multiplier is \(-2a_0e^{-2\lambda_0}\). The distinct-draw covariance theorem alone does not identify the fixed-size central-scale limit for this nonlinear function.

## 2. A two-site expansion before averaging the overlaps

Put \(\epsilon=n^{-1/2}\), and for the next computation let \(z,v\) be complex variables bounded by any fixed radius. Abbreviate \(x=z-1,\ y=v-1\). For a fixed \(A\) and a nonzero offset \(h\), write \(c=|A\cap(A+h)|\). The two translates of \(A\) determining \(C_0,C_h\) have \(w-c\) exclusive coordinates each and \(c\) common coordinates. Call their bivariate probability generating function \(H_c(z,v)\), and the single-site generating function \(M(z)\). Sampling \(B\) uniformly, proposal weights on these three types are \(x,y,x+y+xy\): a chosen site in the common part contributes \(zv\) instead of \(z\) or \(v\). For the resulting list \(q_i\) (other weights zero), put
\[
 \Pi(s)=\prod_i(1+(t/n)q_i s).
\]
In an expansion over selected subsets of \(j\) proposal sites, the probability of inclusion in \(B\) is \((t)_j/(n)_j\). Thus
\[
 H_c=\sum_{j\ge0}[s^j]\Pi(s)\,
                  \frac{(t)_j}{t^j}\frac{n^j}{(n)_j}.
\tag{7}
\]
The falling factorial \((t)_j\) is zero for \(j>t\). Absolute coefficients of \(\Pi\) are bounded by \(K^j/j!\) with \(K\) depending only on the compact parameter range and the radius. The ratio in (7) is bounded by a fixed constant for \(j\le t=O(\sqrt n)\), since \((t)_j/t^j\le1\) and \(n^j/(n)_j\le e^{O(t^2/n)}\). For \(j\le \log n\), expanding elementary products gives
\[
 \frac{(t)_j}{t^j}\frac{n^j}{(n)_j}
 =1-\frac{(j)_2}{2t}+\frac{(j)_2}{2n}
             +\frac{(j)_4/8+(j)_3/3}{t^2}
             +O\big(\epsilon^3(1+j)^6\big).
\]
The coefficient of \(t^{-2}\) is the second elementary symmetric function of \(0,1,\ldots,j-1\); the \(n^{-1}\) term is from the reciprocal product. The tail beyond \(\log n\) contributes \(o(\epsilon^k)\) for any fixed \(k\). Summing therefore gives
\[
 H_c=\Pi(1)+\left(-\frac1{2t}+\frac1{2n}\right)\Pi''(1)
      +\frac1{t^2}\left(\frac{\Pi^{(4)}(1)}8+\frac{\Pi'''(1)}3\right)
      +O(\epsilon^3).
\tag{8}
\]

Here is the needed second-order coefficient, including the cancellation that determines its sign. Set
\[
\begin{array}{ll}
 L=\lambda(x+y), & B=b c\,xy,\\
 C=-a b^2(x^2+y^2)/2,&
 D=-b^2 c\big((x+y+xy)^2-x^2-y^2\big)/2,\\
 E=a b^3(x^3+y^3)/3 .
\end{array}
\]
Uniformly on \(|s|\le2\),
\[
 \log\Pi(s)=Ls+\epsilon(Bs+Cs^2)+\epsilon^2(Ds^2+Es^3)
                         +O\big(\epsilon^3(1+c)\big).
\]
Indeed this is the first three power sums of the weights and the sum of all fourth and higher terms is \(O(\epsilon^3)\). In subsequent logarithms first restrict \(c\le\epsilon^{-1/10}\), so all functions are small perturbations of the nonvanishing exponential. Inserting the derivatives of the last expansion in (8) gives
\[
 \log H_c=L+\epsilon\Big(B+C-\frac{L^2}{2b}\Big)
       +\epsilon^2\Big(D+E-\frac{C+L(B+2C)}b+\frac{L^2}2+
                       \frac{L^3}{3b^2}\Big)
       +O\big(\epsilon^3(1+c^3)\big).
\tag{9}
\]
For example, \(\Pi''(1)/\Pi(1)=L^2+\epsilon(2C+2L(B+2C))+
O(\epsilon^2(1+c^2))\), and the fourth derivative term in (8) cancels the quadratic term in the logarithm of \(H_c/\Pi(1)\). Put \(y=0\) or \(x=0\) to obtain the analogous expansions for \(M(z)\) or \(M(v)\).

Subtracting the two single-site logarithms, define the first and second coefficients \(F_1,F_2\); explicitly,
\[
\begin{split}
 F_1(c)&=b(c-a^2)xy,\\
 F_2(c)&=D-LB/b+\lambda^2xy+
                        (\lambda^2+a^3 b)xy(x+y).
\end{split}
\]
The function \(F_2(c)\) is affine in \(c\) and \(F_2(a^2)=-\lambda^2 x^2y^2/2\). To verify the latter, expand the term in \(D\) as \(2xy+2xy(x+y)+x^2y^2\). At \(c=a^2\), its first two parts cancel the \(\lambda^2\) terms, and \(-LB/b\) cancels \(a^3 bxy(x+y)\). Exponentiating (9) now gives
\[
 H_c(z,v)-M(z)M(v)=
 M(z)M(v)\left[\epsilon b(c-a^2)xy+
      \epsilon^2\left(F_2(c)+\frac{b^2(c-a^2)^2x^2y^2}2\right)\right]
   +r_c(z,v).
\tag{10}
\]
On the cutoff the remainder is \(O(\epsilon^3(1+c^3))\), uniformly on the fixed polydisc. Off the cutoff, \(H_c\) and \(M(z)M(v)\) are bounded uniformly by the absolute coefficient bound in (7), and the displayed polynomial has growth at most a fixed polynomial in \(c\). The moments of \(c\) shown next therefore give \(\mathbb E_A\sup_{|z|,|v|\le R}|r_c|=O(\epsilon^3)\) for each fixed \(R\), uniformly in the nonzero offset.

## 3. Uniform overlap estimates, including weighted global sums

For a given nonzero \(h\), set \(c_h=|A\cap(A+h)|\). Its mean is
\[
 \mu_n=n\frac{(w)_2}{(n)_2}=a^2-a\epsilon+O(\epsilon^2).
\tag{11}
\]
All fixed moments of \(c_h\) are bounded uniformly in \(h,G,n\). To prove this, consider undirected edges \(u,u+h\). They form a union of cycles when \(2h\ne0\), and a matching when \(2h=0\); multiplicity is one in the former case and two in the latter. An ordered fixed list of \(j\) edges whose distinct edges form \(k\) connected components and \(v\) vertices can be specified in \(O_j(n^k)\) ways: a starting vertex and bounded displacements in \(h\) suffice for each component. Each component uses at least two vertices, so its probability of being contained in \(A\), multiplied over all of the \(v\) vertices using the fixed-size sampling formula, is \(O_j(n^{-v/2})\). This gives an \(O_j(1)\) bound on the sum.

For the second factorial moment, two oriented edges \(u,u+h\) and \(v,v+h\) with \(u\ne v\) either have four distinct vertices, meet in a vertex, or are reverses of one another. The first class has \(n^2+O(n)\) choices and inclusion probability \((w)_4/(n)_4\); the second has \(O(n)\) choices and inclusion probability \((w)_3/(n)_3\); the third occurs exactly when \(2h=0\) and contributes \(c_h\). It follows that
\[
                  \mathbb E(c_h-a^2)^2
                     =a^2(1+{\bf1}_{2h=0})+O(\epsilon).
\tag{12}
\]

We will also use the following concentration around means. For deterministic weights \(0\le v_h\le1\), the weighted averages
\[
 n^{-1}\sum_{h\ne0}v_h c_h,\qquad
 n^{-1}\sum_{h\ne0}v_h(c_h-a^2)^2
\tag{13}
\]
differ from their expectations in \(L^1\) by \(O(n^{-1/4})\), uniformly in the weights. For single directed edges (also when restricted to involution offsets), there are at most \(n^2\) edges; among pairs of edges, there are \(O(n^3)\) sharing one vertex and \(O(n^2)\) sharing both. Corresponding inclusion probabilities for the vertex union are \(O(n^{-3/2})\) and \(O(n^{-1})\). Disjoint configurations have nonpositive covariance because their vertex inclusion indicators come from uniform sampling of fixed size. Hence the variance of the weighted single-edge sum is \(O(n^{3/2})\).

For the four-distinct-vertex contribution, describe one configuration by \((u,u+h,v,v+h)\). There are \(O(n^3)\) possible configurations. Given another configuration with one common vertex there are \(O(n^2)\) choices for its remaining parameters; with two common vertices there are \(O(n)\) choices; with at least three, \(O(1)\). Indeed fixing two positions either determines \(h\) from a full ordered edge or leaves just \(h\) as a free parameter between different edges. Any three positions include a full edge. The bounds also hold after allowing all choices of which positions coincide. For one, two, three, or four common vertices, the total overlap contribution to the variance is therefore bounded by
\[
 O(n^5n^{-7/2}+n^4n^{-3}+n^3n^{-5/2}+n^3n^{-2})
                    =O(n^{3/2}).
\]
Disjoint configurations again have nonpositive covariance. The part with three distinct vertices in the factorial second moment has weighted expectation \(O(n^2n^{-3/2})=O(\sqrt n)\), so its normalized fluctuation is negligible in \(L^1\) at the claimed rate just by nonnegativity. Finally the reversed-edge contribution is the already controlled single-edge sum over involutions. Combining with the first average proves (13).

## 4. From the generating functions to the covariance laws

The one-site generating function obeys \(M(z)=e^{\lambda(z-1)}+O(\epsilon)\) uniformly on any fixed disc, by (8) or (9). For the off-diagonal result, average (10). The order-\(\epsilon\) term becomes \(-\epsilon^2\lambda xy+O(\epsilon^3)\) by (11). By (12) the order-\(\epsilon^2\) term is
\[
      F_2(a^2)+\frac{b^2a^2(1+{\bf1}_{2h=0})\,x^2y^2}{2}
                   +O(\epsilon)
       ={\bf1}_{2h=0}\frac{\lambda^2 x^2y^2}{2}+O(\epsilon).
\]
Approximating the prefactor now costs only \(O(\epsilon^3)\). The coefficient of \(z^i v^j\) represents the signed difference of the corresponding joint mass and product of marginals. Uniform remainder \(O(\epsilon^3)\) on a polydisc of radius \(R>1\) implies the same order in the sum of absolute coefficient remainders by Cauchy's coefficient bound and summation of \(R^{-i-j}\). The factor \(e^{\lambda(z-1)}(z-1)^\ell\) pairs with \(f\) as \(D_\ell f\). This proves (2) simultaneously for all bounded test functions. The same univariate argument justifies the \(O(\epsilon)\) replacement of the one-site law by \(P_\lambda\) in total variation.

For the conditional statistic, the covariance is the sum of the one-site diagonal and \(W_h\) times the coefficients in (10) for each nonzero offset. Divide the result by \(n\). In the second-order term, replacing the weighted averages by their expectations uses (13) with \(v_h=W_h/n\). Eq. (12) then cancels the second differences except for the involution weight \(\beta_W\). The error including all tails is \(O_{L^1}(n^{-1/4})\) in the absolute coefficient sum. The mean of the first-order term yields
\(-\lambda n^{-2}\sum_{h\ne0}W_h\,xy=-\lambda \theta^2xy+O(1/n)\).
For its centered part, the exact character identity is
\[
 \frac1{n^{3/2}}\sum_{h\ne0}W_h(c_h-\mu_n)
      = \frac{w}{\sqrt n} X_W(A).
\tag{14}
\]
Indeed \(\sum_h W_h c_h=n^{-1}\sum_{\chi}|\widehat W(\chi)|^2|\widehat A(\chi)|^2\), the \(h=0\) and trivial-character terms are deterministic, and
\(\mathbb E|\widehat A(\chi)|^2=w(n-w)/(n-1)\) for \(\chi\ne1\). The last identity follows by summing over the distinct ordered elements of \(A\), using character orthogonality. Eq. (14), multiplied by \(b\,xy\), gives the claimed \(\lambda X_W(A)\) term. The expected absolute value of \(X_W(A)\) is uniformly bounded already from (1), since its weights have sum at most one and the expected absolute value of each centered squared Fourier magnitude divided by \(w\) is at most \(2m_n\). So replacing \(M(z)M(v)\) by its Poisson version in that term still costs only \(O_{L^1}(\epsilon)\). Cauchy bounds on the common polydisc give the uniform remainder in (3). For (4), \(D_1{\bf1}_{\mathrm{odd}}=e^{-2\lambda}\), \(D_2{\bf1}_{\mathrm{odd}}=-2e^{-2\lambda}\), and its Poisson variance is \((1-e^{-4\lambda})/4\).

For clarity, the fixed-pair-count covariance mentioned after (4) can be computed directly in the independent allocation model. For \(m=\lambda n\) balls and two distinct sites its generating function is \((1+(x+y)/n)^m\), versus marginal product \((1+x/n)^m(1+y/n)^m\). Their difference is \(-(\lambda/n)e^{\lambda(x+y)}xy+O(n^{-2})\). This models the ordinary negative term, not the involution correction or the random conditional term.

## 5. Which output blocks have random conditional covariances?

Here are details for the spectral limits in Theorem 2. They also justify retaining the exact finite-\(n\) weights rather than requiring any classification of the ambient groups.

Couple a uniform subset \(A\) of size \(w\) to \(w\) independent uniform draws from \(G\). Sequentially accept an independent draw if it is not yet in the subset, and otherwise replace it by a uniform unused element. The probability of replacement at step \(j\) conditional on the past is exactly \((j-1)/n\). Its total \(K\) consequently has moments of every fixed order \(O(1)\) uniformly, for example by bounding factorial moments by those of a binomial with \(w\) trials and probability \(w/n\). For every character, the difference between the two corresponding sums is at most \(2K\). After division by \(\sqrt w\) its \(L^p\) norm is \(O_p(w^{-1/2})\), uniformly for each fixed real \(p\ge1\) (the subscript denotes the moment-order constant).

For finitely many distinct nontrivial conjugacy classes, the normalized character sums of independent draws converge jointly to centered normals: one real standard normal for each real character and independent real and imaginary \(N(0,1/2)\) parts for each complex class. This follows by the bounded-vector characteristic function expansion in dimension fixed and character orthogonality, which makes the real covariance matrix constant even when the selected characters depend on \(n\). All moments of these normalized sums of any fixed order are bounded, by expanding moments of bounded independent centered summands, and the same is true with replacement removed by the coupling. Write \(Z_\chi^{(n)}=|\widehat A(\chi)|^2/w-m_n\). If \(\chi,\psi\) are representatives of distinct classes, then
\[
       |\operatorname{Cov}(Z_\chi^{(n)},Z_\psi^{(n)})|=O(w^{-1/2})
\tag{15}
\]
uniformly. In the with-replacement fourth-moment expansion, all opposite-pair terms between these two character classes vanish by orthogonality; the within-class pair term cancels the product of the means except for a relative \(O(w^{-1})\) correction, and the all-four-from-one-draw terms are \(O(w^{-1})\) after normalization. The coupling and uniform eighth moments change the covariance by at most \(O(w^{-1/2})\) via Hölder's inequality. Individual variances are bounded and tend to 2 or 1 for the real or complex classes, respectively, by the same coupling and fourth-moment computation.

Eq. (15) bounds the variance of the contribution from any set of the class weights by
\[
                  C\sum\omega^2+
                             Cw^{-1/2}\left(\sum\omega\right)^2.
\]
Since their total is \(\theta(1-\theta)\) by Parseval, after removing the \(J\) largest weights of each type the squared-weight sum is \(O(1/J)\). Finite-dimensional convergence followed by this uniform \(L^2\) tail control proves (5), including the convergence of its variance. It also proves that \(X_W\to0\) in \(L^2\) if the maximum weight goes to zero. Conversely, along any subsequence where this maximum is bounded below one can pass to a further subsequence with a nonzero limit in one of the two lists; then (5) has nonzero variance, so \(L^2\) convergence to zero is impossible.

## 6. An actual limit law for the linear pair count

For \(x\in G\) put \(g_A(x)=\sum_{a\in A}{\bf1}_W(a+x)-w\theta\), a population with mean zero. Then
\[
 L_W-\lambda|W|=\sum_{x\in B}g_A(x),\qquad
 \frac1n\sum_{x\in G}g_A(x)^2
       =w\big(m_n\theta(1-\theta)+X_W(A)\big)
\tag{16}
\]
by character orthogonality and (1). The bracket is nonnegative. With probability \(1-o(1)\) in \(A\),
\[
                    \max_x|g_A(x)|=O(\sqrt{w\log n}).
\tag{17}
\]
For example use the previous coupling for \(A\), Hoeffding's inequality for the independent indicator sums, and a union bound over the \(n\) translates. The omitted or replaced draws change all sums by at most \(K\), and \(K>\sqrt{w\log n}\) has probability \(o(1)\) from its bounded moments.

Conditional on any \(A\) obeying (17), couple \(B\) in the same way to \(t\) independent draws. The expected change in \(Y_n\) is at most \(2\max_x|g_A(x)|\,\mathbb E K/\sqrt n=o(1)\). For independent draws, the characteristic function in (6) is \((1-u^2\sigma_A^2/(2n)+r_n)^t\) with \(\sigma_A^2=n^{-1}\sum g_A^2\) and \(|r_n|\le |u|^3\max_x |g_A|^3/(6 n^{3/2})\). Uniformly on (17), \(t |r_n|=O(n^{-1/4}(\log n)^{3/2})\) and \(t(\sigma_A^2/n)^2=O(n^{-1/2}(\log n)^2)\). Thus the logarithm has the quadratic leading term and a vanishing error. Bounded characteristic functions on the complement of (17), together with (16), prove the \(L^1\) form of (6). The mixture statement follows from (5), the nonnegativity of the finite variance bracket, and convergence of characteristic functions, without asserting any normal approximation for the nonlinear counts.

## 7. One input sampled with replacement: a Poisson correction

The equality partition of \(t\) independent draws is independent of the uniform ordering of the distinct labels that realize it. The probability that any label is used three or more times is at most \(\binom t3/n^2=o(1)\). For fixed \(j\), the probability of exactly \(j\) double labels and no triple label is
\[
            \frac{(n)_{t-j}(t)_{2j}}{n^t\,j!\,2^j}
       \ \longrightarrow\ e^{-b_0^2/2}\frac{(b_0^2/2)^j}{j!}.
\tag{18}
\]
This follows by choosing the distinct labels and the doubles, then arranging the draws. The first factorial term divided by \(n^{t-j}\) gives the displayed exponential, and \((t)_{2j}/n^j\to b_0^{2j}\). These probabilities sum to one in the limit, so the double count \(J_n\) is tight and asymptotically Poisson.

Use a uniform permutation of all \(n\) group elements, independent of the occupancy multiplicities and of \(A\). Let \(B\) be the first \(t\) elements of this permutation. Assign the independent-draw multiplicities to successive labels in the permutation, ordering first the singleton labels and then the multiple labels. This has the correct distribution for the unordered multiset; it also makes the fixed-size \(B\) independent of the multiplicities. With no triples and \(J_n=j\), both versions have a common initial uniform set \(B_0\) of \(t-2j\) singleton labels. There follow \(2j\) distinct additional labels for the fixed-size version, and only the first \(j\) additional labels, used twice each, for the independent-draw version.

We record the increment estimate that makes the central-scale correction nontrivial. Fix any bounded number \(k\) of distinct additional labels, and let \(B_0\) be uniform of size \(t-O(1)\) avoiding them. For one such label \(d\), denote the base counts by \(C_x^0\). Adding \(\ell\in\{1,2\}\) copies of the shift \(A+d\) changes the statistic relative to the base by
\[
                         \sum_{x\in A+d}\bigl[f(C_x^0+\ell)-f(C_x^0)\bigr].
\tag{19}
\]
After dividing by \(w\), (19) converges in \(L^2\) to
\(\mathbb E[f(P_{\lambda_0}+\ell)-f(P_{\lambda_0})]\), uniformly over the extra labels and bounded \(k\). To check this, conditional on \(A\) and the extra labels the sampled population has size \(n-k\) and each site loses at most \(k\) marked points. Its one-site hypergeometric law is uniformly Poisson up to \(o(1)\) in total variation, by (7) with one proposal. For two sites separated by \(h\ne0\), the common marked points are at most \(c_h\), and the first-order generating-function comparison gives a difference from independent Poisson laws of \(O(n^{-1/2}(1+c_h))\) in the absolute coefficient sum, with the Poisson mean \(wt/n\). Specifically the argument in (7)–(8) approximates the selection multiplier by 1 with error \(O(n^{-1/2})\); in \(\log\Pi(1)\), the first power sum differs from \(\lambda(x+y)\) by \(O(n^{-1/2}(1+c_h))\), and all higher powers are \(O(n^{-1/2})\). This works with the two slightly different exclusive set sizes obtained after deleting the \(k\) labels. Exponentiating on a fixed polydisc and using Cauchy gives the stated coefficient bound even for large \(c_h\), since the exponent difference remains bounded for \(c_h\le w\).

There are \(c_h\) ordered pairs of sites at offset \(h\) inside a single shift, so the expected off-diagonal error in the variance of the normalized sum is \(O(n^{-1/2}\sum_{h\ne0}\mathbb E[c_h(1+c_h)]/w^2)=O(n^{-1/2})\) by the uniform overlap moments for \(h\ne0\). The diagonal contributes \(O(1/w)\), and its conditional mean is uniformly close to the desired expectation. This proves the increment estimate.

With finitely many extra labels, one can add their individual shifts relative to the common base in (19) rather than updating the base after each addition, up to \(o_{L^1}(\sqrt n)\) error. Indeed only intersections of two distinct shifted supports are affected; their expected size is \(O(1)\) uniformly by (11), so the expected total correction for a bounded number of shifts is \(O(1)\). Two copies of the *same* shift are treated as \(\ell=2\) in (19), not split into two such increments. Subtracting the two sums therefore yields the number of doubles times
\[
 w\left(\mathbb E[f(P_{\lambda_0}+2)-f(P_{\lambda_0})]
       -2\mathbb E[f(P_{\lambda_0}+1)-f(P_{\lambda_0})]\right)
 =w(D_2f)_{\lambda_0}.
\]
First restrict to a bounded number of doubles and no triples. To remove that restriction in \(L^1\), the absolute difference between the coupled statistics divided by \(\sqrt n\) is at most \(4\|f\|_\infty(w/\sqrt n)\) times the total number of colliding draw pairs. On the general occupancy event, one only moves the repeated draws to fill the unused positions of the fixed-size sample, and each move changes at most \(2w\) sites. This pair count has bounded second moment: its summands have mean \(1/n\), and two distinct unordered pairs of draws agree simultaneously with probability \(1/n^2\), including pairs sharing a draw. Thus the scaled difference is uniformly integrable. This proves (7a) and its centering assertion. The proof also applies to any fixed finite list of bounded test functions with the same \(J_n\).

## 8. Comparison with earlier models and scope

[Kawachi (2020)](https://doi.org/10.34385/proc.65.C01-7) analyzes correlations and concentration for products of independently Bernoulli-sampled sparse vectors. [Bombar–Resch–Wiedijk](https://arxiv.org/abs/2501.02626) examine the independence heuristic in quasi-cyclic forward noise models. For fixed sizes, the exact parity covariance of two given supports based on their intersection appears in [Mesnard–Tillich–Vasseur, Appendix B](https://eprint.iacr.asia/2025/2218.pdf). Equation (7) is the generating-function form of that elementary intersection conditioning, not by itself a novelty claim. [Bitzer et al., Model 2](https://opencryptology.org/2025/2259/versions/20260428T172000Z.pdf) model the count law by conditioning independent hypergeometric coordinates on their fixed total. The results here instead expand the actual convolution, uniformly over bounded tests and offsets, and control weighted averages of its overlaps even with one input frozen. In particular they isolate the involution correction and show when an output block has nonvanishing random conditional variance. The normal-versus-nonnormal phenomenon for the linear count belongs to the broader theory of degenerate quadratic statistics (see [de Jong](https://doi.org/10.1007/BF00354037)); §6 gives a conditional calculation tailored to the fixed-size forward model.

The entire-count second-moment agreement on cyclic groups does not prove distributional equivalence to the conditioned independent model. The fixed-size nonlinear limiting law, its large deviations, and any actual decoder behavior are separate matters. Equation (7a) explains why the independent-draw substitution is not harmless for central-scale nonlinear counts even though it works for the linear count. The script checks exact finite pair laws, subset overlap and Fourier identities, finite birthday multiplicities, and synthetic numerical convergence of the two parity covariance constants. It is independent of any scheme or decoder.
