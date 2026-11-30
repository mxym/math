# Word length versus gate count for a floor-arithmetic register model

This is a pointwise obstruction for a specified **arithmetic gate** model. It is not a general integer-factoring bit-complexity lower bound.

Let \(N\ge 2\) be the only large input and let \(L\) be its binary length. In addition to \(N\), a run may introduce any integer constants of magnitude at most \((L+2)^C\) for fixed \(C\). Comparisons and copying existing values are free, but cannot create additional large integers. The allowed charged gates are integer addition, subtraction, multiplication, signed floor quotient, its associated remainder, gcd, and optionally the least nonnegative inverse of one register modulo a positive coprime register. An inverse modulo \(1\) is represented by zero. Undefined operations are not performed. No root or arbitrary bit-addressing operation is included. Suppose every represented register, including each charged gate's output, satisfies \(|x|\le N^B\), for a positive integer \(B\). Individual gates do not wrap or truncate except for the expressly allowed floor and remainder operations.

Set \(h_0=\max(3,\lceil C\log_2(L+2)\rceil)\) and
\[
 d_j=\min(2^j,B),\qquad h_{j+1}=32d_j h_j .
\]
If \(N>2^{h_t+1}\), then after at most \(t\) charged gates every register is \(P(N)/D\) for some \(P\in\mathbb Z[X]\) with degree at most \(d_t\), \(1\le D\le2^{h_t}\), and coefficient \(\ell_1\) norm at most \(2^{h_t}\). The choice may depend on the actual input, register and branch.

If the least prime factor \(P^-(N)\) of a composite \(N\) exceeds \(2^{h_t+1}\), no register can be a positive proper factor and every register's gcd with \(N\) is either \(1\) or \(N\). For fixed \(B\) and every fixed \(\alpha>0\), this rules out success in at most \(c_B\log_2 L\) gates on all sufficiently large \(N\) having \(P^-(N)>2^{\alpha L}\), for any fixed \(c_B<1/\log_2(32B)\). More generally the operative budget is
\[
 \log_2(h_t/h_0)=5t+\sum_{j<t}\min(j,\log_2 B).
\]
Thus there is an explicit trade-off as \(B\) varies. Removing the register cap from the proof amounts to using \(2^j\) throughout and yields only the square-root-log scale in \(L\).

## Proof of register normalization

For \(F\neq0\) of degree \(r\) and \(\ell_1\) norm at most \(H<N/2\), the leading term dominates: \(|F(N)|\ge N^r/2\). This also holds for a nonzero constant. At one inductive step write \(d=d_j,\ h=h_j\), so \(h\ge d\) and the next height budget is \(32dh\). Maintain positive scalar denominators. Ordinary arithmetic doubles degree at most and uses height at most \(2h+1\). For the other gates let the inputs be \(P(N)/D,Q(N)/E\).

**Floor and remainder.** Clear denominators to obtain \(A=EP,\ F=DQ\), each of degree at most \(d\) and norm at most \(2^{2h}\). For a defined quotient \(F\neq0\). Pseudodivision gives \(JA=SF+R\) with positive \(J\), \(\deg S\le d\), and \(R=0\) or \(\deg R<\deg F\). Each pseudodivision step multiplies the sum of \(\ell_1\) norms of quotient and remainder by at most \(2^{2h+2}\): if \(c\) is the leading coefficient of \(F\) and \(u\) that of the current remainder at degree excess \(v\), use \((S,R)\mapsto(cS+uX^v,cR-uX^vF)\). There are at most \(d+1\) steps. The signed power \(c^k\) multiplying the dividend is made positive by flipping both output polynomials if necessary. The heights of \(J,S,R\) are thus at most \(2h+(d+1)(2h+2)\). Dominance now gives \(|R(N)/F(N)|<1\). If \(r\) is the least nonnegative residue of \(S(N)\) modulo \(J\), the actual floor is \((S(N)-a)/J\), where \(a=r\) except that \(a=J\) when \(r=0\) and \(R(N)/F(N)<0\). For a remainder substitute this floor into \(P(N)/D-(Q(N)/E)\lfloor A(N)/F(N)\rfloor\). The resulting degree is at most \(2d\), and both norms and denominators fit \(2^{32dh}\).

