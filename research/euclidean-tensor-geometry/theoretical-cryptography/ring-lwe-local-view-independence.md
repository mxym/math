# Exact independence of fixed local coefficient views in split Ring-LWE

**Status, 2026-11-30.** This is a rigorous screen of coordinate-local tensor and histogram attacks, in service of the larger goal of a polynomial-time Ring-LWE solver. It is not a Ring-LWE solver or a general computational lower bound. The proof applies to a uniform secret and a fixed view that discards some public coefficients. It does not apply after conditioning on the full public polynomial.

## Model and theorem

Let \(N\) be a power of two, let \(q\) be prime with \(q\equiv1\pmod {2N}\), and put \(R_q=\mathbb F_q[X]/(X^N+1)\). Choose \(s\leftarrow R_q\) uniformly. For each independent sample choose \(a\leftarrow R_q\) uniformly and set \(b=as+e\), where the error \(e\) is independent of \(a\) and otherwise has **any** distribution. Let \(S,T\subseteq\{0,\ldots,N-1\}\) be fixed coefficient sets with \(r=|S|\), \(t=|T|\), and \(r+t\le N\). Write \(M_s\) for the negacyclic multiplication matrix of \(s\).

**Theorem.** With probability at least \(1-r/q\) over \(s\), the joint law of the restricted view \((a_T,b_S)\) is exactly the uniform law on \(\mathbb F_q^{t+r}\). This equality holds for any number of independent samples sharing that secret. In particular, once this fixed local view is selected, its law is independent of the good secret and of the error distribution.

The theorem is a *per-view* statement: \(S,T\) must be fixed before selecting \(s\). It does not assert that a random secret is simultaneously good for all exponentially many choices of \(S,T\). Section 3 gives a separate simultaneous guarantee for views of sublinear order. It does not imply that the complete observation \((a,b)\) is independent of \(s\).

## Proof: an explicit negacyclic Cauchy matrix

Choose a primitive \(2N\)-th root \(\alpha\in\mathbb F_q\) and set \(\omega=\alpha^2\), a primitive \(N\)-th root. Define the ordinary cyclic matrix

\[
H_{ij}=\frac{1}{\omega^{i-j}-\alpha}
      =\frac{\omega^j}{\omega^i-\alpha\omega^j},
\qquad 0\le i,j<N. \tag{1}
\]

The row parameters \(x_i=\omega^i\) and column parameters \(y_j=\alpha\omega^j\) are distinct within their respective sets, and the two sets are disjoint. Each square submatrix of \((1/(x_i-y_j))_{ij}\) has nonzero Cauchy determinant. Multiplying columns by the nonzero \(\omega^j\) therefore makes **every square minor of \(H\) nonzero**.

Let \(D=\operatorname{diag}(1,\alpha,\ldots,\alpha^{N-1})\), and let \(P\) be multiplication by \(X\) modulo \(X^N+1\). If \(C\) is the ordinary cyclic shift, then \(D^{-1}PD=\alpha^{-1}C\). Hence conjugating a cyclic matrix by \(D\) produces a negacyclic multiplication matrix. In particular, \(M^*=DHD^{-1}=M_{s^*}\) for the explicit polynomial

\[
s^*_k=\frac{\alpha^k}{\omega^k-\alpha},\qquad 0\le k<N. \tag{2}
\]

Diagonal row and column scaling preserves whether a square minor vanishes. Thus **all square minors of \(M_{s^*}\) are nonzero**.

Fix \(S,T\) as in the theorem. Pick any \(r\) columns \(C_0\subseteq T^c\), possible because \(r+t\le N\). The polynomial \(p(s)=\det M_s[S,C_0]\) has degree at most \(r\) in the \(N\) coefficients of \(s\). It is nonzero, since \(p(s^*)\ne0\). Schwartz–Zippel gives

\[
\Pr_s[\operatorname{rank} M_s[S,T^c]<r]
\le\Pr_s[p(s)=0]\le r/q. \tag{3}
\]

For every secret outside this failure event, condition on any value of \(a_T\) and of \(e_S\). The remaining \(a_{T^c}\) are uniform, and the full-row-rank linear map \(M_s[S,T^c]\) sends them uniformly onto \(\mathbb F_q^r\). Therefore \(b_S=M_s[S,T]a_T+M_s[S,T^c]a_{T^c}+e_S\) is uniform and independent of \(a_T,e_S\). Independence across samples proves the batch claim. □

## 3. Stronger probability bound for small views

There is a second bound that does **not** require the split-prime assumption. For every \(r\ge1\) and every fixed \(S,T\),

