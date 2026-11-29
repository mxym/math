# State-size thresholds for iid counts without independent words

A stationary process can have every independent multinomial count law without having independent words. For a single contiguous window we classify exactly which deterministic color-class splits and edge-emitting state sizes allow this, for every alphabet size. For binary words we also classify the stronger observation of **joint counts in every partition into at most \(b\) consecutive blocks**: the exact edge-emitting threshold is \(3b+2\) states, and the exact deterministic-label threshold is \(2b+1\) states of each label. We determine the full range of delays before the first ordered discrepancy in the binary models, and the sharp binary testing horizon for one block. Stationarity concerns the full hidden chain, and all claims concern exact equality of laws.

In the **edge-emitting model**, let \(B_0,B_1\) be nonnegative real \(d\times d\) matrices whose sum \(P\) is stochastic. Start with a positive stationary row law \(\pi\), so \(\pi P=\pi\). The probability of an ordered bit word \(b_1\cdots b_n\) is
\[
                      \pi B_{b_1}\cdots B_{b_n}\mathbf1.
\tag{1}
\]
In the **deterministic state-label model**, choose a fixed \(0/1\) label of every state and observe its labels in stationarity. If \(D_b\) is the diagonal projection onto states of label \(b\), then \(B_b=P D_b\) in (1): this emits the next state's label, with the same word law as the current-state sequence by stationarity. Denote the two class sizes in this model by \(d_0,d_1\).

Let \(p=\Pr(b=1)\in(0,1)\), and let \(K_n\) count ones in the first \(n\) observations. Say the counts are **binomial** if \(K_n\sim\operatorname{Bin}(n,p)\) for every \(n\ge1\). Say the words are **iid** if every binary word has its independent Bernoulli probability. Otherwise the first ordered discrepancy is the least \(n\) at which a word differs.

**Theorem, binary case.**

1. In the edge-emitting model with binomial counts, a non-iid word law is possible exactly when \(d\ge5\). When the word law is not iid, its first ordered discrepancy is at most \(d-1\). This is sharp for every \(d\ge5\).
2. In the deterministic state-label model with binomial counts, a non-iid word law is possible exactly when both \(d_0,d_1\ge3\). Its first ordered discrepancy is then at most \(d-2\), and this is sharp for every such split. In particular the minimum state count is six, with three states of each label.
3. In either model, it suffices to verify the binomial count laws at \(n=1,\ldots,d\) to obtain them at all horizons. This finite testing length is sharp even for the deterministic state-label model with either class nonempty.

The corresponding examples can have strictly positive \(B_0,B_1\) in the edge model, and strictly positive \(P\) in the state model. They work for every prescribed \(p\in(0,1)\) and can be made rational for rational \(p\). In the state model the individual \(P D_b\) of course have their prescribed zero columns. These assertions concern one contiguous window of a stationary binary law, not an arbitrary hidden-state starting distribution. Section 6 treats joint counts of consecutive blocks.

**Theorem, more than two labels.** Suppose every label among \(q\ge3\) has positive stationary mass \(p_i\), and replace “binomial” by the \(\operatorname{Multinomial}(n;p_1,\ldots,p_q)\) count law for all \(n\). For deterministic state labels, a non-iid ordered law with these count laws is possible if and only if at least two distinct label classes each contain at least two states. Thus the minimum total number of hidden states is \(q+2\). In the edge-emitting model it is possible if and only if \(d\ge3\). When possible, both models admit strictly positive examples (subject to the state-label zero-column convention), for every positive mass vector, with an ordered discrepancy already at length two. The first \(d\) count laws still suffice for the all-horizon count test. This theorem does not claim the largest possible discrepancy delay or a sharp count cutoff for general \(q\).

The single-window classifications cover every alphabet size at least two. Their proofs separate: the binary bound uses the projection onto one contrast and the width of a shortest ordered excursion; the multicolor necessity isolates the only potentially nonsingleton color and compares the leading skew transfer with a signed square of that transfer. The stronger binary block result uses the separating power of consecutive sorted runs in a tensor and the graded width of that tensor's realization.

## 1. A common scalar obstruction from the ordered and pooled laws

Decompose the right-hand state vector space as \(\mathbb R\mathbf1\oplus H\), where \(H=\ker\pi\) has dimension \(d-1\). The summand \(\mathbb R\mathbf1\) is identified with its scalar coefficient. Since \(P\mathbf1=\mathbf1\) and \(\pi P=\pi\), the stochastic matrix is diagonal by blocks on this decomposition. Put \(p_1=p,\ p_0=1-p\) and \(\eta_b=2b-1\). The two matrices have block form
\[
                 B_b=\begin{pmatrix}
                      p_b&\eta_b a\\
                      \eta_b b_*&T_b
                      \end{pmatrix}.                         \tag{2}
\]
Here \(a\) is a row on \(H\), \(b_*\) a column in \(H\), and \(T_0,T_1\) are arbitrary endomorphisms of \(H\). The two off-diagonal blocks sum to zero; positivity is not needed for subsequent linear identities.

