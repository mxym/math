# Integer factorization under a connected typed power-relation promise

A common forward origin is not necessary for an orbit-style integer factorization promise. There can be several origins, with branches that meet and can only be traversed in opposite directions. Under a common rational scale of growth, every sufficiently large component has an **intrinsic integral grading**. This grading is a consequence of the degree scale along edges, not supplied data. It makes the aggregate logarithmic degree in a factor product enumerable with only polynomially many candidates.

## 1. The promised class

Let \(N\ge2\) be the only input and \(L=\lceil\log_2(N+1)\rceil\). Fix \(s\ge1\) types, one rational \(r>1\), and a finite set of directed type rules \(e=(i,j,h_e,F_{e,L})\) with fixed positive integer heights \(h_e\). At each length a fixed public bit-polynomial rule provides positive rational scales \(\lambda_i=\lambda_{i,L}\) of polynomial bit length, and positive-integer map evaluators \(F_{e,L}:\mathbb Z_{\ge1}\to\mathbb Z_{\ge1}\), deterministic polynomial time in \(L+\log_2(x+1)\). The count of maps is fixed. Put \(B=(L+2)^C\) for a fixed \(C\ge1\), with the assumptions
\[
 B^{-1}\le\lambda_i\le B,\qquad
 \left|(\lambda_jF_{e,L}(x))^{1/r^{h_e}}-\lambda_i x\right|
                    \le B \quad (x\ge B).                           \tag{1}
\]
Small input values may behave arbitrarily. Neither monotonicity, injectivity, integer powers, nor polynomial maps are required beyond (1) and the evaluation bound.

Form the graph with a vertex \((p,i)\) for each prime \(p\mid N\) and each type \(i\). A rule \(e\) gives a directed edge \((p,i)\to(q,j)\) exactly when \(q=F_{e,L}(p)\) is another prime divisor of \(N\) (allow equal underlying primes; ignore graph loops when taking components). Take connected components after forgetting the directions. The **promise** is that at least one component projects to the entire distinct prime support of \(N\). Types need not be known or unique for any prime; a component may contain several vertices above the same prime. Neither the factorization, a starting vertex, graph, grade, path, nor an assignment of types is supplied.

**Theorem.** There is an unconditional deterministic bit-polynomial algorithm to recognize this class and to output the full prime-power decomposition on membership. Neither the number of prime factors nor their multiplicities is bounded by any fixed constant. This concerns the stated restricted relation family and not ordinary integer factorization.

## 2. A cycle forces an exact grade

The number of vertices is at most \(sL\). We can handle inputs with a sufficiently small prime divisor separately in §4, so for this argument choose an integer polynomial threshold \(T_L\), depending only on the public rule, and suppose all primes are at least \(T_L\). In particular we may force \(\lambda_i p\ge T_L/B \gg sLB\) and \(\log(\lambda_i p)\ge 1\). All logarithms without a base are natural. For a vertex \(u=(p,i)\) write
\[
                X_u=\lambda_i p,\qquad
                g(u)=\frac{\log\log X_u}{\log r}.
\]
For a directed edge \(e:u\to v\), (1) gives \(X_v^{1/r^{h_e}}=X_u+\epsilon\), \(|\epsilon|\le B\). Consequently
\[
 g(v)-g(u)-h_e
 =\frac{1}{\log r}\log\left(1+
        \frac{\log(1+\epsilon/X_u)}{\log X_u}\right).
\]
The magnitude is at most \(4B/(X_u\log X_u\log r)\), by the two elementary \(\log(1+z)\) inequalities on \(|z|\le1/2\). Choose \(T_L\) so this is at most \(1/(4sL)\). Such a polynomial threshold exists because \(r\) is fixed, \(1/\lambda_i\le B\), and the number of vertices is at most \(sL\). We also take it large enough that \(T_L/B\ge sLB+2\). A polynomial threshold can be chosen by a single fixed sufficiently large exponent of \(L+2\); there is no computation of a real logarithm in the algorithm.

