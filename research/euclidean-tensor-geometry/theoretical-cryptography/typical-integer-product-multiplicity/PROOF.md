# Typical multiplicity and information loss in integer multiplication

## 1. Results

Fix \(k\ge2\) and fixed real numbers \(h_1,\ldots,h_k>0\). Let \(U_i\) independently and uniformly range over the positive integers at most \(H_i=\lfloor N^{h_i}\rfloor\). Write \(Z=\prod_i U_i\), let \(R(z)\) count ordered representations of \(z\) in this same rectangle, and put \(\ell=\log\log N\). Throughout entropy uses natural logarithms. Then, as \(N\to\infty\),
\[
  H(U_1,\ldots,U_k\mid Z)
     =(k\log k-k+1)\ell+O_{k,h}(\log\ell).                     \tag{1}
\]
More strongly, in \(L^1\) for the product of the actual sampled coordinates,
\[
  \mathbb E\big|\log R(Z)-(\log k)\omega(Z)+(k-1)\ell\big|
                                     =O_{k,h}(\log\ell),       \tag{2}
\]
where \(\omega(z)\) counts distinct prime divisors. Consequently
\[
 \frac{\log R(Z)-(k\log k-k+1)\ell}
                   {(\log k)\sqrt{k\ell}}
                  \ \Longrightarrow\ {\cal N}(0,1).          \tag{3}
\]
This is the multiplicity at a product sampled by first sampling a tuple. It is not the multiplicity of a uniformly chosen represented integer. No assertion is made of an asymptotic constant in the \(O(\log\ell)\) error, or for \(k\) increasing or any \(h_i\) tending to zero.

When \(k=2\) and \(H_1=H_2=N\), the coefficient in (1) is \(2\log2-1\). By Ford's multiplication-table theorem, the average conditional min-entropy in the same model is
\[
 \left(1-\frac{1+\log\log2}{\log2}\right)\ell
                             +\tfrac32\log\ell+O(1).         \tag{4}
\]
In fact, the input tuple is uniform and conditional on its product it is uniform on the fibre, so the average guessing probability equals the number of distinct products divided by \(N^2\). This is a consequence of the known set cardinality, not a new estimate for that table. In contrast (1)–(3) concern size-biased fibres, and the coefficients of \(\ell\) in (1) and (4) are different.

The arguments concern counting and random positive integers only. They neither give a procedure for finding a representation from a product nor imply a statement about the complexity of factorization.

## 2. Analytic inputs and elementary moments

We use three customary prime estimates, specified in UPSTREAM.md. First, Mertens's prime sums give
\(\sum_{p\le x}p^{-1}=\log\log x+O(1)\) and
\(\sum_{p\le x}(\log p)/(p-1)=O(\log x)\).
Second, for fixed \(0<t<1\) and uniform \(V\) on \([1,x]\cap\mathbb Z\),
\[
                  \mathbb E t^{\omega(V)}
                             \ll_t(\log(2x))^{t-1}.          \tag{5}
\]
For this familiar Selberg–Delange application the Dirichlet series factors as
\[
       \zeta(s)^t\prod_p(1+(t-1)p^{-s})(1-p^{-s})^{t-1}.
\]
The auxiliary Euler product converges absolutely in any closed half-plane strictly inside \(\operatorname{Re}s>1/2\); at \(s=1\) it is finite and positive. The standard mean-value theorem gives (5), with bounded \(x\) absorbed into its constant. Third, the Kubilius approximation compares the full vector \((v_p(V))_{p\le y}\), \(2\le y\le x\), in total variation with independent \(E_p\) of law \(\Pr(E_p=j)=(1-1/p)p^{-j}\). We use the bound \(O(e^{-c\log x/\log y}+x^{-1/2})\), a weaker form of the cited estimate.

