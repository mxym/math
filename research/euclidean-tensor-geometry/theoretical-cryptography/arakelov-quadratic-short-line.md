# The Arakelov maximum when the short vectors lie over an imaginary quadratic field

An archimedean size gap outside an imaginary quadratic subfield forces all short vectors of each competing ideal into a single complex line. A relative ideal norm then controls that line uniformly, including when the field is not CM.

Let \(K\) contain an imaginary quadratic field \(F\), with \(d=[K:\mathbb Q]\ge6\); \(K\) is necessarily totally imaginary. Define the house \(\|x\|_{\rm house}=\max_\sigma|\sigma(x)|\) and
$$
 L=\frac32,\qquad
 H_d^2=\frac{dL}{4}\left(\frac{dL}{d-1}\right)^{d-1}.
\tag{1}
$$
For degree-zero Arakelov data \(D=(I,w)\), with weights equal at conjugate embeddings and \(\prod_\sigma w_\sigma=N_K(I)^{-2}\), use
$$
 E_{I,w}(x)=\frac1d\sum_\sigma w_\sigma|\sigma(x)|^2,\qquad
 \Theta_K(t;D)=\sum_{x\in I}e^{-t E_{I,w}(x)} .
$$

**Theorem.** Suppose \(\|x\|_{\rm house}>H_d\) for every \(x\in O_K\setminus F\). For all \(t\ge3d\), \(\Theta_K(t;\cdot)\) has a unique globally maximizing degree-zero class, and it is in the principal ideal component. If \(K/\mathbb Q\) is Galois, it is the trivial class. There is no hypothesis on a class number or a regulator, or on the size of \(F\)'s discriminant.

