# One-site charge-sensitive Fricke rows from the rank-52 A8 glue

Zhang, Yongxian

**Normalization correction.** The original version at `19a0839` omitted the degree-four homogeneity factor when rescaling the Fricke dual lattice. The first two right-hand sides below are both smaller by a factor of 49. The third row and the separate bisection identity are unchanged.

Keep the rank-38 last-six face. A physical charge-\(a\), cost-\(t\) field \(b\) has centered vector \(x_b=b+(a/9)\mathbf1\). For an arbitrary real linear form \(\ell\) on \(E_{-4}\), write
\[
 \mu_{a,t}=\sum_{\text{all actual }b}\ell(x_b),
 \qquad
 \nu_{a,t}=\sum_{\text{native }b}\ell(x_b)
\]
at the specified positive charge \(a\). In particular \(\ell(x)=x(p)\) is exactly a **chosen site's** first moment; it is not its mean over sites or a count modulo sign. Equivalently the rows are vector identities by varying \(\ell\). The use of raw (not necessarily unit) fields is essential for higher costs. For brevity use \(\mu_{123},\nu_{446}\) etc.

The rows are:
\[
\begin{aligned}
 &221\mu_{123}+39\mu_{125}+5\mu_{127}-8330\mu_{222}
 -676\mu_{226}-\mu_{232}
 +468\mu_{333}+81\mu_{335}+9\mu_{337}
 -60\mu_{444}-5\mu_{446}\\
 &\hspace{2cm}=7^3(\nu_{460}+50\nu_{446}),\\[1ex]
 &117\mu_{123}+75\mu_{125}+19\mu_{127}+5\mu_{129}
 -450\mu_{222}-280\mu_{226}-15\mu_{232}-\mu_{234}
 +306\mu_{333}+162\mu_{335}+45\mu_{337}+9\mu_{339}\\
 &\hspace{2cm}-140\mu_{444}-40\mu_{446}-5\mu_{448}=7^5\nu_{446},\\[1ex]
 &-1105\mu_{123}-855\mu_{125}-181\mu_{127}-51\mu_{129}+5\mu_{131}
 +3904\mu_{222}+2720\mu_{226}+145\mu_{232}-\mu_{234}-\mu_{236}\\
 &\hspace{0.5cm}-3105\mu_{333}-1800\mu_{335}-450\mu_{337}-81\mu_{339}+9\mu_{341}
 +1509\mu_{444}+410\mu_{446}+30\mu_{448}-5\mu_{450}=0.
\end{aligned}
\]
No negative-triangle assumption is used. These identify actual directional constraints; after summing a point functional over the 99 sites, both sides are identically zero. No claim that they force a 337 or a negative triangle.

## Why the odd physical moment survives

Use the [rank-52 gluing construction](../2026-12-21-rank52-a8-whole-charge-fricke/README.md): the rank-52 even \(L\) is level seven, determinant \(7^{38}\), and for a charge-\(a\) physical \(x\), the primal A8 coset has fundamental-weight index \(4a\bmod9\). On \(7L^*\) write a vector as \((y,7z)\), where \(y\) is the centered native physical vector and \(z\) lies in A8 coset \(7a\bmod9\). Charge representatives are \(a=0,\pm1,\ldots,\pm4\). Use the polynomial
\[
 H(x,w)=\ell(x)\,729\sum_{i=1}^9 w_i^3.
\]
The second factor is harmonic on \(\sum w_i=0\): its Laplacian is \(729(8/9)\,6\sum w_i=0\). The first factor is linear harmonic on the orthogonal physical space, so the product is homogeneous harmonic of degree four. It is odd in **each** variable, but even under simultaneous sign change. Thus the two opposite charge representatives contribute twice the positive-charge answer rather than canceling. The charge-zero A8 coset separately cancels by \(w\mapsto-w\). Below divide coefficients of both transformed series by this same factor two.

The weighted theta has weight \(30=52/2+4\) and trivial character. The leading primal exponents in positive charges 1,2,3,4 are \((t+1)/2,(t-4)/2,(t-9)/2,(t-18)/2\), so the primal series starts at least at \(q^9\). For the Fricke side the leading exponents are \((t+75)/14,(t+104)/14,(t+87)/14,(t+24)/14\), respectively. Native squared costs have the parity of their charge and satisfy \(9t-11a^2\equiv0\bmod7\). The first charges can occur at \(q^7,q^9,q^9,q^5\), respectively, using their short cost floors. The \(q^5,q^6\) terms consequently come exclusively from native charge-four \(t=46,60\) at the shortest A8 component \(z\in A8+\omega_1\). Its summed \(729\sum z_i^3\) is \(4536\) (there are nine possibilities, each with numerator \(8^3+8(-1)^3=504\)). A next A8 layer contributes seven more to the dual exponent, not one.