We record a uniform moment used for transfer. For \(V\) uniform on integers at most \(x\), its total exponent \(\Omega(V)\) is the sum of the indicators of \(p^a\mid V\). Joint probabilities for distinct primes are bounded by \(p^{-a}q^{-b}\), and the contributions for the same prime sum to at most \(\sum_{j\ge1}(2j-1)p^{-j}=O(1/p)\). Hence \(\mathbb E\Omega(V)^2=O((1+\log\log(3x))^2)\). The independent geometric model over primes \(p\le y\) has the same bound with \(y\) in place of \(x\), by its geometric moments. Also \(\mathbb E\omega(V)=\log\log x+O(1)\), since replacing the divisibility probability by \(1/p\) incurs at most \(\pi(x)/\lfloor x\rfloor\). For the \(k\) sampled factors, the repetitions of primes across different coordinates satisfy
\[
     0\le \sum_i\omega(U_i)-\omega(Z)
            \le \sum_{i<j}\omega(\gcd(U_i,U_j)),
         \qquad
      \mathbb E\sum_{i<j}\omega(\gcd(U_i,U_j))=O_k(1),          \tag{6}
\]
using independence and \(\sum_p p^{-2}<\infty\). In particular \(\mathbb E\omega(Z)=k\ell+O_{k,h}(1)\).

## 3. Lower bound by random small-prime allocations

Let \(\eta=1/\ell\) and temporarily restrict the input to \(U_i\le H'_i=\lfloor e^{-\eta}H_i\rfloor\) in every coordinate. Its probability under the original experiment is \(1-O_k(1/\ell)\). On this event the coordinates are still independent uniform choices up to their respective \(H_i'\). Take
\[
                  y=\exp\big((\log N)/\ell^2\big).
\]
For large \(N\), every \(H_i'\ge y\), and their ratios \(\log H_i'/\log y\) are bounded below by a positive multiple of \(\ell^2\). The joint vectors of valuations at primes at most \(y\) for the \(k\) coordinates thus have total variation distance \(O_{k,h}(e^{-c_h\ell^2})\) from independent geometric variables \(E_{ip}\) of the above law. We write the following argument for these variables and then transfer its output.

Pool the exponents into \(M_p=\sum_i E_{ip}\). Conditional on the pooled exponents, all assignments across coordinates of each \(M_p\) are equiprobable: the weight \((1-1/p)^kp^{-M_p}\) depends only on the total. Assignments at different primes are independent given the pool. Their total number is
\[
              D(M)=\prod_{p\le y}\binom{M_p+k-1}{k-1}.
\]
Partition the assignments further by the bins containing the first \(k-1\) logarithms of the corresponding small-prime parts, using bin length \(\eta/(k-1)\) and half-open bins starting at zero. Let \(B\) be the vector of these bin indices, and \(r(M,B)\) the number of close assignments with the same indices. Two close assignments have log parts differing by less than \(\eta/(k-1)\) in each of the first \(k-1\) coordinates. The last changes by less than \(\eta\) because the total log of the small-prime parts is fixed. For any actual tuple in the restricted rectangle, every close assignment of its small primes therefore gives another tuple in the original rectangle, by leaving its large-prime parts unchanged. This is a counting lower bound \(R(Z)\ge r(M,B)\), even if further original representations do not have these large-prime parts.

Since the assignments are uniform under the geometric model given \(M\),
\[
           \mathbb E\log r(M,B)
                           =\mathbb E\log D(M)-H(B\mid M).     \tag{7}
\]
For a single prime, \(M_p=1\) has probability \(k/p+O_k(p^{-2})\) and contributes \(\log k\), while \(\mathbb E[M_p\,1_{M_p\ge2}]=O_k(p^{-2})\). The general contribution is bounded by \(M_p\log k\), since all compositions of \(M_p\) into \(k\) parts occur among assignments of its \(M_p\) individual units. Therefore
\[
                   \mathbb E\log D(M)
                            =k\log k\log\log y+O_k(1).
\]
For a fixed pool, let \(S=\sum_{p\le y}M_p\log p\). Each log part is in \([0,S]\), so there are at most \((1+(k-1)S/\eta)^{k-1}\) bins. The second prime sum in Section 2 gives \(\mathbb E S=O_k(\log y)\). Jensen's inequality implies
\[
             H(B\mid M)
                   \le(k-1)(\log\log y+\log(1/\eta))+O_k(1).
\]
Under both the independent model and the actual restricted tuple,
\(0\le\log r(M,B)\le \sum_{p\le y}M_p\log k\) has second moment \(O_{k,h}(\ell^2)\) by Section 2. Couple the two vectors with mismatch probability equal to their total variation distance. Cauchy–Schwarz on the mismatch transfers (7) to the actual tuple with error \(o(1)\), regardless of the growing number of possible bins. Since \(\log\log y=\ell-2\log\ell\), the lower bound in (7) is \((k\log k-k+1)\ell-O_{k,h}(\log\ell)\). Finally restore the original experiment. On the restricted event we have this lower bound on the average of \(\log R(Z)\), and everywhere \(\log R(Z)\ge0\). The factor \(1-O(1/\ell)\) costs only \(O(1)\) at this order. This is the lower bound in (1).