\[
\Pr_s[\operatorname{rank}M_s[S,T^c]<r]
\le \min\!\left\{1,\frac{q^r-1}{q-1}\,
q^{-\lceil(N-t)/r\rceil}\right\}. \tag{4}
\]

To prove this, take a nonzero row combination \(y\in\mathbb F_q^S\) with \(k=|\operatorname{supp}y|\le r\). The linear map

\[
s\longmapsto y^\top M_s[S,T^c]
\]

has one row \(y^\top P^j\) for each \(j\in T^c\), where \(P\) is the negacyclic shift. Each such row has exactly \(k\) nonzero coordinates. Across *all* \(N\) shifts, each input coordinate appears in exactly \(k\) rows. Deleting the \(t\) rows indexed by \(T\) can leave at most \(t\) input coordinates completely untouched: each untouched coordinate accounts for \(k\) deleted nonzero incidences, while there are only \(tk\) deleted incidences. Consequently, the retained rows collectively touch at least \(N-t\) input coordinates. If their rank is \(\rho\), a basis of \(\rho\) of these \(k\)-sparse rows must cover the same coordinates, so \(\rho k\ge N-t\). Thus \(\rho\ge\lceil(N-t)/r\rceil\). A uniform \(s\) satisfies \(y^\top M_s[S,T^c]=0\) with probability at most \(q^{-\lceil(N-t)/r\rceil}\). Union-bound over the \((q^r-1)/(q-1)\) projective choices of \(y\), which have identical zero events within each scalar class, to obtain (4).

The first theorem and (4) can be combined by taking the smaller bound. Equation (4) is strongest when \(r,t\) are small. In particular, if \(q\ge N+1\) and \(d=o(\sqrt N)\), a union bound over **all** coefficient sets with \(1\le |S|\) and \(|S|+|T|\le d\) shows that, with probability \(1-q^{-\Omega(N/d)}\) over \(s\), every such view is simultaneously uniform. Explicitly, the failure probability is at most

\[
\sum_{r=1}^{d}\sum_{t=0}^{d-r}
\binom Nr\binom Nt\frac{q^r-1}{q-1}
q^{-\lceil(N-t)/r\rceil}. \tag{5}
\]

For any fixed \(d\), (5) is exponentially small in \(N\) on the \(\log q\) scale. Therefore all bounded-degree moments in the **raw coefficient variables** \((a_0,\ldots,a_{N-1},b_0,\ldots,b_{N-1})\) match the moments of independent uniform coordinates for a typical uniform secret, even with arbitrary independent error. This covers moment statistics formed from a bounded number of raw coordinates per sample. It is not a statement about SOS constraints involving additional unknown secret or quotient variables, nor about features that use all coefficients of \(a\).

## 4. Exact finite checks

Run `python verify_ring_lwe_local_views.py`. The standard-library script checks the matrix identity in (1)–(2) and enumerates every square minor:

| \(N,q\) | explicit \(s^*\) coefficients | square minors checked | zero minors |
|---|---|---:|---:|
| \(4,17\) | \((16,1,10,10)\) | 69 | 0 |
| \(8,97\) | \((83,14,60,63,73,73,63,60)\) | 12,869 | 0 |

For \(N=4,q=17,S=\{0,1\},T=\{0\}\), exhaustive enumeration of all \(17^4=83{,}521\) secrets finds 289 rank failures, a fraction \(1/17^2\) in this finite instance. For a good secret, fixing \(a_0=7\) and an error pair \((1,-1)\), exhaustive enumeration of the remaining \(17^3\) public values sends exactly 17 inputs to each of the \(17^2\) response pairs. These counts test the theorem but do not replace its general proof.

The script also enumerates all 12,608 triples \((S,T,[y])\) with \(N=4,q=17\), \(1\le|S|\) and \(|S|+|T|\le4\), where \([y]\) denotes a projective row combination, and checks the rank lower bound used in (4). No violation occurs.

## 5. Consequence for the polynomial-time search

A method that keeps only a fixed \(t\)-coefficient slice of each \(a\) and an \(r\)-coefficient slice of each \(b\), with \(r+t\le N\), receives an exactly secret-independent distribution for the good-secret event. More samples cannot recover information discarded by that projection. This rules out a direct fixed-coordinate local-histogram route under the stated uniform-secret, split-prime model. It does **not** rule out dense functions of the complete public \(a\), adaptive views, or joint high-order structure across the \(N\) response coordinates. Those remain the relevant targets for a polynomial-time solver.