The count probability generating polynomial is \(\pi M(z)^n\mathbf1\), with
\[
       M(z)=B_0+zB_1=\begin{pmatrix}
                  q(z)&(z-1)a\\
                  (z-1)b_*&T_0+zT_1
                  \end{pmatrix},\qquad q(z)=1-p+pz.
\]
Introduce a separate length variable \(u\). The formal series of these polynomials is the top-left scalar of \((I-uM(z))^{-1}\). Block elimination gives
\[
     \sum_{n\ge0}\pi M(z)^n\mathbf1\,u^n
      =\frac{1}{1-uq(z)-u^2(z-1)^2 R(u,z)},\qquad
     R(u,z)=a(I-u(T_0+zT_1))^{-1}b_* .                         \tag{3}
\]
This identity is formal: the displayed denominators have constant term one in \(u\). Compared with \(1/(1-uq(z))\), the order of a nonzero difference in \(u\) is exactly \(2+\operatorname{ord}_u R\), because the factor \((z-1)^2\) is nonzero and both formal denominators are units. In particular the count laws are binomial exactly when
\[
                  a(T_0+zT_1)^k b_*=0
                    \quad\hbox{as a polynomial in }z
                    \quad(k\ge0).                             \tag{4}
\]
These identities hold in the ordinary polynomial ring, not just at \(z=1\).

The first \(d\) count laws require precisely the coefficients of \(R\) through \(k=d-2\) to vanish. Over \(\mathbb R(z)\), Cayley–Hamilton for the \((d-1)\)-dimensional matrix \(T_0+zT_1\) makes all later coefficients vanish too. The zero-dimensional space gives \(R=0\) immediately. This gives the upper testing horizon in item 3.

In contrast, a word in (1) expands by paths between the two block levels in (2). Any term not wholly in the top level has at least one excursion through \(H\). Entering and leaving contribute the two displayed off-diagonal blocks. For an internal bit string \(v=(v_1,\ldots,v_k)\), the excursion inside \(H\) has amplitude
\[
                              a T_{v_1}\cdots T_{v_k} b_* .
\tag{5}
\]
An empty string has amplitude \(a b_*\). If every such amplitude vanishes, all words are iid. If \(k\) is the minimum length of a nonzero amplitude, all excursions of length below \(k+2\) vanish, and there is a word with nonzero discrepancy at length \(k+2\): choose that internal string and any two end bits, whose entrance and exit signs are nonzero. At this first length, the only possible surviving correction is the single excursion spanning the word, so no further cancellation is possible. This proves that the first ordered discrepancy is exactly \(k+2\). Formula (4) asserts that the **sum** of amplitudes for every fixed internal length and number of ones is zero, not that they vanish individually.

## 2. Sharp bounds for edge emissions

Suppose the first nonzero amplitude (5) has length \(k\). By (4), \(k\ge2\), since the words of length zero or one are each determined by their counts. Put \(V_{-1}=0\) and
\[
          V_j=\operatorname{span}\{T_{v_1}\cdots T_{v_l}b_*:
                                     0\le l\le j\}\subseteq H .
\]
The row \(a\) vanishes on \(V_{k-1}\), and a nonzero amplitude shows \(a\) is nonzero on \(V_k\). Every successive quotient \(Q_j=V_j/V_{j-1}\), \(0\le j\le k\), is nonzero: along a shortest nonzero word, if the column after applying its rightmost \(j\) letters belonged to \(V_{j-1}\), the remaining \(k-j\) letters could only take it into \(V_{k-1}\). In particular \(Q_0\) has dimension one. Each \(T_b\) gives well-defined maps \(Q_{j-1}\to Q_j\).

There must be an intermediate layer \(Q_j\), \(1\le j\le k-1\), of dimension at least two. Otherwise the induced maps between successive earlier quotients are scalar after bases are chosen, and the final map to \(Q_k\) can itself be followed by the induced row \(a\), producing a scalar map from \(Q_{k-1}\). The leading degree-\(k\) pooled coefficient
\[
                         a(xT_0+yT_1)^k b_*
\]
would be a product of \(k\) nonzero linear forms in \(x,y\): any nonzero ordered amplitude requires a nonzero scalar at each stage. Such a product is nonzero over the real polynomial domain, contradicting (4) by homogeneity. Thus
\[
                          d-1=\dim H\ge k+2.
\]
The first discrepancy \(k+2\) is at most \(d-1\), and since \(k\ge2\) we have \(d\ge5\).

For sharpness put \(k=d-3\ge2\). In \(H\) choose a basis consisting of \(v_0\), two first-layer vectors \(x,y\), and one vector \(v_j\) for each \(2\le j\le k\). This is \(1+2+(k-1)=d-1\) vectors. Define the unscaled internal maps by the only nonzero actions
\[
  T_0 v_0=x,\quad T_1 v_0=y,\quad
  T_1x=v_2,\quad T_0y=-v_2,\quad
  T_0v_j=v_{j+1}\ (2\le j<k).
\]
Take \(b_*=v_0\) and \(a=v_k^*\), the corresponding coordinate functional. The pooled square of \(x_0T_0+x_1T_1\) annihilates \(v_0\), since its two length-two terms cancel, and the length-zero and length-one vectors give zero against \(a\). Hence (4) holds. The first nonzero ordered amplitude has length \(k\): a length-two ordered branch gives \(\pm v_2\), and the common subsequent chain reaches \(v_k\) in exactly \(k-2\) more steps.

