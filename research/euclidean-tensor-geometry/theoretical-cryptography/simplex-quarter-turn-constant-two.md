# Leading constant two for the simplex quarter-turn construction

Let \(\Lambda_N=A_{N-1}^{\vee}\simeq P_N\mathbb Z^N\) with its standard Euclidean metric \(D\), where \(P_N\) projects onto \(\mathbf1^\perp\). For odd \(N\), write \(\kappa_2(\Lambda_N,D)\) for the least condition number between \(D\) and a positive metric admitting an integral isometric quarter-turn, that is, some \(J\) with \(J^2=-I\). The convention is the product of squared maximum length ratios of the identity and its inverse. The same optimum is obtained for \(A_{N-1}\) by duality.

**Theorem.** For all odd \(N\to\infty\),
\[
                      \kappa_2(\Lambda_N,D)\le 2\sqrt N+O(1).
\tag{1}
\]
The leading constant 2 is attained asymptotically within the balanced two-scale block-swap construction analyzed below. This improves the upper constant 4 in the [previous fixed-rank simplex estimate](https://github.com/mxym/math/blob/a944701c8e6a14b8de04f9916b21857e896a2624/research/euclidean-tensor-geometry/theoretical-cryptography/cyclotomic-simplex-metric-distortion.md). The global lower bound \((1-o(1))\sqrt N\) from that work is unchanged; in particular 2 is not asserted to be the unrestricted optimal constant.

The change is to arrange the short evaluation directions of the blocks at different simplex vertices before swapping the factors. This eliminates the leading overlap of two rank-one terms. The proof computes the true operator norm relevant to a quarter-turn rather than comparing both metrics separately to an auxiliary product form.

## 1. Integral factors and reference metric

For an individual real \(J^2=-I\), the best condition number over \(J\)-invariant metrics is exactly \(\|J\|_{D\to D}^2\). The lower inequality follows by comparing \(D(Jx)\) and \(D(x)\) through any invariant metric. For the upper one take \(Q(x)=D(x)+D(Jx)\), which is invariant. If \(s=\|J\|_{D\to D}\), the extreme singular values are \(s,s^{-1}\), since the inverse is \(-J\). Hence the relative condition number of \(Q,D\) is \((1+s^2)/(1+s^{-2})=s^2\).

Take \(g\ge3\) odd, \(m_0=g\), and arrange \(g-1\) other block sizes in equal pairs, all at least 2. Let \(N=\sum_{i=0}^{g-1}m_i\). Write \(H_i=\mathbf1^\perp\subset\mathbb R^{m_i}\), \(H=\mathbf1^\perp\subset\mathbb R^g\), and \(U=(U_i)\in\bigoplus_i H_i\). Let \(a_i=P_{m_i}e_{p_i}\) denote the evaluation vector at one chosen anchor \(p_i\) in block \(i\), and \(v_i=P_g e_i\). For the class of an integer vector of length \(N\) modulo all-common integers, let \(U_i\) be its within-block centered vector and \(B\in H\) its list of anchor values after common centering. This gives the integral isomorphism
\[
                 \Lambda_N\simeq\left(\bigoplus_i\Lambda_{m_i}\right)\oplus\Lambda_g.
\]
Indeed each \(U_i\) has a unique integer representative with anchor zero; restoring the anchor entries reconstructs the original vector modulo one common constant.

Define
\[
        F U=\sum_i v_i\langle a_i,U_i\rangle,\qquad C=B-FU.
\]
The original metric is the within-block sum plus the variance of block means:
\[
   D(U,B)=\sum_i\|U_i\|^2+\min_{\beta\in\mathbb R}
                                   \sum_i m_i(C_i-\beta)^2 .
\tag{2}
\]
The equality uses that the block mean differs from its anchor by \(-\langle a_i,U_i\rangle\); projecting the list of means onto \(H\) only changes the common constant. Write \(m_-=\min_i m_i\), \(m_+=\max_i m_i\). Thus (2) is between \(\|U\|^2+m_-\|C\|^2\) and \(\|U\|^2+m_+\|C\|^2\). Since the \(v_i\) form the projected orthonormal coordinate frame on \(H\), \(FF^*\preceq I_H\).

## 2. A shifted swap and a norm bound

Choose an integral orthogonal permutation \(S:H_0\to H\) sending \(a_0\) to \(v_1\), **not** to \(v_0\). The quarter-turn sends \(U_0'=S^{-1}B,\ B'=-S U_0\). Pair the remaining blocks in their equal-size pairs, say \(i\) and \(\pi(i)\); between them use any signed quarter-turn made of a coordinate permutation and its inverse, with the anchor mapped to a coordinate distinct from the other anchor. This is possible in size at least 2. Every block quarter-turn is additive integral, and the whole map has square \(-I\).

For \(i>0\) write \(b_i\) for the signed pullback of the *receiving* block's evaluation vector to \(H_i\). Then \(\|b_i\|\le1\) and
\[
                 |\langle a_i,b_i\rangle|=1/m_i,
\]
because distinct projected coordinate vectors have inner product \(-1/m_i\). Set
\[
 T U=S U_0,\qquad R U=\sum_{i>0}v_{\pi(i)}\langle b_i,U_i\rangle,\qquad
 Q_0 U=v_0\langle v_1,F U\rangle .
\]
Then \(B'-FU'=-(T+R+Q_0)U-v_0\langle v_1,C\rangle\).

Here is the useful covariance comparison on \(H\). We have \(TT^*=I_H\), \(TR^*=0\), and \(RR^*\preceq I_H-v_0v_0^*\) by the projected-coordinate frame identity. Also \(Q_0Q_0^*\preceq v_0v_0^*\) because \(\|F^*v_1\|\le1\). The remaining cross terms satisfy
\[
       \|TQ_0^*\|\le1/g,\qquad \|RQ_0^*\|\le1/m_- .
\tag{3}
\]
For the first, \(TF^*v_1=\langle v_0,v_1\rangle S a_0=-v_1/g\). For the second, \(RF^*v_1\) equals \(\sum_{i>0} v_{\pi(i)}\langle a_i,b_i\rangle\langle v_i,v_1\rangle\). The frame synthesis has norm at most 1 and the last coefficient list without the middle factors has norm at most 1; the middle factors are bounded by \(1/m_-\). Multiplication by \(v_0^*\) costs at most one in both estimates.

It follows for \(K=T+R+Q_0\) that
\[
                       KK^*\preceq(2+2/g+2/m_-)I_H .
\tag{4}
\]
The extra map \(-v_0v_1^*\) on \(C\) has norm at most one. In the weighted input norm \(\|U\|^2+m_-\|C\|^2\), the squared norm of the joint row map \((U,C)\mapsto B'-FU'\) is therefore at most \(2+2/g+3/m_-\), by adding the covariance for \(C/\sqrt{m_-}\) in the rescaled operator. Meanwhile
\(\|U'\|^2=\|B\|^2+\sum_{i>0}\|U_i\|^2\le3\|U\|^2+2\|C\|^2\le3D\), using \(\|F\|\le1\) and \(m_-\ge2\). Equation (2) yields
\[
 \|J\|_{D\to D}^2
              \le 3+m_+\left(2+\frac2g+\frac3{m_-}\right).
\tag{5}
\]

For each odd \(N\ge9\), take \(g\) the largest odd integer at most \(\sqrt N\). The average size for the paired blocks is
\[
        \frac{N-g}{g-1}=g+\frac{N-g^2}{g-1}.
\]
Their sizes can be the floor and ceiling of this average, occurring in equal pairs, since \(N-g\) is even. As \(N<(g+2)^2\), we can use \(m_-=g\) and \(m_+\le g+8\), and \(g=\sqrt N+O(1)\). Then (5) implies (1).

## 3. Lower cost in this construction class

Keep the factor decomposition and require that the external factor and \(U_0\) swap by an integral orthogonal isometry \(S\), and that the other blocks swap in their size-matched pairs by orthogonal coordinate permutations and signs. Now allow *any* anchor alignments in these swaps. In the formula above \(R\) is still supported in the remaining block factors and has synthesis columns \(v_{\pi(i)}\) with per-block eval vectors of squared length \(1-1/m_i\). The correction \(Q_0\) still has its range in the line of \(v_0\), with a possibly different functional.

On any unit \(y\in H\) orthogonal to \(v_0\), \(Q_0^*y=0\) and \(T^*y,R^*y\) are orthogonal. Consequently
\[
 \|K^*y\|^2=1+\sum_{i>0}(1-1/m_i)|\langle v_{\pi(i)},y\rangle|^2
                     \ge2-1/m_- .
\]
Such \(y\) exists because \(g\ge3\). On the real input subspace \(C=0\), (2) gives \(D=\|U\|^2\) and \(D(J(U,FU))\ge m_-\|K U\|^2\). Thus every action in this class has squared operator norm at least \(2m_--1\). With the balanced sizes in Section 2 this is \((2-o(1))\sqrt N\). The lower estimate only concerns the displayed class of actions, not all possible integral \(J\).

For reference, \([A_{N-1}^{\vee}]\)'s simple Gram model \(I-J_{\rm all}/N\) is standard (see, e.g., [Bergé–Martinet, §2](https://jamartin.perso.math.cnrs.fr/berge/monatlat.pdf)). The prior fixed-rank note uses the integral mean decomposition and gives an upper bound with leading constant 4 by comparing to the product metric. Here the one-coordinate shifts and row covariances yield the new bound and the matching leading constant in the constrained construction class. The accompanying checker constructs the integral maps in quotient coordinates, checks their square, and verifies (5) by exact positive definiteness for several finite examples. This is Euclidean lattice geometry, not an average-case cryptographic reduction or a solver.
