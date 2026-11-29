# Arakelov maxima in totally real and CM fields by norm profiles

Let \(K\) be totally real of degree \(d\ge7\), or a CM field of degree \(d\ge8\). A CM field here is a totally imaginary quadratic extension of a totally real field. The field need not be abelian or Galois. Put \(O=O_K\). On a fractional ideal \(I\ne0\), use positive embedding weights \(w_\sigma=w_{\bar\sigma}\) with product \(N(I)^{-2}\), counting both embeddings of each complex pair. Write
\[
   E_{I,w}(x)=\frac1d\sum_\sigma w_\sigma|\sigma(x)|^2,\qquad
   \Theta(t;I,w)=\sum_{x\in I}e^{-t E_{I,w}(x)} .
\]
These parameters describe the degree-zero Arakelov class group, with multiplication by an element of \(K^\times\) accompanied by the reciprocal change in embedding weights.

**Theorem.** For every \(t\ge3d\), this theta function has a unique global maximizing class. It is principal: it has a representative \((O,e^h)\) with \(\sum_\sigma h_\sigma=0\), \(h_\sigma=h_{\bar\sigma}\), and \(|h_\sigma|<1/25\). If \(K/\mathbb Q\) is Galois, the maximizing class is the trivial one. Thus at \(t=\pi d\) the van der Geer–Schoof maximum conjecture holds for all Galois totally real fields of degree at least seven and all Galois CM fields of degree at least eight, with uniqueness. For a non-Galois field the theorem asserts uniqueness and localization, not that \(h=0\).

