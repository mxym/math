# Bipartite uniform signed cubic inverse hardness by transparent subdivision

The [uniform signed cubic inverse theorem](FactorUniformSignedCubicInverse.md) can also require the physical support to be **bipartite**. In particular, for a simple connected bipartite cubic graph with all signed adjacency entries exactly \(\pm1\) on edges, given by a classical succinct circuit, comparing a specified inverse diagonal of \(zI-H\) at **constant additive precision** is PromiseBQP-complete even with a rational scalar shift, norm bounded by six, and inverse norm \(O((\log N)^3)\) on the hard family. This is a structural strengthening of that theorem, not a separate inverse model with variable diagonal or edge magnitudes. The new graphs have global girth **four**, not growing girth. There is also a fixed algebraic scalar-shift variant with inverse-polynomial additive precision, inherited from the exact fixed-shift version of the previous theorem.

The mechanism is an exact transformation of every signed cubic input: subdivide each edge into two unit edges with the correct sign product, and regularize using a **bipartite two-port cap with zero transmission**. Taking an ordinary unweighted double cover of the previous graph would not suffice, because the extra signed-spectrum sector could have eigenvalues above the desired shift.

## 1. A transparent signed bipartite cap

Use two copies \(i=0,1\) of five vertices \(u_i,s_i,t_i,w_{1,i},w_{2,i}\). Connect each of \(u_i,w_{1,i},w_{2,i}\) to both \(s_i,t_i\). Both edges from \(u_i\) are positive; for each \(w_{k,i}\) the edge to \(s_i\) is positive and that to \(t_i\) negative. Also connect \(w_{1,0}\) to \(w_{1,1}\) positively, and \(w_{2,0}\) to \(w_{2,1}\) negatively. The \(u_i\)'s are the degree-two ports, all other vertices cubic. The two copies have opposite bipartition orientations, so the two ports have opposite colors. The cap is simple and connected.

In the normalized symmetric and antisymmetric coordinates of \(s_i,t_i\), the port \(u_i\) couples with weight \(\sqrt2\) only to its own symmetric coordinate. This gives two independent two-site blocks with eigenvalues \(\pm\sqrt2\). Thus the \(2\times2\) port submatrix of the resolvent at any \(z>\sqrt5\) is *exactly*
\[
                     c(z) I_2,\qquad c(z)=\frac{z}{z^2-2}.
\tag{1}
\]
For completeness the rest of the cap also lies below this shift. In the antisymmetric coordinate of \(s_i,t_i\), both incident side bonds have weight \(\sqrt2\). The side coordinate pairs across the copies are respectively the matrices \(X\) and \(-X\), where \(X\) interchanges the copies. Eliminating them from \(zI-H_{\rm cap}\) gives the remaining Schur matrix
\[
      zI - 2(zI-X)^{-1} - 2(zI+X)^{-1}
                  = \left(z-\frac{4z}{z^2-1}\right)I.
\]
It is positive for \(z>\sqrt5\), giving an upper bound \(\sqrt5\) for the whole cap. Bipartiteness makes the lower edge at least \(-\sqrt5\). The absence of port transmission at (1) is exact, not exponentially small through a large cap.

## 2. Graph transform and inverse identity

Let \(H\) be the original signed cubic adjacency on \(N\) vertices. Make two copies of its signed one-subdivision. For each original signed edge \(e=(u,v)\) with sign \(s\), replace it by two edges \(u-m_e-v\) with sign product \(s\), for example signs \(+1,s\) in a predetermined endpoint order. Every original vertex stays cubic, every new \(m_e\) has degree two. Color the two subdivided copies oppositely, putting all original vertices of a copy on one side. For each \(e\) attach a fresh cap with one positive bridge from each \(m_e\) to its assigned cap port, choosing the cap orientation to continue the coloring. This fills every deficit and connects the two copies. The resulting signed adjacency \(\widetilde H\) is simple, connected, cubic and bipartite, with
\[
          \widetilde N=2N+2|E(H)|+10|E(H)|=20N.
\]
The caps contain four-cycles, so its global girth is four.