On \(\Gamma_0(7)\) put \(P=(\eta(z)\eta(7z))^{30}\), \(t=(\eta(z)/\eta(7z))^4\). The only zeros of \(P\) are its order-ten cusp zeros; weight 30 has no compulsory elliptic zeros. Thus divide by \(P\) to get a modular function with possible poles only at the two cusps. Since \(t\) has a simple pole at infinity and simple zero at the other cusp, these Laurent monomials span the range. Our two cusp starts restrict the weighted form to \(\sum_{j=-5}^1 c_j P t^j\). The Fricke action is \((Pt^j)|W_7=-49^j Pt^{-j}\): the eta product acquires \((-i)^{30}=-1\), while \(t\) goes to \(49/t\).

Poisson first gives a multiplier \(-7^{30/2}/7^{19}=-7^{-4}\) on the sum over the unscaled dual, with exponential evaluated at \(7z\). Rewriting this as the weighted theta of \(\sqrt7 L^*\) contributes \(7^{-4/2}=7^{-2}\) by degree-four homogeneity. Its coordinates \((y/\sqrt7,\sqrt7 z)\) then give an additional factor \(7\) on \(H(y,z)\) (physical degree one, auxiliary degree three). The product is \(-7^{-5}\). Since \(Pt^5=q^5-50q^6+\cdots\), matching the two cusps after division by two gives
\[
 c_{-5}=4536\,7^5 \nu_{446},\qquad
 c_{-4}=4536\,7^3(\nu_{460}+50\nu_{446}).
\]
Finally the \(q^{16}\) inverse coefficient is zero because the basis has no \(j=-6\).

The A8 cubic coefficient at level \(l\) in fundamental class \(k\) is the sum of \(\sum_i(9n_i-k)^3\) over ordered integer \(n_i\) with \(\sum_i n_i=k,\sum_i n_i(n_i-1)/2=l\). The primal eta expansion is \(Pt^j=q^{10-j}\prod_{n\ge1}(1-q^n)^{30+4j}(1-q^{7n})^{30-4j}\). Use these two integer recurrences to obtain the displayed rows after dividing by 4536. The verifier independently generates the triangular inverse and each coefficient. Run `python3 positive-control.py` for a separate nonzero exact test of the normalized Fricke factor on a rank-52 control. On this face charge-two costs 24,28,30 have no raw fields: a +2 shift to charge one is too short, and a -2 shift to charge three is too short or (at cost 30) a pure nonpositive 333 with a positive pivot. Their unit cases are the established 224 impossibility and the absent 228/230.

## The empty-nonliteral-native-339 specialization

Only in the condition \(L=C339-231-22C222=0\) of the [separate Hoffman inventory theorem](../2026-12-21-native339-empty-Hoffman-four-six/README.md) (here \(L\) denotes the count, not the glued lattice), all native raw446s have one negative double. In fact at charge four and cost 46 the defect \(\sum b_i(b_i+1)=2\) permits either one positive single (and otherwise unit nonpositive sites), or one negative double (and otherwise nonpositive unit sites), with no third shape or higher magnitude. In the first case at the sole positive \(p\), subtract \(d_p\) to get native charge-three cost39 with a \(-2\) there; this contradicts the empty nonliteral count. In the second case write the field \(b=-2e_p-1_S\) with \(42\) negative singles. The row at \(p\) is zero, so \(S\) misses the closed neighborhood of \(p\). Then \(b'=-1-d_p-b=-2e_p-1_{S'}\) where \(S'\) is the complement of \(S\) among the 84 far sites. This is an exact native fixed-point-free involution, and the two centered fields sum to \(-(d_p+\mathbf1/9)\).

If \(J_p\) is the number of these **unordered** bisection pairs with pivot \(p\), then
\[
 \nu_{446}=-\sum_p J_p\,\ell(d_p+\mathbf1/9).
\]
A native four-spread at \(p\) supplies three pairs by the three ways to divide its four independent far blocks into two pairs. Thus \(J_p\ge3\) in that subcase. Under the empty count two different spread roots are impossible: the first spread forces all native 22-cocliques through its \(p\), while the second would require its constituent pairs to meet only in its own root. This is a one-site encoding, not a whole-graph bound on \(J_p\) or a proof that the possible spread exists.