Use any fixed positive stationary target row \(\pi\), for example the uniform row, and identify this basis with one in \(H=\ker\pi\) using rational coordinates. Multiply both off-diagonal blocks and the internal block of each matrix in (2) by a common \(\epsilon>0\). Their sum is still a stochastic row-sum-one matrix with stationary law \(\pi\). In the original state coordinates, at \(\epsilon=0\) each \(B_b\) is the strictly positive matrix \(p_b\mathbf1\pi\). Thus both remain positive for all sufficiently small positive \(\epsilon\). The identities and first nonzero length are unchanged by scaling; with rational data and rational \(p\), choose a rational \(\epsilon\). This reaches \(k+2=d-1\) as claimed.

## 3. The two color spaces cost two widths in the state model

Let \(C=D_1\) be the projection onto the ones. Put
\[
         w=C\mathbf1-p\mathbf1,\qquad
         H_i=\{v:\operatorname{supp}(v)\subseteq\text{class }i,\ \pi v=0\}.
\]
Then \(H=\mathbb Rw\oplus H_0\oplus H_1\), and \(\dim H_i=d_i-1\). The matrix \(P\) acts as \(1\oplus Z\) in the decomposition of §1, for some \(Z\) on \(H\). On \(H_0,H_1\) the counting tilt \(D(z)=D_0+zD_1\) acts as \(1,z\). Its matrix on the first two scalar coordinates \(\mathbf1,w\) is
\[
                     \begin{pmatrix}
                       q(z)&p(1-p)(z-1)\\
                       z-1&\beta(z)
                     \end{pmatrix},
                  \quad \beta(z)=p+(1-p)z.
\tag{6}
\]
Indeed \(C\mathbf1=p\mathbf1+w\) and \(Cw=(1-p)(p\mathbf1+w)\). Here complements mean blocks, not that \(D(z)\) leaves \(H\) invariant. Let \(D_H(z)\) be the \(H,H\) block, diagonal by the decomposition just given, and let \(e\) and \(e^*\) be the \(w\) coordinate column and row on \(H\). Since \(M(z)=P D(z)\), the binomial criterion (4) becomes
\[
                    e^*(I-u ZD_H(z))^{-1} Z e=0
\tag{7}
\]
(the nonzero scalar \(p(1-p)\) can be removed).

The \(w,w\) entry of \((I-uZD_H(z))^{-1}\) minus \(1\) is \(u\beta(z)\) times the left side of (7), using \(D_H(z)e=\beta(z)e\) in the formal resolvent identity. Thus (7) is equivalent to that diagonal entry being \(1\). On \(\mathbb Rw\oplus (H_0\oplus H_1)\) write
\[
            Z=\begin{pmatrix}\alpha&r\\s&T\end{pmatrix},
            \qquad D_B(z)=P_0+zP_1 ,
\]
where \(P_i\) are the coordinate projections on \(B=H_0\oplus H_1\). A second block elimination gives that diagonal entry as
\[
       \frac{1}{1-u\beta(z)\alpha
                          -u^2\beta(z)rD_B(z)(I-uT D_B(z))^{-1}s}.
\]
It equals \(1\) exactly when \(\alpha=0\) and
\[
                  rD_B(z)(T D_B(z))^{j}s=0
                                  \quad\text{for all }j\ge0 .
\tag{8}
\]
The latter powers encode **first returns to \(w\)** with only \(B\)-vertices strictly inside the return. In particular for a nonempty ordered internal word \(v=v_1\cdots v_l\) define its amplitude
\[
                          F(v)=rP_{v_1}T P_{v_2}\cdots
                                           T P_{v_l}s .
\tag{9}
\]
Then (8) says that for each length and number of ones the amplitudes (9) sum to zero. For \(B=0\) these amplitudes are absent.

The connection to actual ordered words is exact. In (2) for \(P D_b\), the initial transfer from the top scalar block to \(H\) is \(\eta_b p(1-p)e^*\), the ending transfer back is \(\eta_b Z e\), and the internal matrices are \(Z D_{b,H}\). The \(H,H\) block \(D_{b,H}\) acts by a scalar on \(w\) and by \(P_b\) on \(B\). Therefore the contributions inside an \(H\)-excursion can be expanded by whether each internal slot is in \(\mathbb R w\) or in \(B\). The direct one-edge return \(w\to w\) contributes \(\alpha=0\). Each first return with \(B\)-interior contributes exactly the corresponding (9), possibly multiplied by a scalar if a \(w\)-slot comes between two such returns. If all (9) vanish, all \(H\)-excursions vanish and the words are iid. Conversely if \(l\) is the least length with \(F(v)\ne0\), no shorter \(H\)-excursion can survive, and for the word with that internal string and two chosen end bits there is a nonzero discrepancy at length \(l+2\). At this length a surviving excursion cannot contain any intermediate \(w\)-return: it would have to use two nonzero first returns, exceeding the first possible length. It is the single correction with value \(p(1-p)\eta_{b_1}\eta_{b_{l+2}}F(v)\). Thus the exact first discrepancy is \(l+2\).

To bound \(l\), let \(V_0=0\) in \(B\) and let \(V_j\) be the span of
\[
                     P_{v_1}T P_{v_2}\cdots T P_{v_k}s,
                      \qquad 1\le k\le j .
\]
These spaces are invariant under \(P_0,P_1\) and \(P_bT\) maps \(V_j\) into \(V_{j+1}\). The row \(r\) kills \(V_{l-1}\). Along any shortest nonzero word, the column produced after applying the \(j\) rightmost marked positions lies in one color and is nonzero in \(V_j/V_{j-1}\). Otherwise the remaining \(l-j\) operators could only bring it into \(V_{l-1}\). In particular every one of these \(l\) quotients has positive dimension.