At \(z>\sqrt5\), eliminate the cap interiors first. By (1), the only resulting change is the diagonal \(z\mapsto z-c(z)\) at each subdivision vertex; in particular the two copies now decouple in the Schur matrix. Write
\[
        \zeta(z)=z-c(z)>0,\qquad
        \varphi(z)=z\,\zeta(z)-3 .
\]
For either copy, the signed incidence matrix \(B\) from original vertices to subdivision vertices has two entries per column whose product is the sign of that edge. Thus \(BB^*=3I+H\) exactly. Eliminating the subdivision block \(\zeta(z)I\) gives, on the original vertices in each copy,
\[
       zI-\frac{3I+H}{\zeta(z)}
                     =\frac{\varphi(z)I-H}{\zeta(z)} .
\tag{2}
\]
Consequently, whenever \(\varphi(z)I-H\) is positive definite, the transformed matrix is positive definite and for the marked original vertex \(v\) in either copy
\[
               ((zI-\widetilde H)^{-1})_{vv}
                     =\zeta(z)\,((\varphi(z)I-H)^{-1})_{vv}.
\tag{3}
\]
The identity uses real physical marked vertices, not a projected state inaccessible to an inverse-diagonal problem.

For \(z\) in a fixed compact subinterval of \((\sqrt5,\infty)\) all cap gaps, \(\zeta(z)\) and bridge norms are uniformly bounded away from their problematic values. The cap attachment is a matching so its bridge matrix has norm at most one; the incidence matrix \(B\) has norm at most \(\sqrt6\) by row/column bounds. Two block triangular factorizations show
\[
       \|(zI-\widetilde H)^{-1}\|
           \le C_0 \max\{1,\|(\varphi(z)I-H)^{-1}\|\}
\tag{4}
\]
with a constant for that interval. One way to see this is the Schur congruence consisting of the interior block, the Schur block, and a triangular shear of norm at most \(1+\|B_{\rm bridge}\|\|(\text{interior})^{-1}\|\); all the shear factors are constant. The scale factor in (2) remains bounded above and below.

## 3. Shift choice and precision

For the original theorem let \(s\) be the scalar shift, in a fixed neighborhood of \(1+\sqrt2\). The function
\[
       \varphi(z)=z^2-\frac{z^2}{z^2-2}-3
\]
is strictly increasing for \(z>\sqrt5\), with derivative \(2z+4z/(z^2-2)^2\). For the shifts \(s\) of interest its unique inverse is in \((5/2,27/10)\) (for sufficiently large padded instances). Explicitly, if \(\varphi(z)=s\),
\[
              z^2=\frac{s+6+\sqrt{s^2+4s+12}}{2}.
\]
Thus \(z\) is easily specified to any desired polynomial bit precision. For the fixed algebraic \(s=1+\sqrt2\) this gives a fixed algebraic \(z\), with exact transformation of the inverse-polynomial readout gap. For the constant precision result choose a **dyadic upper approximation** \(\widehat z\) with error \(O((\log N)^{-10})\). Its transformed source shift \(\varphi(\widehat z)\ge s\) differs from \(s\) by \(O((\log N)^{-10})\); positivity and the source inverse norm promise are not worsened. The resolvent identity, with the original \(O((\log N)^3)\) inverse norm, changes the source inverse diagonal by at most \(O((\log N)^{-4})\). By (3), multiply the original known threshold by \(\zeta(\widehat z)\) and allow that vanishing additive error. The positive scale \(\zeta(\widehat z)\) is bounded away from zero, so a sufficiently small fixed additive precision still suffices. By (4) the inverse norm remains \(O((\log\widetilde N)^3)\); the direct operator norm is \(<6\) by the degree bound and shift range.

All new addresses consist of a copy index, an original vertex or original edge address, and a fixed-size cap code. In the previous reduction the original edges have polynomial-bit direct indices: clock links are indexed by time, work word and transition kind; cap and cable links have a fixed local index at each given host. The large number of endpoint copies never needs to be enumerated. Hence the composition gives a classical polynomial-size neighbor/sign circuit, even with a contiguous typed-block labeling if desired. The PromiseBQP upper bound is exactly the sparse positive inverse calculation of the previous theorem; no external oracle is introduced.

## Scope

This proves a uniform sign-encoded, **exactly** cubic and bipartite restriction of the inverse-diagonal hardness, using only an instancewise scalar diagonal. The older [weighted logarithmic-girth result](FactorHighGirthBoundedInverse.md) remains stronger in global girth and weaker in entry uniformity: the fixed cap here introduces four-cycles. Neither result settles \(\mathsf P\) versus \(\mathsf{BQP}\) or gives unsigned-adjacency hardness (the proof depends on the signs in (1)).


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_bipartite_uniform_signed_inverse.py
~~~

The exact rational checker verifies the two-port cap at five shifts, constructs nine physical transformed graphs from cubic inputs (including nonbipartite inputs), and checks all 4,176 surviving Schur entries at 27 choices of graph and shift. It also directly checks marked inverse entries when the arbitrary test source shifts are above the elementary degree bound.