## 4. A weighted count for equal products

The needed upper estimate is the following weighted second moment, sampled by the input tuple:
\[
          \mathbb E[ R(Z) k^{-\omega(Z)}]
                             \ll_{k,h}(\log N)^{1-k}\ell.      \tag{8}
\]
First we give a uniform estimate that also handles highly unequal side lengths in the dyadic decomposition. For a fixed number \(m\) of independent uniform integers \(D_i\le X_i\), \(X_i\ge1\), and fixed \(0<t<1\),
\[
       \mathbb E\, t^{\omega(\prod_i D_i)}
                        \ll_{m,t}\prod_i(\log(2X_i))^{t-1}.    \tag{9}
\]
It is important not to assume that the \(D_i\) are pairwise coprime. For every prime appearing in \(a\) of the integers, \(a-\binom a2\le1\) when \(a\ge1\). Consequently
\[
 t^{\omega(\prod_i D_i)}
   \le \prod_i t^{\omega(D_i)}
                      \prod_{i<j} t^{-\omega(\gcd(D_i,D_j))}.
\]
Write each pair factor as the sum of \((t^{-1}-1)^{\omega(b)}\) over squarefree \(b\mid\gcd(D_i,D_j)\). With a fixed collection \(b_{ij}\), each \(D_i\) is divisible by
\(l_i=\operatorname{lcm}_{j\ne i} b_{ij}\), with the evident symmetric edge notation on \(b\). If \(l_i>X_i\) its contribution is zero. Otherwise
\(t^{\omega(l_i v)}\le t^{\omega(v)}\), and (5) gives
\[
 \mathbb E\big[1_{l_i\mid D_i} t^{\omega(D_i)}\big]
     \ll_t l_i^{-1}(\log(2X_i/l_i))^{t-1}
     \ll_{t,\epsilon}l_i^{-1+\epsilon}(\log(2X_i))^{t-1}.
\]
The last inequality uses
\(\log(2X_i)/\log(2X_i/l_i)\le1+(\log l_i)/\log2\); real upper endpoints change only constant factors via floors. Independence now separates these \(m\) one-variable means. Take \(0<\epsilon<1/2\) and sum over all squarefree edge choices. At a prime a nonempty set of edges selects at least two vertices at which that prime divides \(l_i\). Its total contribution in the resulting Euler product is thus \(O_{m,t}(p^{-2(1-\epsilon)})\); the product converges. This proves (9) with no exponent loss in the logarithms.

For (8), count ordered pairs of tuples \((u_i),(v_j)\) with equal product, with each side at most \(H_i\) in its designated coordinate. For every such pair there is a \(k\)-by-\(k\) matrix of positive integers \(d_{ij}\) whose row products give \(u_i\) and whose column products give \(v_j\). Indeed, for each prime its exponents can be allocated by a nonnegative integral transportation matrix with the two equal-total margins. Taking the product of these prime-wise matrices of powers gives the required entries. Choose any one such matrix for each equal pair. Different pairs cannot choose the same matrix because their margins as products are determined by it. The number of all admissible matrices, with weight \(k^{-\omega(\prod d_{ij})}\), is therefore an upper bound for the weighted count of equal pairs. This proof only uses the correspondence for an upper count.