By (8), any nonzero amplitude of length \(l\) shares its number of ones with **another**, distinct, nonzero amplitude of the same length. The two words differ at at least two positions, since their numbers of ones agree. At each differing position, counting from the right, the corresponding quotient \(V_j/V_{j-1}\) has a nonzero direction in each of the two color blocks. The two directions are independent, since the projectors descend to the quotient and project onto complementary summands. Consequently
\[
                  \dim B=d-2\ge l+2,\qquad
                  \dim H_0\ge2,\quad\dim H_1\ge2 .
\tag{10}
\]
For the last inequalities, sum the dimensions of the color-\(i\) quotients of the nested color-\(i\) subspaces. This proves both the exact state-count obstruction and the upper delay bound. The two positions explain why a scalar width loss is not enough for the deterministic state model.

## 4. Positive state examples, including the sharp count horizon

Assume \(d_0,d_1\ge3\). Fix a positive row \(\pi\) whose class-1 mass is the prescribed \(p\). Choose an ordinary basis yielding the decomposition in §3. In the two transverse spaces choose distinct basis directions \(x_1,x_2\in H_1\) and \(y_1,y_2\in H_0\). List the remaining \(d-6\) transverse basis directions as \(u_1,\ldots,u_{d-6}\), keeping their given colors.

Define an unscaled signed matrix on \(H\) by its only nonzero **row-to-column** entries along the first-return paths
\[
      w\longrightarrow x_1\longrightarrow y_1
        \longrightarrow u_1\longrightarrow\cdots\longrightarrow u_{d-6}
        \longrightarrow w ,
      \qquad
      w\longrightarrow y_2\longrightarrow x_2
        \longrightarrow u_1\longrightarrow\cdots\longrightarrow u_{d-6}
        \longrightarrow w .
\tag{11}
\]
For \(d=6\) the middle list is empty, so each two-vertex branch returns directly. All entries are \(1\) except the entry leaving \(x_2\), which is \(-1\); the common chain has consistent entries. These are exactly the two first-return paths, and they have equal length and equal internal color counts. Their pooled contributions cancel and there are no other terms in (8). Their opposed orders are distinct. A word choosing the \(x_1,y_1\) color order with the common chain has amplitude \(1\) before scaling, and no shorter word has a nonzero amplitude. Here \(l=2+(d-6)=d-4\), so the first discrepancy is \(d-2\).

Extend this unscaled matrix to the full space by zero on \(\mathbf1\) and let
\[
                          P=\mathbf1\pi+\epsilon Z_0
\]
in the original state coordinates, where \(Z_0\) is that extension. Since \(Z_0\mathbf1=0\) and \(\pi Z_0=0\), \(P\) has the required stationary row and row sums. For all sufficiently small positive \(\epsilon\) it is strictly positive. The cancellation is unchanged and the ordered discrepancy scales nontrivially: for the chosen internal string and end bits both \(1\), its value is \(p(1-p)\epsilon^{l+1}\) above the iid probability. The exponent is the number of return edges of (11). If \(p\) is rational, take rational \(\pi\), basis and \(\epsilon\); for example use an equal division of the prescribed mass inside each class and a rational basis of its row-kernel. The construction works at every listed split.

For sharpness of the finite testing bound (item 3), use any \(d\ge2\) with both labels present. In the same decomposition choose, instead of (11), a single directed cycle through all \(d-1\) basis directions of \(H\), including \(w\), with all entries positive. If \(d=2\) this is a self-loop at \(w\). Use \(P=\mathbf1\pi+\epsilon Z_0\) as before. In (7) a first nonzero \(w\)-return uses exactly \(d-1\) internal \(Z\)-edges, and its scalar polynomial coefficient is nonzero (a product of nonzero mark factors). Thus the first differing count has length \(d\), by (3): the internal series begins in degree \(d-2\). The same example viewed with edge emissions \(P D_b\) gives sharpness there, and if strict positivity of both emitting matrices is wanted, independently flip every emitted bit with a fixed probability \(\theta\in(0,1/2)\). This replaces \(B_b\) by a positive linear combination of \(B_b,B_{1-b}\) and \(p\) by \(\theta+(1-2\theta)p\). On the homogeneous count polynomial in two letter variables, flipping substitutes the two linear forms with coefficient matrix entries \(1-\theta,\theta\) on each row in opposite orders. Its determinant is \(1-2\theta\ne0\), so a discrepancy remains nonzero at exactly the same first horizon. For any desired new \(p\), choose \(\theta<\min(p,1-p)\) and the corresponding old \(p\).

The theorem uses signed internal directions as algebraic coordinates of strictly nonnegative probability models, not signed probabilities. The distinction is essential: the internal cancellation is compatible with strict positivity and stationarity. The earliest ordered discrepancy and the earliest failing count horizon are different questions.


## 5. The exact split criterion for any alphabet of at least three labels

Here use independent commuting marks \(z_1,\ldots,z_q\) for the labels. Summing the homogeneous count polynomials over all lengths gives
\[
                  \pi(I-P D(\mathbf z))^{-1}\mathbf1,
             \qquad D(\mathbf z)=\sum_i z_i D_i               \tag{12}
\]
in the state-label model. Every coefficient represents exactly one length, because every mark is counted with degree one. The independent target series is \(1/(1-\sum_i p_i z_i)\).