The major change from the [cyclotomic proof](https://github.com/mxym/math/blob/0c4bed951d45c1d6681328bfca4bb11a1dab9a4d/research/euclidean-tensor-geometry/theoretical-cryptography/cyclotomic-arakelov-complete.md) is to use a *single* Vandermonde across all elements of a fractional ideal, grouped by their relative norm profiles. There is no bound on the Dedekind zeta function and no discriminant, regulator, class-number, or conductor restriction.

## 1. Norm profiles, multiplicity, and a zero anchor

In the totally real case use the identity involution \(x\mapsto x^*=x\). In the CM case use the complex conjugation involution \(x\mapsto x^*\); it agrees with complex conjugation at every embedding. For \(x\in I\setminus\{0\}\) put
\[
        y=x x^*,\qquad J=(x)I^{-1},\qquad j=N(J),\qquad
        X_\sigma(y)=w_\sigma\sigma(y).
\]
The profile \(y\in II^*\) has positive real images, \(\prod_\sigma X_\sigma(y)=j^2\), and energy \(E(y)=d^{-1}\sum_\sigma X_\sigma(y)\ge j^{2/d}\ge1\). Although \(y\) can arise from several ideals, its \(j\) is fixed by the product.

Let \(W\) denote the number of roots of unity; \(W\ge2\). For a given \(y\), the corresponding \(J\)'s satisfy
\[
                JJ^*=(y)(II^*)^{-1}.
\tag{2}
\]
For fixed \(J\), the solutions \(x\) form one root-of-unity orbit, if any: their ratios are units and have modulus one at all embeddings, so are roots of unity by Kronecker's theorem. In the totally real case \(y=x^2\), and there are exactly two elements. In the CM case, a self-conjugate prime ideal has a forced exponent in \(J\). On a pair \(P,P^*\) with exponents \(v\) on the right of (2), there are at most \(v+1\) choices of how \(J\) splits this exponent, and \((NP)^v\) is that pair's contribution to \(j\). Since \(v+1\le2^v\le(NP)^v\), the total multiplicity is at most \(Wj\). In either case a profile with \(j=1\) has exactly \(W\) representatives.

For distinct profiles \(y,z\) the nonzero difference belongs to \(II^*\). The ideal norm bound and the determinant constraint give
\[
       \prod_\sigma |X_\sigma(y)-X_\sigma(z)|
                =N(I)^{-2}|N_{K/\mathbb Q}(y-z)|\ge1 .
\tag{3}
\]
There is no need that \(y,z\) arise from the same \(J\). The same statement holds if one profile is zero, by \(\prod_\sigma X_\sigma(y)=j^2\ge1\). For two nonzero profiles, superadditivity of the geometric mean applied to
\((X(y)+X(z))^2=(X(y)-X(z))^2+4X(y)X(z)\) yields
\[
                         E(y)+E(z)\ge\sqrt5 .
\tag{4}
\]

For \(n\) nonzero profiles plus the zero profile let \(N=n+1\). At each embedding apply the positive-real Vandermonde upper bound in \(N\) variables of arithmetic mean one from Section 1 of the [pinned dyadic note](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md):
\[
          D_N=(N-1)^{-N(N-1)}(N!)^2
                     \prod_{i=1}^{N-1} i^i(i+1)^{i-1}.
\]
Use the actual mean of the \(N\) values at that embedding to rescale the bound. Multiplication over embeddings, (3) on each pair, and the arithmetic–geometric mean on the embedding means then show that the average energy of these \(N\) profiles is at least \(D_N^{-1/[N(N-1)]}\). In particular the \(n\)-th nonzero profile in any energy-ordered subset satisfies
\[
         E_n\ \ge\ \frac{n+1}{n}\,D_{n+1}^{-1/[n(n+1)]}.
\tag{5}
\]
The extra factor is the gain from the fixed zero. It affects early ranks substantially and is valid for arbitrary weights.

## 2. Global competitor bound and first localization

Normalize nonzero masses by \(W e^{-t}\), and put \(\kappa=1\) for the totally real case, \(2\) for CM. If \(E\ge1\), one profile contributes at most \(\exp(-t'(E-1))\), where
\[
                     t'=t-\frac{\kappa-1}{2}d .
\tag{6}
\]
Indeed in the CM case \(j\le E^{d/2}\le e^{(d/2)(E-1)}\); in the real case its multiplicity equals \(W\). In either case a specified profile of \(j\ge2\) contributes at most
\(j^{1-2t/d}\le1/32\), using \(j^{2/d}-1\ge (2/d)\log j\).

Use an actual energy cutoff \(b_0=41/25\). Put \(p_0=559/500<\sqrt5/2\), and call a profile short if \(E\le p_0\); there is at most one by (4). By (5) there are at most 1535 nonzero profiles below \(b_0\). Their nonshort tail can be bounded by a staircase. The starting row \((n,1000r_n)=(1,1118)\) uses \(p_0\); the remainder of the list below uses (5). The final start \(1536\) is a terminal cutoff, not an occupied index. Each \(r_n\) is a lower bound for the profile in position \(n\) even after an earlier profile has been omitted.
\[
\begin{array}{c|rrrrrrrrrr}
n&1&3&4&5&6&7&8&10&12&14\\
1000r_n&1118&1154&1202&1239&1270&1296&1317&1352&1379&1401
\end{array}
\]
\[
\begin{array}{c|rrrrrrrrrr}
n&16&20&24&28&32&40&48&56&64&80\\
1000r_n&1419&1448&1469&1486&1499&1520&1535&1547&1556&1570
\end{array}
\]
\[
\begin{array}{c|rrrrrrrrr}
n&96&128&192&256&384&512&768&1024&1536\\
1000r_n&1579&1593&1608&1616&1625&1630&1635&1638&1641.
\end{array}
\]
For successive starts \(n_i,n_{i+1}\) write
\[
             B_{t'}(L)=\sum_i (n_{i+1}-n_i)
                    e^{-t'(\max\{r_{n_i},L\}-1)} .
\]
Equation (6) gives this bound whenever all relevant profiles have energy at least \(L\ge p_0\). The checker uses exact intervals for the logarithms in (5) to verify the list.

The high tail comes from ordinary Euclidean packing. The Minkowski embedding with this weighted norm has real dimension \(d\) and minimum distance at least one by the norm inequality. Its count up to energy \(v\) is at most \((1+2\sqrt v)^d\). For \(v\ge1\) the logarithmic derivative of this upper bound is at most \(d/3\). Stieltjes integration with the Boltzmann weights, dropping the nonpositive boundary term, then gives the following normalized bound for \(E>b_0\):
\[
            H_t=\frac9{16}\exp((51/40)d-(16/25)t).
\tag{7}
\]
Here \(t/(t-d/3)\le9/8\), \(W\ge2\), and \(\log(1+2\sqrt{b_0})<51/40\).

Suppose a class competes, meaning \(\Theta(t;I,w)\ge\Theta(t;O,\mathbf1)\ge1+We^{-t}\). The bound \(H_t+B_{t'}(p_0)+1/32<1\) at the endpoints below rules out both the absence of a short profile and a short profile of norm \(j\ge2\). Thus there is an element \(\alpha\) in it of norm-ideal \(j=1\), and \(I=\alpha O\). Its energy is \(\mu\); the normalized mass of that profile is exactly \(e^{-u}\) with \(u=t(\mu-1)\). All other low profiles have energy at least \(2p_0-\mu\) by (4). Consequently if the old bound on \(u\) is \(u_{\rm old}\), the normalized mass outside the special profile is at most
\[
          H_t+B_{t'}\!\left(\max\{p_0,2p_0-1-u_{\rm old}/t\}\right).
\tag{8}
\]
On the first step use \(p_0\) without an old bound. If the bound in (8) is \(<1-e^{-v}\), competitiveness forces \(u<v\).

Here and below rational decimals are exact. The first three successive bounds \(v\) used in (8) are
\[
\begin{array}{c|l|l}
d&\kappa&\text{successive bounds on }u\\ \hline
\ge 8&1& .180,\ .029,\ .027\\
\ge 8&2& .340,\ .087,\ .077\\
7&1& .300,\ .071,\ .063 .
\end{array}
\tag{9}
\]
It is sufficient to check at \(t_0=3d_0\), \(d_0=8,8,7\) respectively. Indeed \(H_t\le(9/16)e^{-129d/200}\), \(t'\) increases with \(t\) and its minimum increases with \(d\), and any lower bound in (8) using a fixed \(u_{\rm old}\) increases with \(t\).

## 3. Canonical small profiles and second localization

Identify the ideal with \(O\) using \(\alpha\) and write the new weights as \(b_\sigma=e^{h_\sigma}\), with \(\sum h_\sigma=0\) and \(h_\sigma=h_{\bar\sigma}\). We have \(\mu=d^{-1}\sum b_\sigma\) and
\[
    \sum_\sigma(e^{h_\sigma}-1-h_\sigma)=d(\mu-1)\le u/3 .
\tag{10}
\]
Every coordinate appears \(\kappa\) times at its place. Hence \(e^{-r}-1+r>u/(3\kappa)\) implies \(|h_\sigma|<r\), using that this nonnegative summand is increasing away from zero and is larger at \(r\) than at \(-r\). If \(a<e^{-r}\), Taylor's lower bound gives
\(\|h\|^2\le2u/(3a)\).

In the untwisted \(O\), \(E_0(x)=d^{-1}\operatorname{Tr}(x x^*)\) is the absolute trace of the totally positive algebraic integer \(y=x x^*\): repetitions of field conjugates do not affect the mean. By [Smyth, Section 1, theorem on small traces](https://aif.centre-mersenne.org/item/10.5802/aif.975.pdf), the only possibilities below \(b=177/100\) have minimal polynomials \(Y-1\), \(Y^2-3Y+1\), \(Y^3-5Y^2+6Y-1\), \(Y^4-7Y^3+13Y^2-7Y+1\), or \(Y^4-7Y^3+14Y^2-8Y+1\). All these profiles are algebraic units, hence each contributes exactly \(W\) elements when present. The first is the root profile; the others have energies and bounds
\[
\begin{array}{c|c|c|c}
E_0&\text{maximal number of such profiles}&
 \operatorname{Var}_\sigma\,\sigma(y)&
 \text{upper bound for its standard deviation}\\ \hline
3/2&2&5/4&9/8\\
5/3&3&14/9&5/4\\
7/4&8&43/16\ \text{or }35/16&5/3.
\end{array}
\tag{11}
\]
The variance follows from the first two elementary symmetric coefficients of the listed polynomials. When \(d=7\) none of these nontrivial exceptional profiles can occur, since their degrees do not divide 7. If \(x^2\) is rational, \(x\) is rational (its degree divides both 2 and 7), and a nonroot then has energy at least 4. Otherwise \(y\) has degree seven, and \(E_0>1.7719\) is a multiple of \(1/7\), hence \(E_0\ge b=13/7\). Use an empty small-profile list in this case. For the two cutoff packing constants take respectively \(P=13/10\) and \(P=33/25\), both exceeding \(\log(1+2\sqrt b)\).

We now have two stronger bounds on normalized nonroot mass. Write the small data in (11) as triples \((E,N,s)\). Suppose the current \(u\) bound and \(a,r\) are as above, and \(S\) bounds \(\sqrt{2u/(3ad)}\). Then each small profile has weighted energy at least \(E-sS\), since \(e^{h_\sigma}\ge1+h_\sigma\) and the perturbation \(\sum h_\sigma\sigma(y)/d\) is bounded by standard deviation times \(\|h\|/\sqrt d\). A nonsmall-profile energy is at least \(ab\). Thus a first bound uses the global weighted packing tail and profile count:
\[
  H_t+B_{t'}(\max\{p_0,ab\})+\sum_{(E,N,s)}N e^{-t(E-sS-1)} .
\tag{12}
\]
Small profiles on the high side could be counted twice, harmlessly. A second bound uses the *untwisted* packing for the nonsmall profiles and the uniform energy multiplier on the small ones:
\[
      \frac{a}{2(a-1/9)}\,e^{Pd-(ab-1)t}
                     +\sum_{(E,N,s)} N e^{-t(aE-1)} .
\tag{13}
\]
The first term follows by integrating the count with rate \(at\), dividing by \(W e^{-t}\), and using \(W\ge2\), \(at/(at-d/3)\le a/(a-1/9)\).

The following steps use (12) or (13), tested by the checker at the same endpoint as in (9). Each new value \(v\) is justified by a bound \(<1-e^{-v}\). Under (13) the exponent decreases in \(d\) at \(t=3d\) because \(3(ab-1)>P\) at every such row. Under (12) the constraints on \(S\) and all positive exponential gaps are tested at the endpoint; the degree and time monotonicity is as before.
\[
\begin{array}{cc|ccccc}
d&\kappa&r&a&S&\text{bound used}&v\\\hline
\ge8&1&.140&.869&.051&(12)&.0042\\
   &1&.055&.946& - &(13)&.0019\\
\ge8&2&.166&.847&.088&(12)&.0120\\
   &2&.065&.936& - &(13)&.0029\\
7&1&.214&.807& - &(12)&.0130\\
 &1&.096&.908& - &(13)&.0034\\
 &1&.049&.952& - &(13)&.0007 .
\end{array}
\tag{14}
\]
The dash under (12) for degree seven is because its small-profile list is empty. These choices first move every competing class into the principal component, and then force the small bounds \(u<u_*\) in the last row for each case. In particular \(u_*\le.0029\), all such twists satisfy \(|h_\sigma|<1/25\), and \(a_0=24/25<e^{-1/25}\).

## 4. A strictly concave region and the maximum

Fix \(d,t\) and let \(\mathcal H\) be the compact convex subset of the log hyperplane with paired embeddings given by \(t(d^{-1}\sum e^{h_\sigma}-1)\le u_*\), using the last values in (14). Boundedness follows from (10). It contains the origin. The radii and spectral bounds just proved using (10) apply to **all** \(h\in\mathcal H\), not only competing ones. Write \(c=1/a_0\).

For a log direction \(z\) with the same constraints, the root profile's energy is \(\mu(h)=d^{-1}\sum e^{h_\sigma}\). At \(h\in\mathcal H\),
\[
 D^2\mu(h)[z,z]\ge (a_0/d)\|z\|^2,\qquad
 |D\mu(h)[z]|\le (c/d)\|h\|\,\|z\|.
\]
The latter subtracts the constant term using \(\sum z_\sigma=0\). Also
\(t\|h\|^2\le 2d u_*/a_0\) by the determinant and Taylor bounds. Therefore the normalized Hessian of the root contribution \(We^{-t\mu(h)}\) in a nonzero direction is negative, of magnitude at least
\[
    \frac{ta_0\ell}{d}\|z\|^2,\qquad \ell=49/50,
\tag{15}
\]
since \(e^{-t(\mu-1)}\ge1-u_*\) and
\((1-u_*)(1-2c^2u_*/a_0^2)>\ell\). As before normalized means division by \(We^{-t}\).

For a nonroot of untwisted energy \(E\), the two weighted energy derivatives in direction \(z\) are bounded by \(cE\|z\|/\sqrt{\kappa}\) and \(cE\|z\|^2/\kappa\) because each coordinate is repeated \(\kappa\) times. Its weighted energy is at least \(a_0E\). Since \(E\ge3/2\), dividing the absolute Hessian sum for these terms by (15) gives a ratio bounded by
\[
 \frac{dt}{\kappa a_0\ell}
       \left(c^2+\frac{2c}{3t}\right)
  \frac1W\sum_{x\notin\mu_K\cup\{0\}} E_0(x)^2
                             e^{-t(a_0 E_0(x)-1)} .
\tag{16}
\]
The terms may be differentiated on a neighborhood by the uniformly positive spectral bound and packing.

For \(E_0<b\) use (11) with at most \(NW\) elements at each such energy. For \(E_0\ge b\) use (13)'s untwisted integration with an additional weight \(E_0^2\). Explicitly, with \(D=a_0t-d/3>0\), the unnormalized bound is
\[
    a_0t\left(\frac{b^2}{D}+\frac{2b}{D^2}+\frac2{D^3}\right)
                 e^{Pd-(a_0b-1)t} .
\]
This uses that the derivative magnitude of \(v^2e^{-a_0t v}\) for \(v\ge b\) is at most \(a_0t v^2e^{-a_0tv}\) and the weight is decreasing there. Its prefactor is bounded by 4 for \(d\ge8\), or \(9/2\) for \(d=7\), as one may bound \(D\) below by \((3a_0-1/3)d\) and \(a_0t/D\) above by \(a_0/(a_0-1/9)\). The checker verifies (16) is less than \(5/6\) in both \(d\ge8\) cases and less than \(1/3\) for \(d=7\). The comparisons at \(t=3d_0\) suffice since the factors \(t e^{-\beta t}\) decrease on these ranges, and the \(d\)-bounds at \(t=3d\) are constants times \(d^2 e^{-\gamma d}\) with \(\gamma d_0>2\). Thus the full theta has strictly negative Hessian on \(\mathcal H\) in every nonzero log direction.

Every class with theta at least the trivial value has a principal representative in \(\mathcal H\), by (9) and (14). Continuity and compactness give a maximum over \(\mathcal H\); it is at least the trivial value, so no other class can exceed it. Strict concavity gives a unique maximizer on \(\mathcal H\), hence a unique maximal class. It is interior by the strict localization. If \(K/\mathbb Q\) is Galois the first derivatives at \(h=0\) are the same in all embedding positions: field automorphisms permute the embeddings transitively and preserve the untwisted lattice and energies. The derivative on the log hyperplane is therefore zero, so strict concavity identifies the origin as the unique maximum. This argument does not assert stationarity at the trivial class for fields without that symmetry.

## 5. Scope and reproducibility

[Van der Geer–Schoof, Section 5](https://reneschoof.github.io/arakelov.pdf) formulate the trivial-class maximum conjecture for fields Galois over \(\mathbb Q\) or an imaginary quadratic field. At degree zero their normalized theta corresponds to \(t=\pi d\) here. This theorem does not address totally imaginary fields which are not CM (even if Galois), or the low degrees left below the explicit ranges. It is compatible with the previously settled independent families such as [Tran's quadratic extensions of complex quadratic fields](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf) and [Tran–Tian–Feaver's imaginary cyclic sextic fields](https://www.numdam.org/item/10.5802/jtnb.1266.pdf), and the pinned complete cyclotomic theorem including its low degrees. The crucial reason for the extra scope is that (3) applies across different norm ideals, and the fiber penalty in (2) can be absorbed into the exponential without a zeta estimate. The short-trace classification in (11) is prior work, not a new classification.

The companion Node checker verifies 28 anchored Vandermonde cutoffs, all displayed localization sequences, the three curvature bounds, and numerical-free examples of the finite fiber count. It uses exact integer or rational comparisons, \(2^{-160}\) outward-rounded Taylor bounds on positive exponential terms, and certified \(2^{-64}\) log intervals on the Vandermonde products. No concrete field enumeration, cryptographic scheme, or inference is needed for the theorem.