**Corollary.** For each fixed odd prime \(\ell\), the standard \(t=\pi d\) [van der Geer–Schoof maximum, §5](https://reneschoof.github.io/arakelov.pdf) holds with uniqueness for every totally imaginary Galois extension of group \(D_{2\ell}\), \(d=2\ell\), satisfying
$$
 |\Delta_K|>\left(2\bigl(1+\tbinom d2\bigr)H_d\right)^{d(d-1)}.
\tag{2}
$$
Thus for each such degree the potential exceptions are an explicit finite set. These \(D_{2\ell}\) fields are non-CM since complex conjugation is a noncentral reflection. In particular this includes all sufficiently large discriminants in the totally imaginary \(S_3\) sextic family. The bound is a sufficient cutoff, not a prediction of exceptions or a verification of all the remaining fields.

## 1. Relative short-line lemma

Take one of each pair of complex embeddings and put \(m=d/2=[K:F]\). For a nonzero \(\alpha\in I\), let
\(j=|N_K(\alpha)|/N_K(I)\in\mathbb Z_{\ge1}\), the norm of the integral ideal \(\mathfrak j=(\alpha)I^{-1}\). Since \(jO_K\subseteq\mathfrak j\), one has \(j\mathfrak j^{-1}\subseteq O_K\). Thus \(j y/\alpha\) is integral for every \(y\in I\).

Suppose \(E_{I,w}(\alpha)\le L\) and \(E_{I,w}(y)\le L\). For the \(m\) complex places write \(\omega_i=w_i|\sigma_i(\alpha)|^2\). Then \(\sum_i\omega_i\le mL\) and \(\prod_i\omega_i=j\), by the degree condition. For a particular place \(i\),
$$
 |j\sigma_i(y/\alpha)|^2
   \le mL\,\frac{j^2}{\omega_i}
   =mL\,\omega_i\prod_{k\ne i}\omega_k^2
   \le H_d^2 .
\tag{3}
$$
For the last inequality apply AM–GM to the \(d-1\) nonnegative numbers \(\omega_i\), and twice \(\omega_k/2\) for each \(k\ne i\), whose sum is at most \(mL\). Restoring the powers of two gives the expression in (1). The house condition, applied to \(j y/\alpha\), implies \(y/\alpha\in F\).

Thus whenever there is a nonzero vector of energy at most \(L\), all vectors of energy at most \(L\) are inside \(\alpha F\). Let
\(\mathfrak b=(\alpha^{-1}I)\cap F\); it is a fractional \(O_F\)-ideal, with \(1\in\mathfrak b\) and \(j\mathfrak b\subseteq O_F\). The line's full ideal lattice is \(\alpha\mathfrak b\). Write \(\mu=E_{I,w}(\alpha)\) and \(u=\mu N_F(\mathfrak b)\). All embeddings of \(F\) have the same modulus on any \(z\in F\), so
$$
 E_{I,w}(\alpha z)=u\,\frac{|z|^2}{N_F(\mathfrak b)} .
\tag{4}
$$
This is a scalar Euclidean norm in dimension two. Moreover \(\alpha\mathfrak b O_K\subseteq I\), and the index norm
$$
 n_0=N_K\big((\alpha)\mathfrak b O_K I^{-1}\big)
       =j N_F(\mathfrak b)^m
$$
is a positive integer. AM–GM on the weighted embeddings gives \(\mu\ge j^{2/d}\), so \(u\ge n_0^{2/d}\). In (4), for \(z\ne0\) the quotient \(|z|^2/N_F(\mathfrak b)\) is a positive integer and is at least two if \(\mathfrak b\) is not principal. Therefore, unless simultaneously \(n_0=1\) and \(\mathfrak b\) is principal, this whole line has minimum nonzero energy at least \(2^{2/d}\). In the simultaneous equality case, \(I=\alpha\mathfrak b O_K\) is principal, and a generator may be chosen on \(\alpha F\). This is a conclusion about the whole ideal, not just its short elements.

## 2. Global competitors and localization

Call a class competing if \(\Theta_K(t;I,w)\ge\Theta_K(t;O_K,\mathbf1)\). In any degree-zero class, AM–GM gives minimum distance at least one in Euclidean coordinates normalized so squared length is \(E_{I,w}\). The count of vectors of energy \(\le v\) is then at most \((1+2\sqrt v)^d\) by disjoint-ball packing. For \(v\ge1\) the logarithmic derivative of this bound is \(\le d/3\). Stieltjes integration and \(t/(t-d/3)\le9/8\) bound the mass of vectors of energy at least \(L=3/2\), divided by \(2e^{-t}\), by
$$
       H= \frac9{16}\exp(1.24d-t/2)
          \le \frac9{16}\exp(-.26d)
          <1-e^{-.127}.
\tag{5}
$$
We used \(\log(1+2\sqrt{3/2})<1.24\) and \(d\ge6\); all displayed decimals are exact rationals. This integration uses the point count including zero and drops the nonpositive lower boundary.

There must be a nonzero \(\alpha\) of energy \(\le L\), because otherwise (5) bounds the entire nonzero mass below \(2e^{-t}\), which is already supplied by \(\pm1\) at the trivial class. Then apply §1. On a two-dimensional lattice of minimum nonzero energy \(a\ge1\), the same packing argument uses \((1+2\sqrt{v/a})^2\) for point counts. At \(v=a\) this bound equals nine and for \(v\ge a\) its logarithmic derivative is at most \(2/(3a)\). At \(t\ge18\), the total nonzero mass divided by \(2e^{-t}\) is at most \(5e^{-t(a-1)}\). If \(a\ge2^{2/d}\) this is at most \(5/64\) since \(t(2^{2/d}-1)\ge6\log2\). The total normalized nonzero mass of the entire ideal is bounded by that of its line plus (5), even if the line's long tail is counted twice. In a competing class this excludes both the nonprincipal-\(\mathfrak b\) case and the proper-extension \(n_0>1\) case, since \(5/64+H<1\).

We can therefore change the representative of every competitor to \(I=O_K\), dividing by a generator \(\alpha z_0\) on the line. Then the images of all short elements lie in \(F\), and the line lattice becomes \(O_F\subset O_K\). Put \(h_\sigma=\log w_\sigma\) and \(\mu(h)=d^{-1}\sum_\sigma e^{h_\sigma}\ge1\), so the sum of the logs is zero. Write
$$
 \Theta_F(s)=\sum_{z\in O_F} e^{-s |z|^2}.
$$
The contribution of \(O_F\) at this representative is \(\Theta_F(t\mu(h))\). The outside part is at most \(2e^{-t}H\), while the trivial class contains the unweighted \(\Theta_F(t)\). Hence
$$
 \Theta_F(t)-\Theta_F(t\mu(h))\le2e^{-t}H.
$$
Each nonzero term has decreased when \(\mu\) increases; the terms for \(\pm1\) alone give \(1-e^{-t(\mu(h)-1)}\le H\). In particular all competitors admit principal representatives with
$$
                   t(\mu(h)-1)<U,\qquad U=.127 .
\tag{6}
$$

## 3. Curvature without arithmetic restrictions on the quadratic field

On the convex log-weight region
\(\mathcal H=\{h:\sum h_\sigma=0,\ h_\sigma=h_{\bar\sigma},\ t(\mu(h)-1)\le U\}\),
every \(|h_i|<r=.31\). In fact \(\sum(e^{h_i}-1-h_i)\le U/3\) and
\(e^{-r}-1+r>U/3\); the one-coordinate defect increases away from zero and is larger for \(r\) than for \(-r\). Put \(a=.73<e^{-r}\), \(c=1/a\), \(\ell_0=.08\). Taylor's theorem gives \(\|h\|^2/d\le2U/(ta)\), with both embeddings counted in this norm. Let \(W=|\mu_F^{\rm root}|\ge2\), the number of roots of unity in \(F\). The house assumption excludes roots of unity outside \(F\). Normalize the nonzero Hessian terms by \(W e^{-t}\).

For a log direction \(z\) of zero sum, \(D^2\mu[z,z]\ge a\|z\|^2/d\), and \(|D\mu[z]|\le c\|h\|\|z\|/d\) by subtracting the constant coordinate in its derivative. The root profiles all have energy \(\mu\). Their normalized contribution to the Hessian is at most \(-ta\ell_0\|z\|^2/d\), since
$$
              (1-U)(1-2U/a^4)>\ell_0 .
\tag{7}
$$
Indeed the two factors respectively lower bound the root relative mass and the remaining negative curvature after the squared first derivative. The positive Hessian of a general nonzero contribution is bounded from above by \(t^2(DE_w[z])^2e^{-tE_w}\): \(D^2E_w[z,z]\ge0\) so its term enters with a negative sign.

For \(x\in O_F\) not zero or a root, \(s=|x|^2\) is an integer \(\ge2\), and \(E_w(x)=s\mu\) exactly. Compare these squared first derivatives to (7), using the rms bound. Their total positive-to-root ratio is at most
$$
 \frac{2U}{a^4\ell_0}\ \frac1W
       \sum_{\substack{x\in O_F\\ |x|^2\ge2}} |x|^4 e^{-t(|x|^2-1)}
       < 36e^{3-t}.
\tag{8}
$$
For the last step, \(2U/(a^4\ell_0)<12\). In dimension two with minimum energy one, the point bound for \(s\ge2\) is \(\exp(3+(2/3)(s-2))\), using \(\log(1+2\sqrt2)<3/2\). Integrate \(s^2e^{-ts}\) with derivative magnitude \(\le t s^2 e^{-ts}\). With \(D=t-2/3>17\) the normalized sum is at most
\(\frac{t}{W D}(4+4/D+2/D^2)e^{3-t}<3e^{3-t}\), as \(t\ge18\).

For any \(x\in O_K\setminus F\) the untwisted energy \(E_0(x)=E_{O_K,\mathbf1}(x)\) is \(>2H_d^2/d\), because a conjugate pair attains the maximum modulus. By (1) and \((d/(d-1))^{d-1}\ge2\),
$$
                    2H_d^2/d\ge L^d\ge(3/2)^6>11 .
\tag{9}
$$
We have \(E_w(x)\ge a E_0(x)\), and \(|DE_w[z]|\le cE_0(x)\|z\|\) by the triangle inequality. Use the untwisted \(d\)-dimensional count at cutoff \(B=11\); it is at most \(e^{3d+(d/3)(v-B)}\) for \(v\ge B\). With \(D=at-d/3\), integrating the derivative of \(v^2e^{-atv}\), whose magnitude is at most \(at v^2e^{-atv}\) since \(atB>2\), bounds the positive-to-root ratio from outside \(F\) by
$$
 \frac{dt}{a^3\ell_0}\ 
 \frac{at}{WD}
 \left(B^2+\frac{2B}{D}+\frac2{D^2}\right)
          \exp(3d-t(aB-1))
 <7425d^2 e^{-18d}.
\tag{10}
$$
Indeed \(1/(a^3\ell_0)<33\), \(at/D<6/5\), and the parentheses are \(<124\) since \(D>11\). Thus the second factor and parentheses have product \(<75\). The remaining \(t e^{-t(aB-1)}\) is decreasing for \(t\ge3d\), and \(3-3(aB-1)=-18.09<-18\). Both (8) and (10) are less than \(1/1000\) for \(d\ge6,\ t\ge3d\); for (10), \(d^2e^{-18d}\) decreases with \(d\). All constants have elementary rational checks in the companion script.

These estimates give strict negative Hessian in each nonzero log direction throughout \(\mathcal H\). All differentiations are justified on that bounded weight region by Gaussian domination and the point count. The region is compact by the coordinate bounds and contains zero. A maximum there exists, and (6) shows it is a global maximum among degree-zero classes. Strict concavity gives a unique maximizing representative there, hence a unique class. If \(K/\mathbb Q\) is Galois, its automorphisms preserve the untwisted lattice and transitively permute the embeddings, so at \(h=0\) the gradient has equal coordinates, and the derivative along the log hyperplane vanishes. Strict concavity then proves that \(h=0\) is the maximum.

## 4. The dihedral finite-exception bound

If \(K/\mathbb Q\) is totally imaginary with group \(D_{2\ell}\), \(\ell\) an odd prime and the group of order \(2\ell\), complex conjugation is a reflection. The unique quadratic field \(F\), fixed by the rotation subgroup, is imaginary because conjugation acts nontrivially on it. By the subgroup orders, \(x\in O_K\setminus F\) has field degree either \(d\) or \(\ell\). In the latter case its stabilizer is a reflection. Pick a different conjugate \(x'\); its stabilizer is a different reflection, so fixing \(x\) and \(x'\) both is possible only for the identity. Consequently any two distinct embeddings of \(K\) differ on at least one of \(x,x'\).

Put \(M=\binom d2\). For each pair of distinct embeddings there is at most one forbidden integer \(h\) for which their values of \(x+h x'\) agree. Therefore at least one of \(h=0,\ldots,M\) gives a primitive algebraic integer \(\alpha=x+h x'\) of house at most \((1+M)\|x\|_{\rm house}\). If \(x\) already has degree \(d\) take \(\alpha=x\). Taking all squared conjugate differences in the polynomial discriminant gives
$$
 |\Delta_K|\le|\operatorname{disc}(P_\alpha)|
   \le \big(2(1+M)\|x\|_{\rm house}\big)^{d(d-1)}.
$$
Hence (2) implies the house assumption. Independently, for fixed \(d\) there are only finitely many monic integer polynomials of degree \(d\) with all roots of bounded modulus, by the elementary symmetric coefficient bounds. The exceptional fields can be bounded or listed in principle, but none are decided by this cutoff alone.

## 5. Scope and replay

This proof uses the short-vector ratio to force a **real two-dimensional line from an imaginary quadratic subfield**, followed by a relative ideal-norm test. The previous totally-real/CM norm-profile method instead uses a conjugation commuting with every embedding, unavailable here. The published results of [Tran on degree-two extensions of imaginary quadratic fields](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf) and [Tran–Tian–Feaver on cyclic sextic fields](https://www.numdam.org/item/10.5802/jtnb.1266.pdf) address different families. In particular the latter uses a real cyclic cubic subfield in its short-vector calculations; a Galois \(D_6\) sextic has no such subfield. No classification of small dihedral cases or statement for arbitrary totally imaginary fields is made.

Run `python3 verify_arakelov_quadratic_short_line.py` for the exact rational bounds and finite conjugate-pair checks. The argument is about number fields and ideal lattices, not a computational cryptographic claim.
