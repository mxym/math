# Public-coefficient mixing changes the broad-noise comparison exponent

For a fixed public coefficient, changing a finite wrapped Gaussian location family to a relabeled family can require a power loss \(b^\beta\) with \(\beta>1\). Allowing the public coefficient itself to change in the *joint* statistical comparison makes the leading exponent exactly one for every prescribed state permutation, at fixed odd prime and fixed dyadic dimension. However, the leading constant is one only for ring-semilinear symmetries. In particular the fixed-coefficient power obstruction, exact same-noise rigidity, and joint broad-noise achievability are distinct statements.

This is an abstract statistical ordering of two specified single-row families. The comparison is required for all their states, but the maps, group, and family laws are given. No hidden-parameter inference, key recovery, efficient sampler, concrete scheme, or oracle reduction is considered. There is no dimension-uniform guarantee.

## 1. Joint experiment and theorem

Let \(d\) be a power of two, \(q\) a fixed odd prime, \(R=\mathbb F_q[X]/(X^d+1)\), and \(\pi:R\to R\) a prescribed permutation. Write \(\Omega=R\times\mathbb T^d\) and \(\nu_0=U_R\otimes\text{Haar}\). At state \(h\in R\), the joint law \(P_{b,h}\) has density relative to \(\nu_0\)
\[
      p_{b,h}(a,x)=\sum_{k\in\mathbb Z^d}
               b^{\|k\|^2} e^{2\pi\mathrm{i} k\cdot(x-ah/q)} .
\]
The quotient \(ah/q\) means the coefficient residues placed on the \(q\)-grid. Let \(B^{\rm joint}_\pi(b)\) be the supremum of \(b'\in[0,1)\) for which some Borel Markov kernel on \(\Omega\) maps \(P_{b,h}\) precisely to \(P_{b',\pi(h)}\) for every \(h\). The kernel may change both coordinates. At zero the Gaussian series is Haar.