Put \(t=1/k,\ \beta=1-t=(k-1)/k\), \(L=\lfloor\log_2 N\rfloor\), and \(L_i=\lfloor\log_2 H_i\rfloor\). Sort each \(d_{ij}\) into a cell with lower endpoint \(2^{b_{ij}}\), \(b_{ij}=\lfloor\log_2 d_{ij}\rfloor\). The nonnegative \(b_{ij}\) have row and column sums at most \(L_i\). By (9), the weighted count for a fixed cell is at most
\[
        C_k\prod_{i,j}2^{b_{ij}}(b_{ij}+1)^{-\beta}.
\]
Here we may enlarge each dyadic interval to the full integer box of upper endpoint \(2^{b_{ij}+1}\), by positivity. The factor \(\prod_iH_i^{-1}\) is the normalization in (8). Let \(S_0=\sum_i L_i-\sum_{i,j}b_{ij}\) be the common total slack; the normalized exponential part is at most \(2^{-S_0}\).

Complete each such matrix \(b\) by adding a nonnegative integral matrix of row and column deficits to obtain a matrix \(B\) with exact margins \(L_i\). There is a completion since the row and column deficits have the same total \(S_0\). For fixed \(B,S_0\), there are at most \((S_0+1)^{k^2}\) preimages, each entry differing by at most \(S_0\). Thus their weights \(\prod(b_{ij}+1)^{-\beta}\) are at most \((S_0+1)^{k^2\beta}\) times the corresponding weight for \(B\). Summing
\(2^{-S_0}(S_0+1)^{k^2(1+\beta)}\) over all nonnegative slacks costs only a constant. We are left to show
\[
       \sum_{\substack{B_{ij}\in\mathbb Z_{\ge0}\\
                           \text{exact margins }L_i}}
                  \prod_{i,j}(B_{ij}+1)^{-\beta}
                         \ll_{k,h}L^{1-k}\log L.              \tag{10}
\]

## 5. The critical weighted transportation estimate

Let \(\mathcal P\) be the real polytope of nonnegative matrices with row and column margins \(h_i\), and let \(d_0=(k-1)^2\) be its affine dimension. Its strictly positive point \(X^0\) can be taken to have entries \(h_i h_j/\sum h_i\). We use relative Euclidean volume in its affine subspace.

We first bound the truncated singular integral by \(O_{k,h}(\log L)\):
\[
   \int_{\mathcal P\cap\{x_{ij}\ge c/L\ \forall i,j\}}
                         \prod_{i,j}x_{ij}^{-\beta}\,dx
                                  \ll_{k,h,c}\log L           \tag{11}
\]
for each fixed \(c>0\) and large \(L\). To see the threshold, take a nonempty face \(F\), and let its support graph be the bipartite graph on rows and columns with the \(e\) edges corresponding to coordinates that are positive in its relative interior. It has no isolated vertices since all margins are positive. If it has \(b\) connected components, the rank of its row-and-column constraint matrix is \(2k-b\): a left relation consists exactly of constants on the vertices in each part of each component, with opposite signs for row and column. On the \(e\) active coordinates the feasible relative interior is open in that affine subspace. Hence its dimension is \(e-2k+b\), so its codimension in \(\mathcal P\) is \(s-b+1\) for \(s=k^2-e\) zero coordinates.

If the components have \(r_j\ge1\) row vertices and \(c_j\ge1\) column vertices, respectively, then
\[
     s\ge k^2-\sum_j r_j c_j
        \ge k^2-\big((k-b+1)^2+b-1\big)
        =(b-1)(2k-b)\ge k(b-1).
\]
For the second inequality, write \(r_j=1+u_j,c_j=1+v_j\), with both nonnegative sums equal to \(k-b\), and bound \(\sum_j u_jv_j\le(k-b)^2\). This does not assume equal counts of rows and columns in a component. At \(\beta=1-1/k\) it follows that
\(\beta s\le\operatorname{codim}F\).
For a proper face with \(b=1\) the inequality is strict since \(s>0\). For \(1<b<k\) it is also strict by \(2k-b>k\). Equality is possible only when \(b=k\), when all components are single edges and \(F\) is a vertex.