### 5.1 Necessity when all the within-label directions lie in one class

Suppose all but at most one color have a single hidden state. Fix a color \(a\) containing the only within-label directions, if any; otherwise take any \(a\). Let \(Q\) be the visible subspace with basis \(q_i=\mathbf1_{\text{class }i}\), and let \(H\) be the subspace of vectors of weighted mean zero within class \(a\), supported on that class. Then the full vector space is \(Q\oplus H\). Its constant column is \(1=\mathbf1\) in the \(Q\) coordinate basis, and the stationary row is \((p,0)\) with \(p=(p_1,\ldots,p_q)\). In this basis write
\[
            P=\begin{pmatrix}1p+A&B\\ C&T\end{pmatrix},
            \quad
            A1=0,\ \ pA=0,\ \ C1=0,\ \ pB=0.                \tag{13}
\]
These identities are exactly the two stochastic stationarity identities, after subtracting \(1p\) in the visible block. In the following equations \(D=\operatorname{diag}(z_i)\) is the visible mark matrix and \(s=z_a\). The marking operator on \(H\) is the scalar \(s\).

Eliminating \(H\) in the formal inverse (12) reduces the visible resolvent to
\[
              (I-(1p+L(s))D)^{-1},
              \qquad L(s)=A+sB(I-sT)^{-1}C .
\tag{14}
\]
The factor \(s\) is on the transition into \(H\); the transition leaving \(H\) carries the visible \(D\). In particular \(L(s)1=0\) and \(pL(s)=0\). Write \(R=(I-L(s)D)^{-1}\). The rank-one resolvent identity, or solving the scalar equation after multiplying by \(R\), gives
\[
    p(I-(1p+L(s))D)^{-1}1=\frac{1}{1-pD R1}.
\]
Indeed \(pR=p\); the invertible series \(1-pDR1\) has constant term one. Thus (12) is the independent count series exactly when
\[
                  \sum_{m\ge1}pD (L(s)D)^m1=0.              \tag{15}
\]
All operations are in the formal commuting ring, and each summand has degree at least \(m+1\).

If \(L(s)\ne0\), let \(K\ne0\) be its coefficient at the smallest power \(s^k\), \(k\ge0\). In total degree \(k+2\) only \(m=1\) contributes to (15), and the result is \(s^k pD K D1=0\). It follows that \(K\) is skew-adjoint for the diagonal weight \(\Pi=\operatorname{diag}(p_i)\), because this quadratic polynomial is \(\mathbf z^{\mathsf T}\Pi K \mathbf z\). Also \(K1=0\) by (13). In total degree \(2k+3\) only \(m=1,2\) can occur. The single-transfer term has the factor \(s^{2k+1}\), whereas the double leading term is \(s^{2k}pD K D K D1\). Take the coefficient of \(s^{2k}\) in that total-degree equation. With \(D_{\rm out}\) the same diagonal matrix but with the \(a\)-entry set to zero, it gives
\[
             pD_{\rm out} K D_{\rm out} K D_{\rm out}1
            =-\sum_{i\ne a}p_i z_i
                            (K D_{\rm out}1)_i^2=0.         \tag{16}
\]
The sign follows from weighted skew-adjointness. For positive choices of all \(z_i\), \(i\ne a\), each term on the right is nonpositive, so the rows of \(K D_{\rm out}1\) outside \(a\) vanish on an open orthant. Linearity forces the outside-by-outside block of \(K\) to be zero. The row-sum condition \(K1=0\) makes its outside-to-\(a\) column entries zero too. Weighted skew-adjointness then kills the remaining row and diagonal. This contradiction proves \(L(s)=0\).

It follows from (14) that \(A=0\) and \(B T^j C=0\) for every \(j\ge0\). These identities force **ordered iid**: an ordered product with no visits to \(H\) uses the rank-one independent transition \(1p\) on visible states. Any excursion into \(H\) and back must have only color \(a\) in its interior, so its transition block between visible states is \(B T^j C\) with the appropriate \(j\); it vanishes. Both endpoints in (12)'s underlying word model are visible. Consequently the word law is iid as claimed. This proof applies without a fixed bound on the size of the single nonsingleton class.

### 5.2 Strict positive construction with two nonsingleton classes

Choose three active colors \(a,b,c\), with \(a,b\) each having at least two states. Fix arbitrary positive class masses \(p_i\) and a positive row \(\pi\) with those masses. Take rows \(d_a=(1,0),\ d_b=(0,1),\ d_c=(-1,-1)\), and \(d_i=0\) for other colors. Let
\[
                e_i=J d_i^{\mathsf T},\qquad
                 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
                 \qquad f=d_c/p_c .
\]
Thus \(\sum d_i=\sum e_i=0\), \(d_i e_j=-d_j e_i\), and at least one such pair is nonzero. In class \(i\), keep the local constant column \(q_i\) and choose the basis of remaining directions to have conditional mean zero for \(\pi\). In \(a,b\) pick one of these directions \(h_i\).