For \(v,u\in R\) let \(C_\pi(v,u)=|R|^{-1}\sum_h e^{2\pi\mathrm{i}(\langle v,h\rangle-\langle u,\pi(h)\rangle)/q}\), where \(\langle\ ,\ \rangle\) is the coefficient dot product. Put \(\bar a=a(X^{-1})\). For each nonzero \(v\) define the bounded first-harmonic function
\[
       S_v(a,x)=\sum_{\substack{0\le j<d,\ \epsilon=\pm1\\
                                  \epsilon\bar a X^j=v}}
                              e^{2\pi\mathrm{i}\epsilon x_j},
        \qquad S^\pi_v=\sum_{u\ne0} C_\pi(v,u) S_u .
\]
The sharp leading constant \(c^{\rm joint}_\pi\) is the largest \(c\ge0\) such that a coupling of \(\nu_0\) with itself, on \((Z,Z')\in\Omega^2\), has
\[
            \mathbb E[S_v(Z)\mid Z']=c\,S^\pi_v(Z')
                                      \quad\text{for every }v\ne0.   \tag{1}
\]
For every fixed \(q,d,\pi\),
\[
           B^{\rm joint}_\pi(b)=(c^{\rm joint}_\pi+o(1))b,
              \qquad 0<c^{\rm joint}_\pi\le1                       \tag{2}
\]
as \(b\downarrow0\). In fact every \(c<c^{\rm joint}_\pi\) is achievable exactly at \(b'=cb\) for all sufficiently small \(b\). Further,
\[
          c^{\rm joint}_\pi=1
          \quad\Longleftrightarrow\quad
                \pi(h)=v_0+w\,\sigma_j(h),\
                   w\in R^\times,\quad
                   j\in(\mathbb Z/2d)^\times,                     \tag{3}
\]
where \(\sigma_j(X)=X^j\). This is the familiar exact same-width symmetry group; (3) adds that no other permutation can even retain unit leading constant in the joint broad-noise limit.

This is a comparison in the sense of [Blackwell](https://doi.org/10.1214/aoms/1177729032), not a claim about the cost of a conversion. In [LPR's scalar dual Ring-LWE format](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf), the dyadic canonical spherical coefficient noise gives such a family after rescaling the torus. The [fixed-coefficient comparison](https://github.com/mxym/math/blob/490f51226ebc05e18b698c09271820f1f3353493/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-location-transport-frontier.md) has a generally different exponent. The [same-width joint rigidity theorem](https://github.com/mxym/math/blob/490f51226ebc05e18b698c09271820f1f3353493/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-joint-sample-symmetries.md) gives the symmetry group for exact \(b'=b\); it does not address the positive comparison for every permutation or the leading-constant boundary. The first-harmonic support mechanism also appears in [the independent-design obstruction](https://github.com/mxym/math/blob/490f51226ebc05e18b698c09271820f1f3353493/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-independent-design-splitting-obstruction.md), for a different output family.

## 2. The exact equations and first-order coupling

For every \(v\in R\) define
\[
 \Phi_{v,b}(a,x)=\sum_{\substack{k\in\mathbb Z^d\\\bar a(k\bmod q)=v}}
                       b^{\|k\|^2}e^{2\pi\mathrm{i}k\cdot x},
 \qquad
 \Psi_{v,b'}=\sum_{u\in R}C_\pi(v,u)\Phi_{u,b'}.
\]
These are the finite state-Fourier coefficients of the source and relabeled target densities respectively, since multiplication by \(\bar a\) is adjoint to multiplication by \(a\) in the power basis. For a kernel with \(\lambda_b(dz,dz')=\nu_0(dz)K(z,dz')\), exact comparison is equivalent to
\[
       \int \Phi_{v,b}(z) g(z')\,d\lambda_b
                =\int \Psi_{v,b'}(z')g(z')\,d\nu_0(z')                 \tag{4}
\]
for all \(v\) and continuous \(g\). This follows by Fourier inversion over the finite state set. For \(v\ne0\), the expansion
\(\Phi_{v,b}=b S_v+O_d(b^2)\) is uniform on \(\Omega\); all harmonics of squared norm at least two sum absolutely to \(O_d(b^2)\). At \(v=0\) one has \(\Phi_{0,b}=1+O_d(b)\). Since \(\pi\) preserves uniform counting, \(C_\pi(v,0)=C_\pi(0,v)=0\) for \(v\ne0\) and \(C_\pi(0,0)=1\).

First, (4) bounds every feasible \(b'\) by \(O_{\pi,q,d}(b)\): choose any nonzero \(u\), any \(v\) with \(C_\pi(v,u)\ne0\), and \(g(a',y)=\mathbf1_{\bar a'=u}e^{-2\pi\mathrm{i}y_0}\). The right side is exactly \(b'C_\pi(v,u)/|R|\), whereas the left side is bounded by \(\|\Phi_{v,b}\|_\infty=O_d(b)\). If along a feasible sequence \(b'/b\to c\), take a weak limit of \(\lambda_b\) on the compact product. The \(v=0\) equation in (4) gives second marginal \(\nu_0\); the first is already \(\nu_0\). For \(v\ne0\), divide by \(b\), use the uniform expansions and weak convergence on the continuous score functions. The limiting equations are (1). This proves the upper limit in (2).

For the positive direction it is useful to give exact dual functions. For \(v\ne0\) let \(\phi^0_v(a,x)=|R|\mathbf1_{\bar a=v}e^{-2\pi\mathrm{i}x_0}\), and set \(\phi_v=(\phi^0_v+\overline{\phi^0_{-v}})/2\), \(\phi_0=1\). Haar character orthogonality gives
\[
 \int \Phi_{w,b}\phi_v\,d\nu_0=
  \begin{cases}
     b\,\mathbf1_{w=v},&v\ne0,\\
     \mathbf1_{w=0},&v=0 .
  \end{cases}                                                       \tag{5}
\]
In particular \(\int S_w\phi_v\,d\nu_0=\mathbf1_{w=v}\) for \(w,v\ne0\); all those scores and dual functions have zero mean. For small \(c>0\), the real bounded density \(1+c\sum_{v\ne0}\phi_v(z)S^\pi_v(z')\) relative to \(\nu_0\otimes\nu_0\) is positive, has the two marginals, and gives (1). Feasibility is closed by compactness, and mixing with the independent coupling preserves feasibility for every smaller constant. The bound \(c\le1\) follows in §3, so the supremum is a feasible positive constant.

Fix \(0<c'<c^{\rm joint}_\pi\) and an achievable \(c>c'\) in (1). Mix the coupling for \(c\) with the independent one in proportion \(\epsilon=1-c'/c>0\) for the independent component; the new coupling \(\lambda_0\) has (1) at \(c'\) and dominates \(\epsilon\,\nu_0\otimes\nu_0\) as a measure. For \(b'=c'b\), let
\[
 R_v(z')=\frac{\Psi_{v,b'}(z')-
                      \mathbb E_{\lambda_0}[\Phi_{v,b}(Z)\mid Z'=z']}
                  {b} \quad(v\ne0),
\]
and use the same difference without dividing by \(b\) for \(v=0\). By the uniform expansions and the limiting coupling condition, all \(R_v=o(1)\) in \(L^\infty(\nu_0)\). Also \(\int R_v\,d\nu_0=0\), since the \(\Phi,\Psi\) means are the correct state-Fourier averages and both marginals of \(\lambda_0\) are \(\nu_0\).

Add to \(\lambda_0\) the signed density \(\sum_v\phi_v(z)R_v(z')\) against the product reference. It is real by complex conjugation, bounded in modulus by \(o(1)\) at fixed \(q,d\), and has zero first marginal. The positive independent part of \(\lambda_0\) therefore makes the corrected measure nonnegative for sufficiently small \(b\). It disintegrates into a Borel kernel with first marginal \(\nu_0\), and (5) shows the correction enforces (4) at every state-Fourier coefficient. The case \(c'=0\) just ignores the input. This proves exact achievability and (2), with no algorithmic assertion about growing parameters.

## 3. The unit boundary preserves signed rotation tori

Multiplication by \(X\) is a signed shift, and for every distinct \(i,j\) modulo \(2d\) the element \(X^i-X^j\) is a unit: every root of \(X^d+1\) has exact order \(2d\) and is simple. It follows that every nonzero \(a\) has a signed rotation orbit \(O(\bar a)=\{\bar a X^j:0\le j<2d\}\) of size \(2d\).

Under \(\nu_0\), the nonzero score functions \(S_v\) are orthogonal, and each has \(L^2\) norm squared \(2d/|R|\). For a given \(a\ne0\), at most one axis with sign contributes to each score, and distinct scores at that \(a\) have distinct Haar characters. For a given \(v\ne0\), exactly \(2d\) choices of \(a\) give a nonzero score. The matrix \(C_\pi\) on the nonzero indices is unitary because it is a change of character basis induced by a finite-state permutation. Thus \(\mathbb E\|S^\pi\|^2=\mathbb E\|S\|^2>0\). Conditional Jensen applied to (1) gives \(c\le1\), and equality forces \(S(Z)=C_\pi S(Z')\) almost surely.

The support of the score distribution is the union of zero and a family of disjoint tori, one for each signed rotation orbit \(O\). On the torus for \(O\) the coordinates indexed by \(O\) have unit modulus, opposite indices are conjugates, and the \(d\) phases are free; all other coordinates are zero. Each torus is connected, separated from the others, and spans its complex coordinate space. Since \(C_\pi\) preserves the distribution of scores at equality, it maps each connected torus to a torus and the respective coordinate spaces onto each other. On such a torus each output coordinate is a linear combination of the independently variable unit phases and their conjugates with constant modulus one. This forces a single signed phase: conditioning on any one phase in the squared modulus shows that its two coefficients \(a,b\) satisfy \(a\bar b=0\); conditioning on any two phases then excludes a nonzero contribution from both. Thus \(C_\pi\) is monomial on nonzero characters and permutes the signed rotation orbits.

A permutation whose character pullback is monomial is affine as an additive map: evaluating each character at zero fixes its phase, then the character product rule says that \(\pi-\pi(0)\) is additive since characters separate points. Over the prime field this is \(F_q\)-linear. Its transpose \(L\) therefore permutes the signed rotation orbits. We now classify these \(L\)'s in dyadic dimension, using the following short argument.

Let \(J\) be multiplication by \(X\), and \(D=LJL^{-1}\). For every nonzero \(x\), \(D x\) belongs to the \(J\)-orbit of \(x\). The \(2d\) subspaces \(\ker(D-J^j)\) therefore cover all nonzero vectors and intersect pairwise only at zero. If none is full and the largest dimension \(r\) is at most \(d/2\), they cannot cover for \(d\ge4\): \(q^{d/2}>2d\) for odd \(q\ge3\), dyadic \(d\ge4\). If \(r>d/2\), each other dimension is at most \(d-r\) and the total nonzero count is at most \(q^{d-1}+(2d-1)q^{d/2-1}<q^d-1\). For \(d=2,q\ge5\) the first count still works, and \(r>1\) is already full dimension. For \(d=2,q=3\), \(D\) is similar to \(J\) with irreducible polynomial \(X^2+1\), so neither of the subspaces for \(J^j=I,-I\) contains a nonzero vector; the two others cannot cover if proper. Dimension one is immediate since \(J=-I\).

Consequently \(D=J^j\) for some \(j\) with \(\gcd(j,2d)=1\) by the order of \(D\). From \(LJ=J^jL\), evaluation on the basis \(1,X,\ldots,X^{d-1}\) gives \(L(u)=L(1)\sigma_j(u)\); the multiplier is a unit by invertibility. The same form holds on taking the coefficient adjoint, since the adjoint of a multiplier is its conjugate and \(\sigma_j\) is a signed orthogonal permutation. This proves necessity in (3).

Conversely, a label translation, a unit multiplier, and a ring automorphism all admit an exact same-width comparison. For \(\pi(h)=v_0+w\sigma_j(h)\), choose \(a'=\sigma_j(a)w^{-1}\) and \(x'=\sigma_j(x)+a'v_0/q\), with the signed coefficient action of \(\sigma_j\) on the torus. Uniform coefficients remain uniform, and spherical wrapped error is invariant under the signed permutation. Thus \(b'=b\) is feasible, and the leading constant equals one.

The positive statement (2) permits the public coordinate itself to change jointly with the response in the comparison, unlike conditioning on a fixed public coefficient. It is not a quantitative bound uniform in \(q,d\), and its proof gives no classical- or quantum-time implementation of the broad-noise comparison in the general growing model. In particular it neither solves nor reparameterizes standard Ring-LWE search or decision by an oracle construction.