Traverse an edge backwards with increment \(-h_e\). On a simple cycle, including a loop or a pair of parallel edges, the signed sum of these integer increments differs from the telescoping sum of the \(g\)-differences (zero) by at most \(1/4\). Therefore the integer sum is zero. Potential differences along a spanning tree then agree with all non-tree edges (apply the same argument to their fundamental cycles). On each connected component there is a well-defined integer grade \(\ell(u)\), normalized by \(\min\ell=0\), with \(\ell(v)-\ell(u)=h_e\) on each edge. For any two vertices in a component, a simple path bounds the discrepancy of their grade difference from the \(g\)-difference by \(1/4\). In particular the grade range is \(O(\log(L+2))\), not linear in the size of the graph.

More explicitly put \(L_* = L + \lceil\log_2 B\rceil + 1\), so \(0\le g(u)\le \log_r L_*\). Let \(J\) be the least integer for which \(r^J>L_*\), computed by rational power comparisons. Then \(\ell(u)\le J\); the path error is \(\le1/4\) and the grades are integers. This bound is independent of all labels and primes.

## 3. The aggregate without a given grade or assignment

For a vertex \(u\), define
\[
                      d_u=r^{\ell(u)},\qquad z_u=X_u^{1/d_u}.
\]
On an edge \(u\to v\), \(d_v=r^{h_e}d_u\). By (1) the difference between \(X_v^{1/r^{h_e}}\) and \(X_u\) is at most \(B\). On \([1,\infty)\), the function \(x\mapsto x^{1/d_u}\) is \(1/d_u\)-Lipschitz, since \(d_u\ge1\). Thus \(|z_v-z_u|\le B/d_u\le B\), in either traversal direction. No assumption that backwards steps stay contracting is needed. In a component take any grade-zero vertex \(u_0=(p_0,i_0)\). Simple paths with at most \(sL\) edges then give
\[
                           |z_u-\lambda_{i_0}p_0|\le sLB            \tag{2}
\]
for every vertex in the component. In the large-prime case our threshold ensures \(z_u\ge2\).

Assume the promise is true and choose a covering component. For each prime \(p\mid N\) choose *one* vertex \(u_p=(p,i_p)\) of that component, not necessarily at its minimum grade above \(p\). We do not assume that these choices are consistent with any particular reduced graph on the primes. Write \(m_p\) for the multiplicity of \(p\) in \(N\) and let
\[
      M_i=\sum_{p:i_p=i}m_p,\qquad S=\sum_{p}m_p d_{u_p},\qquad
                         U=\left(N\prod_i\lambda_i^{M_i}\right)^{1/S}.
\]
Indeed \(U\) is the weighted geometric mean of the \(z_{u_p}\) with weights \(m_pd_{u_p}/S\). By (2), \(|U-\lambda_{i_0}p_0|\le sLB\). Because \(z_{u_p}\ge2\) and \(\sum_p m_p\le L\), we also have
\[
  S\le\sum_p m_p\log_2(\lambda_{i_p}p)\le L(1+\lceil\log_2 B\rceil).
\]
If \(v\) denotes the denominator of the fixed rational \(r\), every \(d_u\) has denominator dividing \(H=v^J\). Numerically \(H=\operatorname{poly}(L)\) since \(J=O(\log(L+2))\), a stronger fact than having polynomial bit length. Thus the integer \(HS\) has only polynomially many possible values. The \(M_i\) can be independently enumerated in \(0,\ldots,L\), because \(s\) is fixed. The variable exponents describe the factorization in the proof of exhaustiveness only; no auxiliary factors or rational multiplicative bases have to be determined.