Construct \(U:\mathbb R^2\to\mathbb R^d\) and \(W:\mathbb R^d\to\mathbb R^2\) as follows. The component of \(U\) in class \(i\) is
\[
        q_i\,d_i/p_i
          +\begin{cases}h_i(f-d_i/p_i),&i=a,b,\\0,&\text{otherwise.}\end{cases}
\]
Set \(W q_i=e_i\), and \(W h_i=e_i\) for the two chosen directions; set \(W\) zero on all other nonconstant directions. Then
\[
          \pi D_i U=d_i,\qquad W D_i\mathbf1=e_i,\qquad
          W D_i U=e_i f.                                    \tag{17}
\]
For \(c\) the last equality holds because \(d_c/p_c=f\), and for inactive classes both sides vanish. The first two sums give \(\pi U=0\) and \(W\mathbf1=0\). Therefore \(P=\mathbf1\pi+\epsilon U W\) is a stationary stochastic matrix and is strictly positive for sufficiently small \(\epsilon>0\).

Put \(d(\mathbf z)=\sum_i z_i d_i,\ e(\mathbf z)=\sum_i z_i e_i\). They satisfy \(d(\mathbf z)e(\mathbf z)=0\) over the commuting mark ring, and (17) gives \(W D(\mathbf z)U=e(\mathbf z) f\). In the pooled expansion of \(\pi(P D(\mathbf z))^n\mathbf1\), a leading correction factor \(\epsilon U W D(\mathbf z)\) gives zero by \(\pi U=0\). Otherwise the first consecutive run of \(j\ge1\) such correction factors follows at least one rank-one independent factor \(\mathbf1\pi D(\mathbf z)\). If the run ends before the end, it is followed by that same rank-one factor; if it ends the word it is followed by \(\mathbf1\). In either case its scalar contraction is, apart from constants,
\[
              d(\mathbf z)\bigl(e(\mathbf z) f\bigr)^{j-1}
                                             e(\mathbf z)=0.
\]
For \(j=1\) this is direct skew cancellation; for larger \(j\) the intervening powers preserve the span of \(e(\mathbf z)\). Every pooled correction vanishes. However the ordered pair \(i,j\) has probability
\[
                            p_i p_j+\epsilon d_i e_j,
\]
so some length-two word differs. Thus all counts are exactly multinomial, but pair order already detects dependence. The basis, masses and perturbation can all be rational for rational \(p_i\), and any further states in any class may carry zero additional directions in the construction.

### 5.3 Edge-emitting classification for more than two labels

For \(q\) edge labels, the same stationary splitting \(1\oplus H\) as in §1 gives matrices with scalar entries \(p_i\), rows \(a_i\), columns \(b_i\), and internal blocks \(T_i\); \(\sum_i a_i=\sum_i b_i=0\). Set \(a(\mathbf z)=\sum_i z_i a_i,\ b(\mathbf z)=\sum_i z_i b_i,\ T(\mathbf z)=\sum_i z_i T_i\). The pooled correction is zero exactly when the scalar transfer \(a(\mathbf z)(I-T(\mathbf z))^{-1}b(\mathbf z)\) is zero. This follows by the same Schur argument as (3), with homogeneous marks. To see the finite testing statement, retain a separate length variable \(u\): the difference order is \(2+\operatorname{ord}_u a(\mathbf z)(I-uT(\mathbf z))^{-1}b(\mathbf z)\). The internal dimension is \(d-1\), so Cayley–Hamilton over \(\mathbb R(\mathbf z)\) again gives the upper cutoff \(d\). The state model is the specialization \(B_i=P D_i\). If \(d\le2\), the internal dimension is at most one. In dimension one, the correction is a product of the two scalar linear forms and a scalar unit. Exact count matching forces one linear form identically zero, so one entire family of off-diagonal blocks vanishes; the word law is iid. The zero-dimensional case is immediate.

If \(d\ge3\), take two directions in \(H\), use the rows \(d_i\) and columns \(e_i\) above as \(a_i,b_i\) on these directions, and use all internal blocks \(T_i=0\). Scale the off-diagonal entries by \(\epsilon>0\). The stochastic stationary sum is the rank-one matrix \(\mathbf1\pi\), and every \(B_i\) is strictly positive in original coordinates for small enough \(\epsilon\) since at zero it is \(p_i\mathbf1\pi\). The pooled correction is \(d(\mathbf z)e(\mathbf z)=0\), but an ordered pair changes by \(\epsilon^2 d_i e_j\). This proves the remaining exact state threshold.

These constructions and obstructions concern iid count laws of all single windows of the stationary process. They neither imply joint independence of window counts nor apply to arbitrary nonstationary starting laws.

## 6. Sharp binary thresholds for joint counts in consecutive blocks

Fix an integer \(b\ge1\). For every \(1\le r\le b\) and every list of positive lengths \(n_1,\ldots,n_r\), split a single stationary word of length \(\sum_i n_i\) into those consecutive blocks. We require the joint law of the \(r\) counts to be the product of \(\operatorname{Bin}(n_i,p)\) laws. Thus the requirement includes the single-window count laws and is stronger than asking for the correct marginal in each block.

**Theorem (binary block thresholds).** Under this requirement, the following bounds are exact.

| Model | Non-iid words possible precisely when | First ordered discrepancy if non-iid |
|---|---|---|
| Edge emitting | \(d\ge3b+2\) | between \(2b+2\) and \(d-b\) |
| Deterministic state labels | \(d_0,d_1\ge2b+1\) | between \(2b+2\) and \(d-2b\) |

