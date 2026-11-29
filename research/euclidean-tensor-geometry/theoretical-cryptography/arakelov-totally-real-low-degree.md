# The Arakelov maximum for all totally real Galois fields

A prefix-sum version of the norm-profile bound, followed by an affine comparison of weighted trace energies, supplies the missing totally real degrees four through six. In degree four a discriminant bound removes the primitive short profiles without enumerating fields.

**Theorem.** Let \(K\) be a totally real number field of degree \(d=5\) or \(6\), or of degree \(d=4\) with \(\Delta_K\ge1125\). For every \(t\ge157d/50\) the degree-zero Arakelov theta
$$
 \Theta(t;I,w)=\sum_{x\in I}\exp\!\left(-\frac{t}{d}
                        \sum_\sigma w_\sigma\sigma(x)^2\right),
 \qquad \prod_\sigma w_\sigma=N(I)^{-2},
\tag{1}
$$
has a unique globally maximizing class, on the principal ideal component. If \(K/\mathbb Q\) is Galois it is the trivial class. Every Galois totally real quartic has \(\Delta_K\ge1125\).

In particular, at the standard \(t=\pi d\), this establishes the totally real Galois case of the [van der Geer–Schoof conjecture, §5](https://reneschoof.github.io/arakelov.pdf) in every degree: use the theorem here for degrees \(4,5,6\), the [pinned norm-profile theorem](https://github.com/mxym/math/commit/a0f8546ea) for \(d\ge7\), [Francini, Theorem 1](https://www.numdam.org/item/JTNB_2001__13_1_125_0.pdf#page=4) for quadratic fields, [Tran–Tian, Theorem 1.1](https://arxiv.org/pdf/1609.02858v2#page=1) for cyclic cubic fields, and the trivial degree-one case. The standard value is \(\log\Theta(\pi d;\cdot)\). Neither the non-totally-real cases nor stationarity at the trivial class of a non-Galois field are asserted.

## 1. Convex prefix bounds with a fixed zero and a fixed unit

For \(x\ne0\) in \(I\) write \(y=x^2\), \(X_\sigma(y)=w_\sigma\sigma(y)\), and \(E(y)=d^{-1}\sum_\sigma X_\sigma(y)\). Each nonzero profile \(y\) has exactly two representatives \(\pm x\), and
$$
 \prod_\sigma X_\sigma(y)=j^2,\qquad j=|N(x)|/N(I)\in\mathbb Z_{\ge1}.
$$
Include the zero profile when comparing differences. For distinct profiles \(y,z\), since \(y-z\in I^2\) is nonzero,
$$
 \prod_\sigma|X_\sigma(y)-X_\sigma(z)|
       =|N(y-z)|/N(I)^2\ge1 .
\tag{2}
$$
In particular \(E(y)\ge j^{2/d}\ge1\). For two nonzero profiles, use \((X+Y)^2=(X-Y)^2+4XY\) coordinatewise and the superadditivity of the geometric mean. Equation (2) gives \(E(y)+E(z)\ge\sqrt5\).

For any \(n\) distinct nonzero profiles let
$$
 S_n=(n+1)D_{n+1}^{-1/[n(n+1)]},\qquad S_0=0,\qquad
 D_N=(N-1)^{-N(N-1)}(N!)^2\prod_{i=1}^{N-1}i^i(i+1)^{i-1}.
\tag{3}
$$
Their sum of energies is at least \(S_n\). To see this, include the zero profile, apply the positive-coordinate Vandermonde bound \(D_N\) at each embedding after dividing by that embedding's arithmetic mean, and multiply over the embeddings using (2). The geometric mean of these embedding means is at most their arithmetic mean. The formula for \(D_N\) is the Schur–Laguerre bound in [the dyadic proof, §1](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md); compare the zero-anchor use in the previous norm-profile theorem. Here we retain *each prefix sum*, rather than just its average as a lower bound for the last profile.

Set \(N_*=97\) and \(B_*=79/50\). The checker verifies \(S_1=1\), \(S_{N_*}>N_*B_*\), and the 96 strict convexity inequalities
\(S_{n}-2S_{n-1}+S_{n-2}>0\) for \(2\le n\le N_*\). Thus there are at most 96 nonzero profiles of energy at most \(B_*\). Consider any subcollection of those with energies at least \(L\ge1\). If an additional distinct profile with energy at most \(U\) has been identified, exclude it from the subcollection. Then, in increasing order, the remaining cumulative energies are bounded below by
$$
 S'_n=\max(nL,S_n,S_{n+1}-U),\qquad 0\le n<N_*.
\tag{4}
$$
Omit the third term if no profile has been identified. The third term follows by including that additional profile in (3), even if its energy exceeds \(B_*\). In applications \(U\ge1\), so \(S'_0=0\). This sequence is convex: interpolate the convex sequences linearly before taking their maximum. Its increments \(b_n=S'_n-S'_{n-1}\) are increasing and \(\ge L\).

The low-part nonzero mass, normalized by \(2e^{-t}\), is at most \(\sum_{n=1}^{96}e^{-t(b_n-1)}\). In fact if the actual list has \(m\le96\) entries and \(x_1\le\cdots\le x_m\), then
\(\sum_i(s-x_i)_+=\max_{0\le j\le m}(js-\sum_{i\le j}x_i)\).
Each prefix bound (4) makes this no greater than \(\sum_{i=1}^m(s-b_i)_+\). Integrating with weight \(t^2e^{-t(s-1)}\,ds\) gives the claimed exponential sum, and extending to 96 entries only increases it. Using lower bounds on individual energies instead of prefix sums need not give as strong a comparison.

For any \(B\ge1\), the weighted embedding lattice in the energy normalization has minimum distance at least one and dimension \(d\). The point count to energy \(v\) is at most \((1+2\sqrt v)^d\) by packing disjoint radius-\(1/2\) balls. For \(v\ge1\) the logarithmic derivative of this bound is at most \(d/3\). Thus if \(P>\log(1+2\sqrt B)\), Stieltjes integration from \(B\), dropping the nonpositive lower boundary, bounds the normalized mass of all profiles of energy at least \(B\), for \(t\ge3d\), by
$$
 H(B,P) = \frac9{16}e^{dP-t(B-1)} .
\tag{5}
$$
The normalization factor \(1/2\) arises from dividing the nonzero lattice point sum by \(2e^{-t}\), and \(t/(t-d/3)\le9/8\). The bound for a subcollection of low profiles with lower energy \(L\), with or without an extra anchor \(U\), plus its high part, is therefore
$$
 \mathcal B_t(L,U)=H(B_*,1.257)+\sum_{n=1}^{96}e^{-t(b_n-1)}.
\tag{6}
$$
All constants written as terminating decimals are exact rationals.

## 2. A principal representative and numeric-free shell lists

Write \(t_0=157d/50\) and assume \(t\ge t_0\). A competitor is any class with theta at least \(\Theta(t;O_K,\mathbf1)\), which is at least \(1+2e^{-t}\). Let \(p_0=559/500<\sqrt5/2\). There is at most one nonzero profile of energy \(\le p_0\). If it is absent or has \(j\ge2\), the total nonzero normalized mass is at most \(\mathcal B_t(p_0,\text{absent})+1/64<1\): the possible short profile contributes \(\le e^{-t(2^{2/d}-1)}\le2^{-2t/d}\le1/64\). The strict inequality follows from the first endpoint check in each degree. Thus a competitor has \(j=1\) for that short profile and \(I=xO_K\). Identify its ideal with \(O_K\), changing the weights so the short profile becomes \(1\). Its energy is now \(\mu=d^{-1}\sum e^{h_\sigma}\), \(h_\sigma=\log w_\sigma,\ \sum h_\sigma=0\). Let \(u=t(\mu-1)\).

Initially the normalized mass outside \(1\) is at most (6) with \(L=p_0\). If \(u<u_{\rm old}\) has been shown, one may take \(U=1+u_{\rm old}/t_0\) as the extra anchor, and \(L=\max(p_0,2p_0-U)\) by pair separation. For either use, if the bound is \(<1-e^{-v}\), the short contribution \(e^{-u}\) and competitiveness imply \(u<v\). All such comparisons at \(t_0\) suffice: \(U,L\) in a check are fixed and \(b_n\ge L>1\). The certified initial sequences of successive \(v\)'s are
$$
\begin{array}{c|l}
d&v\text{ in order}\\ \hline
4&1.056,\ .426,\ .325,\ .315,\ .314\\
5&.500,\ .129,\ .114\\
6&.294,\ .055,\ .051 .
\end{array}
\tag{7}
$$

On \(O_K\) let \(E_0(x)=d^{-1}\operatorname{Tr}(x^2)\), the untwisted energy. Beyond \(1\), the following lists give all possible profile energies strictly below \(B\), their maximal profile counts, and upper bounds for the standard deviation of \((\sigma(x)^2)_\sigma\):
$$
\begin{array}{c|c|l}
d&B&(E_0,\text{count},\text{standard deviation bound})\\ \hline
4&2&(3/2,\ 2,\ 9/8)\\
5&9/5&\text{none}\\
6&11/6&(3/2,\ 2,\ 9/8),\quad(5/3,\ 3,\ 5/4).
\end{array}
\tag{8}
$$
For \(d=5,6\) apply [Smyth's small-trace theorem, §1](https://www.numdam.org/item/10.5802/aif.975.pdf#page=3) to the totally positive algebraic integer \(x^2\). Its degree divides \(d\). The nontrivial exceptional degrees are \(2,3,4\); only \(2,3\) divide six and none divides five. Outside the exceptions \(E_0>1.7719\), and \(dE_0\) is integral. The small polynomials \(Y^2-3Y+1\) and \(Y^3-5Y^2+6Y-1\) give the displayed counts and variances \(5/4\), \(14/9\) by the first two power sums.

For the quartic case, if \(x\) is primitive and \(E_0<2\), then \(\sum_i \sigma_i(x)^2\le7\). The classical Schur bound on the Vandermonde for fixed sum of squares gives
$$
 \Delta_K\le\operatorname{disc}(P_x)
      \le27648(7/12)^6<1125.
\tag{9}
$$
For this bound, maximize the squared Vandermonde on the sphere of squared radius \(S\). At the distinct-coordinate maximum the stationarity equations are \(\sum_{j\ne i}1/(x_i-x_j)=\lambda x_i\) with \(\lambda S=d(d-1)/2\). The monic polynomial of these coordinates satisfies \(f''-2\lambda x f'+2\lambda d f=0\). Rescaling to the monic probabilists' Hermite polynomials gives squared Vandermonde \((S/[d(d-1)])^{d(d-1)/2}\prod_{j=1}^d j^j\); the Hermite discriminant follows successively from \(H'_j=jH_{j-1}\) and \(H_j=xH_{j-1}-(j-1)H_{j-2}\) in the resultant. This proves the instance of Schur's bound needed in (9). Thus a nonroot below energy 2 is quadratic, of trace of square exactly three. Writing its minimal polynomial as \(X^2-sX+p\), the conditions \(s^2-2p=3\), \(|s|^2\le6\) and integrality give \(s=\pm1,p=-1\). These are exactly the two squared profiles with minimal polynomial \(Y^2-3Y+1\); if one occurs, the other is \(3-y\) and also occurs. Hence their **two weighted energies sum to \(3\mu\ge3\)**.

Finally, if \(K\) is Galois of degree four, its group is cyclic or Klein four. Use the conductor–discriminant formula for abelian fields (e.g. [Washington, Theorem 3.11](https://doi.org/10.1007/978-1-4612-1934-7)). For a cyclic real quartic, an even order-four character of conductor \(f\) forces \(8\mid\varphi(f)\) and so \(f\ge15\). The squared character's conductor is a positive real quadratic discriminant, at least five, giving \(\Delta_K\ge5f^2\ge1125\). In the Klein-four case multiply the three distinct positive quadratic discriminants. If the smallest is at least eight, the product is at least \(8\cdot12\cdot13\). If it is five and the next is at least seventeen, the product is at least \(5\cdot17\cdot21\). The remaining next discriminants \(8,12,13\) force the third to be \(40,60,65\), respectively, by multiplication of the two quadratic square classes. All bounds imply \(\Delta_K\ge1125\).

## 3. An affine energy lower bound and the second localization

Write \(u_*\) for a certified upper bound for \(t(\mu-1)\). Thus
\(\sum e^{h_i}-d\le d u_*/t\). If some \(h_i\) equals \(r\) or \(-r\), Jensen's inequality on the other coordinates gives
$$
 \sum_i e^{h_i}-d\ge e^{-r}+(d-1)e^{r/(d-1)}-d .
\tag{10}
$$
The expression for \(+r\) is no smaller, by \(\sinh r\ge(d-1)\sinh(r/(d-1))\), and the right side increases for \(r\ge0\). Consequently a strict comparison of (10)'s right side with \(d u_*/t_0\) certifies that all \(|h_i|<r\). Given \(b_0<e^{-r}\), Taylor's theorem and the zero-sum condition then give
\(\|h\|^2/d\le 2u_*/(t b_0)\).

For any \(0<a<b_0\), write \(F(h)=\log(1-ae^{-h})\), \(\phi(h)=e^h-1-h\), and put
$$
 K_a(r)=\frac{F(0)-rF'(0)-F(-r)}{\phi(-r)} .
\tag{11}
$$
For \(|h|\le r\),
\(F(h)\ge F(0)+F'(0)h-K_a(r)\phi(h)\).
Indeed \(-F''(h)/\phi''(h)=a/(e^h-a)^2\) decreases in \(h\). On the negative half-axis, reversing the variable and integrating twice (ratios of partial integrals are weighted means of the integrand ratio) shows that the ratio of the tangent defect to \(\phi(h)\) is largest at \(-r\); on the positive half-axis it is no larger than its value at zero. Summing and using \(\sum h_i=0\) gives
$$
 \left(\prod_i(e^{h_i}-a)\right)^{1/d}
     \ge (1-a)e^{-K_a(r)u_*/t} .
$$
If a rational \(G_0\) is strictly below the right side at \(t_0\), every nonzero \(x\in O_K\) consequently satisfies
$$
 E_w(x)=d^{-1}\sum_i e^{h_i}\sigma_i(x)^2
     \ \ge\ aE_0(x)+G_0 .
\tag{12}
$$
Here use AM–GM separately on \((e^{h_i}-a)\sigma_i(x)^2\), whose product carries the factor \(|N(x)|^2\ge1\). This retains a positive residual even when the worst coordinate of \(w\) is significantly below one.

For a small profile of untwisted energy \(E\) and standard-deviation bound \(s\) from (8), use also
$$
 E_w(x)\ \ge\ E-sR,\qquad R^2\ge 2u_*/(t_0 b_0).
\tag{13}
$$
This follows from \(e^{h_i}\ge1+h_i\), \(\sum h_i=0\), and Cauchy–Schwarz. Take each small profile's lower bound \(e\) to be the maximum of this, \(aE+G_0\), and \(2p_0-1-u_*/t_0\). The quartic pair, whenever present, has normalized total at most \(e^{-t(e-1)}+e^{-t(2-e)}\) for \(e\le3/2\). Indeed if the two energies each exceed \(e\) and sum to at least three, convexity and monotonicity of \(e^{-tv}\) put the largest possible sum at the pair \(e,3-e\). In the sextic case simply use each count times \(e^{-t(e-1)}\).

Every remaining profile has \(E_w\ge L=aB+G_0\). Bound its total by either \(\mathcal B_t(L,1+u_*/t_0)\) or \(H(L,P')\), where the latter uses \(P'>\log(1+2\sqrt L)\). Add the small terms just described. In each of the rows below a positive \(P'\) specifies the second alternative, and \(P'=0\) the prefix alternative. Compare the result to \(1-e^{-v}\), shrinking \(u_*\) to \(v\) at every nonfinal row. The bounds decrease with \(t\) at fixed certificates, so the comparisons are at \(t_0\). The final row for each degree supplies the quantities for the curvature step rather than another squeeze.
$$
\begin{array}{c|r|rrrrrr|r}
d&u_*&r&b_0&R&a&G_0&P'&v\\ \hline
4&.314&.4039&.66771&.27365&.612&.28340&0&.2313\\
4&.2313&.3447&.70843&.22802&.661&.24390&1.254&.124\\
4&.124&.2501&.77872&.15924&.743&.18245&1.277&.0399\\
4&.0399&.1403&.86909&.08551&.849&.10454&1.305&.0114\\
4&.0114&.0746&.92811&.04423&.917&.05723&1.322&.0062\\
4&.0062&.0549&.94657&.03230&.938&.04306&1.328&.0054\\
4&.0054&.0512&.95008&.03009&.942&.04035&-&-\\ \hline
5&.114&.2485&.77996&.13646&.744&.19878&0&.0467\\
5&.0467&.1574&.85436&.08345&.831&.12967&1.267&.0175\\
5&.0175&.0957&.90873&.04953&.894&.08100&1.281&.0069\\
5&.0069&.0599&.94185&.03055&.932&.05230&1.290&.0039\\
5&.0039&.0450&.95599&.02280&.949&.03874&-&-\\ \hline
6&.051&.1683&.84510&.08004&.824&.13909&1.273&.0068\\
6&.0068&.0607&.94110&.02770&.933&.05264&1.297&.0012\\
6&.0012&.0255&.97482&.01144&.971&.02311&-&-
\end{array}
\tag{14}
$$

## 4. Curvature and uniqueness

Fix the final \(u_*\) and let \(\mathcal H\) be the convex log-weight region
\(\sum h_i=0,\ \mu(h)-1\le u_*/t\). The final radius, rms and affine bounds hold for **every** \(h\) in this region, not just for competitors. All Hessians below are normalized by \(2e^{-t}\). For a direction \(z\) of sum zero, put \(c=1/b_0\). Then \(D^2\mu[z,z]\ge b_0\|z\|^2/d\) and \(|D\mu[z]|\le c\|h\|\|z\|/d\) by subtracting the constant-coordinate contribution to the derivative. Thus the root profile contributes a negative Hessian of magnitude at least
$$
 \frac{t b_0}{d}\frac{49}{50}\|z\|^2 .
\tag{15}
$$
Indeed \(e^{-t(\mu-1)}\ge1-u_*\), and the correction to the leading negative term is bounded in relative value by \(2c^2u_*/b_0^2\) from the rms bound. The checker verifies \((1-u_*)(1-2c^2u_*/b_0^2)>49/50\).

For a nonroot only an **upper** Hessian bound is needed. Since \(D^2E_w\ge0\), drop its negative contribution to \(D^2(e^{-tE_w})\). For \(y_i=e^{h_i}\sigma_i(x)^2\) the derivative is the inner product of \(z\) with the centered vector \((y_i-E_w)/d\). Positivity gives \(\sum y_i^2\le(\sum y_i)^2\); hence
$$
 |DE_w[z]|^2\le(1-1/d)E_w^2\|z\|^2
                \le(1-1/d)c^2 E_0^2\|z\|^2 .
\tag{16}
$$
Consequently the ratio of the total possible positive nonroot Hessian to the negative magnitude in (15) is bounded by
$$
 \frac{(d-1)t c^2}{b_0(49/50)}
    \frac12\sum_{x\in O_K\setminus\{0,\pm1\}}
                E_0(x)^2 e^{-t(E_w(x)-1)} .
\tag{17}
$$

For the small profiles the sum in (17), including the factor \(1/2\), is bounded by the counts times \(E^2 e^{-t(e-1)}\). For \(E_0\ge B\) apply (12) and the packing bound to the untwisted lattice. With \(D=at-d/3>0\) and \(P>\log(1+2\sqrt B)\), the high contribution is bounded by
$$
 \frac{at}{2}
 \left(\frac{B^2}{D}+\frac{2B}{D^2}+\frac2{D^3}\right)
 \exp(dP-t(aB+G_0-1)).
\tag{18}
$$
To obtain it, integrate \(s^2 e^{-at s}\) against the point count in \(s\ge B\). That integrand is decreasing since \(atB>2\); its derivative magnitude is at most \(at s^2e^{-at s}\). Then use the count \(\le e^{dP+(d/3)(s-B)}\) and integrate the resulting quadratic times the exponential. Use \(P=1.343,1.304,1.311\) for \(d=4,5,6\), respectively. In (18) the factor \(at/D\) decreases with \(t\), as do the additional inverse powers of \(D\). After multiplying by the \(t\) in (17), the entire bound decreases for \(t\ge t_0\), because the checker verifies \(t_0(aB+G_0-1)>1\) and \(t_0(e-1)>1\) for every present small shell. The ratios (17) at \(t_0\) are bounded above by \(0.795403,0.797043,0.198277\), respectively, all less than \(17/20\). This proves strict negative Hessian throughout \(\mathcal H\) in each nonzero log direction. Differentiation of the lattice sum is legitimate on this bounded weight region by Gaussian domination and the packing bound.

The origin is in \(\mathcal H\), whose radius bound makes it compact. By (7) and (14), every globally competing class has a principal representative in \(\mathcal H\), so a maximum there is a global maximum. Strict concavity gives a unique maximizing representative in \(\mathcal H\) and hence a unique maximizing class. For \(K/\mathbb Q\) Galois, the automorphisms leave the untwisted lattice invariant and transitively permute the embeddings. Therefore at the origin the derivative has equal coordinates, and its restriction to the log hyperplane vanishes. Strict concavity identifies the origin as the maximum. No such symmetry is assumed in the principal-component conclusion.

## 5. Scope and replay

The additional ingredients over the prior degree-seven-and-up norm-profile proof are the **convex-prefix** sum with a possible extra anchor (4), the **affine** weighted energy (12), and using only the centered positive Hessian part (16). The degree-four arithmetic step uses a classical discriminant bound instead of a field enumeration. The standard-scale totally real Galois corollary depends also on the pinned higher-degree theorem and the separately published quadratic and cyclic cubic cases cited above. The proof leaves totally real quartics of discriminant below 1125 outside its quartic range. It does not prove the van der Geer–Schoof conjecture for imaginary or mixed-signature cases, or a general result at all Gaussian temperatures.

Run `node verify-arakelov-totally-real-low-degree.js`. The checker uses rational interval bounds with outward-rounded power series for all logarithms and exponentials, verifies 96 prefix convexity comparisons and the terminal count, and replays all localization and curvature rows, as well as the finite arithmetic comparisons in (8)–(9). Its printed decimal bounds are rounded outward; no floating-point arithmetic is used for decisions.