For each such tuple, calculate the floor of
\[
                  \left(N^H\prod_i\lambda_i^{H M_i}\right)^{1/(HS)}
                    \big/\lambda_j
\]
for each possible grade-zero type \(j\). The expression is positive; exact binary search uses integer powers and cross multiplication because \(HS\) is an integer. All exponents themselves are bounded by a polynomial in \(L\), the \(\lambda_i\)'s are given as rational numbers by the public rule, and the root, integer numerator and denominator have polynomial bit length. Retain every integer in \([2,N]\) within \(1+\lceil sLB/\lambda_j\rceil\) of that floor as a candidate vertex of type \(j\). That window has numerical polynomial size. For the true tuple and \(j=i_0\), \(p_0\) is included. This procedure finds a usable vertex, not necessarily a single global forward origin.

## 4. Exact traversal and recognition

Test each candidate value for primality (e.g. [AKS](https://annals.math.princeton.edu/2004/160-2/p12)) and divisibility by \(N\). From a verified vertex \((p,i)\) we can explore its component using both directions with only polynomial bit work. For a forward edge, evaluate its fixed map and test the resulting value. For an incoming rule \(e\) from type \(j\) with proposed child \(p\), run through the integers \(x<B\) directly, and for \(x\ge B\) use (1):
\[
                  \left|x-(\lambda_i p)^{1/r^{h_e}}/\lambda_j\right|
                                     \le B/\lambda_j .
\]
This inverse window is numerical polynomial size, and its center can be bracketed by consecutive integers using exact rational powers and cross multiplication. For example, for \(r^{h_e}=a/d\) in lowest terms, compare \((\lambda_j x)^a\) with \((\lambda_i p)^d\). Candidate parents are kept only when the map equality, primality and divisibility tests all pass. This uses no inverse oracle. Explore only verified vertices and keep a visited set, so the actual number visited is at most \(sL\), even if walking along public maps off the prime support would generate many other values. If the visited underlying primes, to their exact multiplicities in \(N\) by repeated division, multiply to \(N\), the component covers the support and we output its factorization. Otherwise reject this starting vertex.

First test for a prime divisor of \(N\) below \(T_L\) using trial division over the polynomial numerical range (and exact primality as needed). If one exists, try it as the starting prime with each of the \(s\) possible types, using the same exact traverse. Any covering component necessarily contains that prime in some type, so this already decides membership. If none exists, apply §§2–3 to generate candidates. A false structural hypothesis never causes acceptance: covering is verified with exact map equalities and exact multiplication. On a nonmember no factorization is promised. These steps prove the unconditional bit bound.

## 5. Distinction from directed orbits and from other dependence promises

For a fixed mathematical example take one type, \(\lambda=1,r=2\), and maps \(F_+(x)=x^2+12\) and \(F_-(x)=\max(1,x^2-12)\), both height one. The prime support \(\{5,7,37\}\) is connected through \(F_+(5)=37=F_-(7)\). Yet 5 and 7 are **both outside the images of both maps** on the positive integers, so no common starting positive integer has both in its forward orbit. Distinct paths to and across a vertex matter; assuming a directed rooted spanning tree would lose such cases. This is a fixed witness of strict difference of the two promises under the same maps, not a density result about large prime factors.

The closest repository result, [superlinear composition](../factor-bare-n-superlinear-composition/PROOF.md), fixes one unknown origin, follows forward words of logarithmic length, and allows more flexible leading scalars and unrelated rational exponents. The current theorem has a narrower common-base/scale assumption on the maps, but removes the directed one-origin hypothesis completely. The additional mechanism is **cycle-forced grading on the typed divisor graph**, with arbitrary zigzag paths, hidden types, and exact component traversal using inverse windows. The repository's [separated-polynomial components](../factor-bare-n-separated-polynomial-blocks/PROOF.md) use a fixed bound on distinct primes and algebraic elimination for a different polynomial dictionary; the new theorem does not use that fixed support bound. [Agrawal–Saxena–Srivastava](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2016.6) study factoring with a supplied small algebraic dependence in a different setting, with conjectural bounds for their cited semiprime procedure. This is related motivation, not the same promise or algorithm. We do not claim that all useful number-theoretic relations satisfy (1), that arbitrary exponents have a polynomial aggregate denominator, or that the presence of an unstructured component can be ignored. The companion checker verifies only fixed and generated mathematical fixtures and accepts no input.