Every integer delay in the indicated interval is attained for each admissible size or split and each prescribed \(0<p<1\). The edge emission matrices, or the hidden transition matrix in the state model, can again be strictly positive. They can be rational for rational \(p\). This is only a fixed bound on the number of consecutive blocks; it does not impose iid laws for arbitrary finite selections of observation times. The more-than-two-label theorem is still only for one block. The sharp finite testing horizon in the earlier theorem concerns one block only.

### 6.1 Detecting a nonzero leading tensor

For a real array \(f(w)\) on binary words of length \(k\ge1\) and a consecutive partition \(\mathcal C=(I_1,\ldots,I_r)\) of these \(k\) positions, put
\[
       S_{\mathcal C}(f)(z_1,\ldots,z_r)
       =\sum_w f(w)\prod_{\nu=1}^r z_\nu^{\#1(w|_{I_\nu})}.
\tag{18}
\]
If \(f\ne0\), some such polynomial with at most \(\lfloor k/2\rfloor+1\) blocks is nonzero. In fact order the words lexicographically with \(0<1\). For each word \(w\), choose a partition by cutting exactly between the letters at every adjacent descent \(10\) of \(w\); these pairs are disjoint, so there are at most \(\lfloor k/2\rfloor\) cuts. Choose the coefficient in (18) with the count vector of \(w\) for this partition. Among possible contributors to that coefficient, \(w\) is the lexicographically least, since within each block \(w\) is the sorted word with the prescribed count. Its coefficient in this linear measurement is one. These rows, one per word and allowed to use different length compositions, give a unit upper triangular matrix on the word coefficients. Equivalently, the row for the lexicographically largest nonzero coefficient of \(f\) detects it.

For comparison, for each \(b\) the nonzero tensor given by the concatenation of \(b\) copies of \(10-01\) is invisible to all tests with at most \(b\) blocks. More generally a product of \(b\) such signed pairs with any fixed words between or around the pairs is invisible: at least one pair is not separated by a cut, and switching its two letters leaves that count monomial unchanged and reverses the coefficient's sign.

One can identify the whole kernel of these tests in any fixed degree. In the free associative algebra on \(0,1\) over \(\mathbb R\), let \(I\) be the two-sided ideal generated by \(10-01\). The preceding switching proves \((I^b)_k\) belongs to the common kernel for length \(k\). For each word with at least \(b\) descents, replace the first \(b\) adjacent \(10\) pairs by \(10-01\). These are disjoint substitutions and the resulting vectors lie in \((I^b)_k\); they are independent because their distinct lexicographically greatest terms are the original words. The rows constructed above for all words with fewer than \(b\) descents are independent and use at most \(b\) blocks. Their number plus the number of independent vectors in \((I^b)_k\) just exhibited is \(2^k\). Thus the kernel is exactly \((I^b)_k\). In particular the least degree with a nonzero kernel is \(2b\). We use the direct detecting partitions again below, since they also control what happens when tensor factors are recombined.

### 6.2 From joint block laws to invisibility of the first excursion

In the edge model, let \(k\) be the least length with nonzero \(aT_{w_1}\cdots T_{w_k}b_*\). By §1 the first full discrepancy has length \(k+2\); only the full excursion survives at that length. In the state model, the single-block law forces \(\alpha=0\) by §3. Let \(k\) now be the least length with nonzero \(F(w)\) from (9); again the first discrepancy has length \(k+2\), with only the full excursion. For both models the internal coefficient array at that length is thus nonzero. If there is no nonzero excursion, the word law is iid, so only finite \(k\) is relevant. By the binary single-block result \(k\ge2\).

For any partition of the \(k\) internal positions into at most \(b\) blocks, append the initial outside position to the first block and the final outside position to the last block. Mark these two positions with variables \(z_1\) and \(z_r\). The contribution of the two endpoint signs is \((z_1-1)(z_r-1)\), also multiplied by \(p(1-p)\) in the state model. This formula includes \(r=1\), when the two variables are the same. The joint block law forces the product of this nonzero factor and the pooled polynomial of the internal array to vanish identically. Over the real polynomial ring the internal polynomial is therefore identically zero. Since the partition was arbitrary, the leading internal tensor is invisible to all tests with at most \(b\) blocks. The detection result gives \(k\ge2b\).

### 6.3 Edge width from one-dimensional cuts

Use the graded spaces \(Q_0,\ldots,Q_k\) of §2 for that leading length. Applying the induced maps \(Q_{j-1}\to Q_j\) from right to left, then the induced row on \(Q_k\), gives the actual coefficients of \(f(w)=aT_{w_1}\cdots T_{w_k}b_*\): at each step a representative chosen differently only changes the final vector by an element of \(V_{k-1}\), killed by \(a\). At each internal cut \(1\le j<k\) with \(\dim Q_j=1\), choose a nonzero basis vector there. A contraction through this line separates by taking the scalar coordinate on one side and inserting the basis vector on the other. Using all these cuts writes the full tensor as the concatenation of nonzero scalar tensors of consecutive lengths \(L_1,\ldots,L_s\ge1\) with \(\sum_i L_i=k\), in chronological word order. Each factor must be nonzero because otherwise the original tensor would vanish.

Choose the detecting partition from §6.1 for each factor. At each factor boundary merge the last block on the left with the first block on the right. The resulting number of blocks is at most
\[
                              1+\sum_{i=1}^s\lfloor L_i/2\rfloor .
\tag{19}
\]
The new pooling polynomial is the product of the old ones after identifying the variables of the merged blocks: their concatenation has coefficients equal to the product of the factor coefficients. Even if some factor has only one block and merges continue through it, each resulting block meets a given factor in at most one of its original blocks. Indeed the merging takes only boundary adjacencies in a linear list, never an adjacency internal to a factor. The substitution is thus injective on the variables of each factor separately. Every factor polynomial remains nonzero under that renaming, and their product remains nonzero. Invisibility therefore implies \(\sum_i\lfloor L_i/2\rfloor\ge b\).

The \(k+1\) graded spaces are nonzero. Among the internal spaces, exactly \(\sum_i(L_i-1)\) were not cut, hence had dimension at least two. Thus
\[
         d-1 \ \ge\ k+1+\sum_i(L_i-1)
               \ \ge\ k+1+\sum_i\lfloor L_i/2\rfloor
               \ \ge\ k+1+b .
\tag{20}
\]
This gives \(d\ge3b+2\) and \(k+2\le d-b\).

### 6.4 State-label width from variable positions

For the leading state-label tensor \(F\) of length \(k\), call a position variable if both bits occur there among words with nonzero coefficient; let \(m\) be the number of such positions. Delete the fixed-bit positions, whose values are common to the support. The resulting length-\(m\) array is still nonzero, because the deletion is injective on the support. A consecutive partition of those \(m\) positions lifts to a consecutive partition of the full string with the same number of blocks: place every cut immediately before the first variable position of the new block. The original pooling is then the reduced pooling times a monomial determined by the fixed bits. If \(m=0\), the tensor has a single supported word and is detected by one block. Otherwise invisibility of \(F\) implies invisibility of the reduced tensor, and §6.1 gives \(m\ge2b\).

For each color and each variable position take a shortest nonzero word with that color at the position. Counting positions from the right, the column at that layer gives a nonzero graded direction in the indicated color, by the projection and shortening argument of §3. Therefore the two color directions at a variable position are independent. Summing graded dimensions within each color, and summing total dimensions across the \(k\) grades, yields
\[
             d_i-1=\dim H_i\ge m\ge 2b,\qquad
             d-2=\dim B\ge k+m\ge k+2b .
\tag{21}
\]
Thus \(k+2\le d-2b\), and both classes need at least \(2b+1\) states.

### 6.5 Positive examples realizing all delays

For edge emissions use \(1+3b\) internal directions \(v_0\) and \(x_j,y_j,v_j\) for \(1\le j\le b\). Put
\[
  T_0v_{j-1}=x_j,\quad T_1v_{j-1}=y_j,\quad
  T_1x_j=v_j,\quad T_0y_j=-v_j .
\tag{22}
\]
After \(v_b\) append a chain of as many additional directions as desired within the state budget, each using only \(T_0\). All unspecified actions are zero and remaining dimensions can be unused. Take \(b_*=v_0\) and \(a\) the dual of the last direction on the chain (of \(v_b\) if there is no tail). The only nonzero internal length is \(2b\) plus the tail length. At that length the coefficient array is exactly a concatenation of \(b\) signed pairs, together with fixed zeros, in the reversed order from the actions on columns. For any sequence of consecutive block marks with at most \(b\) blocks, the mark sequence restricted to an excursion's internal positions still has at most \(b\) blocks; its pooled scalar transfer is zero by §6.1. The top/H expansion of the full pooled matrix product can be grouped by the time positions where it enters and leaves \(H\). For any group that visits \(H\), the first pooled excursion vanishes, irrespective of the other factors on disjoint positions. The group with no visits to \(H\) gives the iid law. Scaling as in §2 gives positive stationary examples and preserves the length and cancellations.

For deterministic state labels, in \(B\) allocate four directions to each signed pair, two in each color. Describe the map \(Z\) by its nonzero actions from column to row. From \(w\) go to both starts of the first pair. In a pair one branch visits two directions in order \(1,0\), and one visits two different directions in order \(0,1\), with signs \(+1,-1\) on their internal arrows, respectively. From either endpoint of a pair, go to both starts of the next pair with coefficient one. From the final endpoints go through a common tail, using as many of the extra transverse directions as desired, then return to \(w\). With no tail go directly to \(w\); all remaining actions are zero, including \(\alpha=0\). Tail directions retain their assigned colors. Thus the only nonzero first-return length has \(k=2b\) plus the tail length in (9), and \(F\) at that length is a product of \(b\) signed pairs with a fixed-color word, up to reversal of chronological order and an overall sign. As before it vanishes upon pooling within any at most \(b\) blocks. In an \(H\)-excursion of the full product, expand over the visits to \(w\) between consecutive first returns, as in §3. Each first return is summed over the letters at its own consecutive interior positions; these sets and the positions of the scalar factors at \(w\)-slots and the excursion endpoints are disjoint. The direct return is zero, and every nonempty \(B\)-interior return vanishes after pooling, even when its mark sequence uses several block variables. This proves the exact joint laws at all window lengths. Choosing a positive \(\pi\) with the prescribed masses and scaling \(Z\) as in §4 realizes the construction as a positive stationary transition matrix in the ordinary state coordinates.

With no added tail directions these examples first differ at length \(2b+2\). The edge model has up to \(d-(3b+2)\) tail directions available, and the state model up to \((d_0-(2b+1))+(d_1-(2b+1))=d-4b-2\). Each single added direction delays the first discrepancy by one, and directions not needed for a given tail may remain unused. This attains both upper bounds and every intermediate delay.