Here is the integration argument, including the equality case. Use the barycentric subdivision of \(\mathcal P\): its full-dimensional simplices have vertices at the relative barycentres of a nested complete flag \(F_0,\ldots,F_{d_0}\), with \(\dim F_j=j\). In one such simplex use affine barycentric coordinates \(\lambda_j\). A particular entry of \(x\) is comparable, by constants for the fixed flag and margins, to the cumulative variable \(T_l=\sum_{j\ge l}\lambda_j\) at the first index \(l\) where that entry is positive on \(F_l\). The coordinates are all nonnegative and remain strictly positive at subsequent face barycentres. Write \(T_0=1\), \(T_j=\prod_{i=1}^j u_i\), \(0\le u_i\le1\). The Jacobian is \(\prod_{i=1}^{d_0}u_i^{d_0-i}\), and the power of \(u_i\) in the comparable product integrand after including volume is
\[
        d_0-i-\beta\#\{\text{entries zero on }F_{i-1}\}.
\]
It exceeds \(-1\) unless equality held at that face; the only possible equality is \(i=1\). In that case at least one entry vanishes at \(F_0\) and is at most a fixed multiple of \(T_1=u_1\), so truncation in (11) ensures \(u_1\gg 1/L\). Its integral with exponent \(-1\) is \(O(\log L)\). All other factors have finite constant integrals. There are finitely many flags, proving (11), including the case of non-simple faces.

To compare the lattice panel to (11), note \(L_i/L=h_i+O_h(1/L)\). The points \(B/L\) lie in an affine plane parallel to that of \(\mathcal P\). Move them toward \(X^0\) by forming
\((1-C/L)B/L+(C/L)X^0\) for one sufficiently large fixed \(C\); then add a fixed diagonal matrix, the same for all \(B\), to correct the row and column margins from \((1-C/L)L_i/L+(C/L)h_i\) to \(h_i\). This correction has entries \(O_h(1/L)\). The choice of \(C\) ensures that all moved entries are comparable to \((B_{ij}+1)/L\), uniformly in \(B,L\), in particular bounded below by a positive constant times \(1/L\). Distinct moved points have relative separation \(\gg 1/L\), since their common affine transformation on the matrix direction space is a scalar \(1-C/L\) and distinct integer matrices have distance at least one. Take mutually disjoint relative balls of sufficiently small fixed radius times \(1/L\) around them. They lie in the truncated polytope of (11), and every entry retains the same comparison throughout its ball. Integrating over the balls yields
\[
       \sum_B\prod(B_{ij}+1)^{-\beta}
           \ll L^{d_0-k^2\beta} \int_{\mathcal P\cap\{x_{ij}\ge c/L\}}
                                           \prod x_{ij}^{-\beta}\,dx.
\]
Since \(d_0-k^2\beta=1-k\), this is (10). Together with the weighted count and \(L\asymp\log N,\ \log L\asymp\ell\), it proves (8).

## 6. Entropy and multiplicity fluctuations

The conditional law on each product fibre is uniform, so
\(H(U_1,\ldots,U_k\mid Z)=\mathbb E\log R(Z)\). Jensen's inequality and (8) give
\[
 \mathbb E\log R(Z)
  \le \log\mathbb E[R(Z)k^{-\omega(Z)}]
                      +(\log k)\mathbb E\omega(Z)
  \le (k\log k-k+1)\ell+O_{k,h}(\log\ell).
\]
Together with Section 3 this proves (1).

Put \(W=\log R(Z)-(\log k)\omega(Z)+(k-1)\ell\). Equation (8) gives
\(\mathbb E e^W\ll_{k,h}\ell\), and therefore
\(\mathbb E W^+=O_{k,h}(\log\ell)\), by integrating
\(\Pr(W>u)\le\min(1,C\ell e^{-u})\).
Equation (1) and the mean prime count in Section 2 give
\(|\mathbb E W|=O_{k,h}(\log\ell)\).
Thus \(\mathbb E|W|=2\mathbb E W^+-\mathbb EW=O_{k,h}(\log\ell)\), which is (2).

Finally apply the classical Erdős–Kac normal limit to each \(\omega(U_i)\) independently. Their individual means and normalization scales can be taken as \(\log\log H_i=\ell+O_h(1)\) and \(\sqrt{\log\log H_i}\); the resulting joint limit consists of independent standard normals. Equation (6) changes their sum into \(\omega(Z)\) with \(O(1)\) expected error. In (2) the remaining term \(W\) is \(o(\sqrt\ell)\) in probability, by its \(L^1\) bound. Substitution proves (3).