**Gcd.** Again clear denominators using \(A=EP,\ F=DQ\). If one polynomial is zero, use the absolute value of the other original input. Otherwise, factor out their primitive polynomial gcd \(H\), so \(A=HA_1,\ F=HF_1\) with cofactors coprime over \(\mathbb Q\). Each factor has \(\ell_1\) norm at most \(2^d\max(\|A\|_1,\|F\|_1)\), by multiplicativity of Mahler measure, its lower bound \(1\) for nonzero integer polynomials, and the coefficient bound \(\|G\|_1\le2^{\deg G}M(G)\). Thus the numerical gcd is \(|H(N)|g/(DE)\), where \(g=\gcd(A_1(N),F_1(N))\). If either cofactor is a constant, \(g\) divides that nonzero integer; otherwise it divides the nonzero integer resultant by the integral Bézout identity. Hadamard's bound on the Sylvester determinant gives \(\log_2 g\le 2d(2h+d)\). Absorb the sign of \(H(N)\) into the polynomial numerator; its height stays below \(32dh\).

**Modular inverse.** Write \(U=P(N)/D,\ V=Q(N)/E\) with \(V>0\) and \(\gcd(U,V)=1\). If \(Q\) is constant the least nonnegative inverse is itself a constant of magnitude at most \(2^h\). Otherwise \(P,Q\) are coprime over \(\mathbb Q\): a nonconstant common primitive factor would evaluate to a divisor of both \(DU\) and \(EV\), hence of \(DE\), but would have absolute value at least \(N/2>DE\). For \(P\) constant and nonzero use \(s=\operatorname{sgn}(P),\,v=0,\,J=|P|\); otherwise use the integral resultant identity \(sP+vQ=J>0\) with \(\deg s<\deg Q\), \(\deg v<\deg P\). By the Sylvester adjugate, \(|J|\le 2^{2dh}\) and \(\|s\|_1\le d\,2^{2dh}\). Dominance and the strict degree bound give \(|D s(N)|<V\) (the required ratio is at most \(2^{2dh+2h+1}d/N<1\)). If \(X_0\in[0,V)\) is the actual inverse, reducing the identity modulo \(V\) gives
\[
                     JX_0=D s(N)+kV,\qquad 0\le k\le J .
\]
This does **not** divide by \(J\) modulo \(V\); \(J\) need not be invertible there. Instead \(X_0=(DE s(N)+kQ(N))/(EJ)\), a rational polynomial value of degree at most \(d\) with heights below \(32dh\).

All candidate expressions now have degree at most \(2d\). If a nonzero candidate exceeds degree \(B\), its value has magnitude at least \(N^{B+1}/2^{h_{j+1}+1}>N^B\), contradicting the register cap. Thus the new degree is at most \(d_{j+1}\). This closes the height induction for any realized branch.

## Why this gives a pointwise obstruction

For a constant numerator the integer value is smaller in magnitude than \(P^-(N)\). For a nonconstant numerator it has magnitude at least \(N/(2D)>N/P^-(N)\), whereas every proper divisor of \(N\) is at most \(N/P^-(N)\). For the gcd readout, \(D\) is a unit modulo \(N\), and \(D(P(N)/D)\equiv P(0)\bmod N\). A nonzero \(P(0)\) is too small to have any prime factor of \(N\); a zero constant term makes the gcd equal to \(N\). This handles repeated primes as well. The argument requires no shared branch, and does not treat a comparison as permission to output an arbitrary bit string. Allowing arbitrary length-\(L\) constants would invalidate the conclusion.

For fixed \(B\), height exponential in the number of gates is a real possibility: repeated squaring starting from \(2\) can produce constants of magnitude \(2^{2^j}\), as long as the cap permits it. This is a sharpness warning for the *height mechanism*, not a factoring procedure. The unrestricted-gate variant, where degrees may double at each gate, also cannot be interpreted as a claim about the cost of long-register arithmetic.

**Prior work and checks.** [Shamir](https://hdl.handle.net/1721.1/148919) counts arithmetic steps with potentially huge integers. [Mansour–Schieber–Tiwari](https://doi.org/10.1137/0220020) study floor computation trees, and [their companion gcd result](https://doi.org/10.1145/103516.103522) concerns deciding coprimality of two inputs in a model that does not include an internal gcd gate. [Brown](https://eprint.iacr.org/2010/047) concerns an integral-generic model without floor division. These do not give the stated pointwise assertion for the precise gate list and cap here; this is a bounded comparison, not a priority claim. The repository's [exact-division note](./shamir-floor-vs-exact-division.md) treats a different floor-free model.

As a finite check of the inverse step, 4,298 coprime evaluated pairs of signed degree-1 through degree-3 polynomials with small scalar denominators were independently processed by integer extended gcd and by the Sylvester adjugate identity. Each gave the same least nonnegative inverse, with the stated bound on \(k\). The proof is not based on this sample.
