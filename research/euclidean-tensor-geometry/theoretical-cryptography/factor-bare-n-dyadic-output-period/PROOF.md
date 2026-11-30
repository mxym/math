# Dyadic root cylinders for wrapped polynomial products

We study an explicit synthetic arithmetic promise. Fix once and for all nonconstant polynomials \(P_1,\ldots,P_s\in\mathbb Z[T]\), and positive integers \(C,H_0\). They are part of the mathematical family, not an auxiliary input for any one integer. Write \(L=L(N)=1+\lfloor\log_2N\rfloor\). For \(k\ge1\), write \([a]_k\) for the integer in \([0,2^k)\) congruent to \(a\bmod 2^k\).

A wrapped representation of odd \(N\ge3\) consists of integers \(1\le k\le CL\), \(0\le t<2^k\), multiplicities \(e_i\ge0\) with \(\sum e_i\ge2\), and the exact equality
\[
 N=\prod_{i:e_i>0} x_i^{e_i},\qquad x_i=[P_i(t)]_k\ge3.       \tag{1}
\]
The blocks \(x_i\) need not be prime. None of \(k,t,e_i,x_i\) is supplied.

Put \(Q_{\bf e}(T)=\prod_i P_i(T)^{e_i}\). The zero set of \(Q_{\bf e}(T)-N\bmod 2^k\) has a computable partition into dyadic cylinders described in §1. If \(t\) belongs to the cylinder \(a+2^\ell u\), define its **output period exponent** \(h\) as the smallest nonnegative integer for which every active \([P_i(a+2^\ell u)]_k\) depends only on \(u\bmod2^h\). It is always at most \(k-\ell\).

**Theorem.**
1. If one representation (1) has output period exponent \(h\le \lceil H_0\log_2(L+2)\rceil\), then a deterministic algorithm given only \(N\) returns a genuine proper factor in time polynomial in \(L\). The class with that promise is recognizable. If one requires the witnessing \(x_i\) all to be prime, the recognized class has complete prime-power factorization in the same bound. The algorithm makes no positive claim when no representation is found.
2. A cylinder can have exponentially many parameters and still have constant outputs. Common stationary points need not cause computational difficulty. Conversely, a small list of cylinders does not by itself bound output periods.
3. Suppose additionally that each \(P_i\) is odd-valued on the integers, let \(d_*=\max_i\deg P_i\), and take \(C\ge2d_*\). For every fixed \(A>0\) one can choose \(H_0\), independently of \(k\) and the multiplicities, so that for uniform \(t\bmod2^k\) with fixed multiplicities \({\bf e}\) of sum at least \(2\), the proper-factor conclusion holds with probability
\[
 1-O_{P,A}\big((M+2)^{-A}+2^{-k/(2d_*)}\big),
 \qquad M=\max\{k,\ \sum e_i\}.
\]
This is an unconditional assertion about the declared synthetic block ensemble, **not** a statement conditioned on the outputs being prime or about uniformly distributed integers of the same size.

No general factorization result follows. For example, with two single blocks, fixed \(k\) and both blocks of order \(2^k\), the model has at most \(2^k\) attainable products among integers on the order-\(2^{2k}\) scale.

## 1. The coefficientwise root cylinders

For an integer polynomial \(F\ne0\) of degree at most \(D\), and a positive exponent \(k\), start with the cylinder \((a,\ell)=(0,0)\). At a candidate cylinder use the shifted polynomial \(g(U)=F(a+2^\ell U)\), retaining coefficients modulo \(2^k\). If every coefficient vanishes modulo \(2^k\), record this cylinder as terminal. Otherwise let \(\nu<k\) be the minimum coefficient valuation; the polynomial \(\bar g=(g/2^\nu)\bmod2\) is a nonzero formal polynomial. For each root \(b\in\{0,1\}\) of \(\bar g\), visit the child \((a+2^\ell b,\ell+1)\). A constant nonzero \(\bar g\) has no children. This does not require any root-finding in a varying finite field.

The terminal cylinders are disjoint and cover exactly the root set: a valid \(u\) must reduce to some such \(b\); a recorded cylinder contains only roots. At depth \(k\) all nonconstant coefficients vanish, so the process ends. The test at a terminal is **coefficientwise**, and this convention avoids relying on a canonical largest cylinder on which the polynomial is zero only as a function.

There are at most \(\max(1,D)\) terminals and \(O((D+1)(k+1))\) visited nodes. To see this take \(m_b\) to be the multiplicity of \(b\) in \(\bar g\). After normalizing at the parent and expanding \(g/2^\nu\) around \(b\), its \(m_b\)-th coefficient is odd, with all earlier coefficients even. Under substitution \(U=b+2V\) that coefficient has valuation \(m_b\); later ones have valuation at least \(m_b+1\). If the child is not already terminal, its normalized reduction therefore has degree at most \(m_b\). Further, \(\sum_b m_b\le\deg\bar g\). A live node's degree budget thus distributes to its children by multiplicities, assigning one unit at least to every terminal (and paying for children that immediately die). At each depth the total budgets do not grow. The same invariant on the frontier including previously terminated leaves bounds their total. A root that itself is terminal is the separate one-cylinder case. These arguments also work if the full polynomial is identically zero modulo \(2^k\). Polynomial coefficient shifts, exact reductions, valuations, and multiplicity tests take bit-polynomial work in \(D,k\) and the input coefficient lengths.

## 2. The output period, and full bit accounting

For \(i\) active, the condition that \(2^j\) is a period for the outputs on \((a,\ell)\) is
\[
 R_{i,j}(u)=P_i\big(a+2^\ell(u+2^j)\big)
             - P_i\big(a+2^\ell u\big)\equiv0\bmod2^k
 \quad\hbox{for every }u.                                  \tag{2}
\]
It is equivalent to testing \(u=0,\ldots,\deg P_i\). Indeed, the Newton expansion of \(R_{i,j}\) in \(\binom{u}{r}\) has coefficients given by integer forward differences; the first \(\deg P_i+1\) values are divisible by \(2^k\) if and only if all these coefficients are. The binomial polynomials take integer values on all integers. Conversely, the period on the finite quotient gives (2) for integers because the polynomial already respects \(u\bmod2^{k-\ell}\). Thus the smallest dyadic period is testable exactly; it is not merely inferred from coefficient divisibilities of each output polynomial. We make no claim that a large period forces a large image for arbitrary functions.

Enumerate \(k\) and the vectors \({\bf e}\) with \(\sum e_i=2,\ldots,L\). Every representation is included, since every active \(x_i\ge3\). There are \(O(L^{s+1})\) guesses. The degree of \(Q_{\bf e}\) is at most \(d_*L\); its coefficients can be computed modulo \(2^k\) by integer polynomial multiplication, or exactly with \(O_P(L)\)-bit coefficient lengths by the coefficient norm bound. Apply §1 to \(F=Q_{\bf e}-N\). For each cylinder test (2) at exponents \(0\le j\le\min(k-\ell,\lceil H_0\log_2(L+2)\rceil)\). For the first common period in range it suffices to inspect \(2^j\) output vectors, the representatives \(0\le u<2^j\). Verify (1) over the ordinary integers and reject any block below \(3\). Every accepted block is a proper divisor since the total multiplicity is at least two. For the prime version also require exact deterministic primality of every active block, and merge duplicate values. A version checking the existence of the representation, rather than returning the first witness, uses the same enumerations.

Here \(O(k L)\) cylinder nodes per guess, \(O(\log(L+2))\) period tests per terminal, and \(2^j\le2(L+2)^{H_0}\) ordinary validations per accepted terminal are all polynomial in \(L\). Each output value has at most \(k\le CL\) bits. Even a product for an invalid guess has \(O(Lk)=O(L^2)\) bits, and forming it by integer multiplication is polynomial. Arguments of the polynomials in the period tests need only be represented modulo \(2^k\); all other exact arithmetic in §§1–2 uses lengths polynomial in \(L\). For example, schoolbook integer and polynomial arithmetic uses at most \(O_P(L^{s+H_0+9})\) bit operations for the proper split: a node uses \(O_P(L^2)\) scalar operations on \(O_P(L)\)-bit inputs, a validation uses at most \(L\) multiplications on \(O_P(L^2)\)-bit inputs, and the above node and validation counts apply. Exact primality in the prime-block version adds its own fixed polynomial cost. There is no compressed-integer or unit-cost assumption and no general factoring oracle.

## 3. A typical seed bound, and why stationary cases are not excluded

For a terminal cylinder containing \(t\), its shifted polynomial \(Q_{\bf e}(a+2^\ell u)-N\) has all coefficients divisible by \(2^k\). Differentiate with respect to \(u\) and evaluate at the representative of \(t\). It follows that
\[
 \ell+v_2(Q_{\bf e}'(t))\ge k.                             \tag{3}
\]
Here \(v_2(0)=+\infty\). In particular if \(v_2(Q_{\bf e}'(t))\le B\), then \(k-\ell\le B\) and the output period exponent is at most \(B\). This is only sufficient; the algorithm uses (2), not this bound.

For the active index set \(I\), put
\[
  V_{\bf e}(T)=\sum_{i\in I}e_i P_i'(T)
                        \prod_{j\in I\setminus\{i\}}P_j(T).
\]
Its degree is bounded by the fixed \(D_0=\max(1,\sum_i\deg P_i-1)\), and its integer coefficients have absolute value at most \(c_P\sum e_i\). It is nonzero: multiplying the product derivative by \(\prod_{i\in I}P_i\) gives \(Q_{\bf e}V_{\bf e}\), and a nonempty nonconstant product in characteristic zero has nonzero derivative. At an odd-output parameter the identity gives equal valuations for \(Q'_{\bf e}(t)\) and \(V_{\bf e}(t)\). After dividing \(V_{\bf e}\) by the largest common power of \(2\), the result is primitive at \(2\); the removed valuation is \(O_P(1)+\log_2 M\).

We use the following elementary sublevel observation. For an integer polynomial \(g\) primitive at \(2\) of degree at most \(D\ge1\), if \(w>D(j-1)\), its values divisible by \(2^w\) occupy at most \(D\) classes modulo \(2^j\). Otherwise choose \(D+1\) witnesses in distinct classes and use Lagrange interpolation over \(\mathbb Q\). Every interpolation denominator has 2-adic valuation at most \(D(j-1)\); its multiplied value is divisible by \(2^w\), so each coefficient would have positive 2-adic valuation. This contradicts primitivity. For uniform representatives modulo \(2^k\) and \(j\le k\), the exceptional probability is at most \(D2^{-j}\); when considering a finite set of representatives one does not need the property itself to be invariant under changing representatives beyond that precision.

Take \(j=\lceil A\log_2(M+2)\rceil\). If \(j>k\) and \(k\) is admissible, the possible output period exponent \(k-\ell\) is already within the logarithmic limit for sufficiently large fixed \(H_0\), since \(M\le\max(C,1)L\) for a valid product with these multiplicities. Otherwise the sublevel observation bounds the probability that \(v_2(V_{\bf e}(t))\) exceeds \(O_P(1)+\log_2 M+D_0j\) by \(D_0\,2^{-j}\). With \(H_0\) large enough (3) then guarantees an acceptable cylinder for every nonexceptional valid input. The bound concerns failures as a fraction of all parameters, without conditioning on a possibly sparse predicate.

For the declared forward ensemble we still need validity with high probability and \(k\le CL\). Assume every output is odd. For each active \(i\) and integer \(b\), the maximal common power of \(2\) in \(P_i-b\) is bounded by the valuation of one fixed nonconstant coefficient, uniformly in \(b\). Apply the sublevel observation to obtain
\[
 \Pr\big([P_i(t)]_k=b\big)=O_P(2^{-k/d_*})
\]
uniformly in \(b\), by choosing \(j=\lceil(k-s_i)/d_i\rceil\) when \(k>s_i\), with \(d_i=\deg P_i\) and \(s_i\) the valuation of a fixed nonconstant coefficient, and absorbing finitely many small \(k\). A union bound over \(0\le b<2^{k/(2d_*)}\) and the fixed list of \(i\) shows all active blocks have at least \(k/(2d_*)\) bits on the logarithmic scale, except with probability \(O_P(2^{-k/(2d_*)})\). They are therefore at least \(3\) and give \(k\le2d_*L\) for large \(k\) (small \(k\) is absorbed by the error term). Their verified product gives a proper split on the good event, without any prime-output assumption.

## 4. Two algebraic checks of the distinction

Both examples use declared arithmetic maps and are only to illustrate the proposed mathematical condition.

**A common stationary point.** Take \(\alpha\in\mathbb Z_2\) with \(\alpha^2=17\), which exists by lifting an odd square root starting modulo \(8\). Explicitly at precision \(r\ge3\), adding \(2^{r-1}\) toggles the next bit of the square; these corrections converge 2-adically. Put \(G(T)=T^3-51T\), \(P_1=3+G\), \(P_2=5+2G\). For \(N_k=[P_1(\alpha)]_k[P_2(\alpha)]_k\) take \(e_1=e_2=1\). Both blocks are odd and grow at least a constant times \(2^{k/2}\): for either \(P_i(\alpha)=c_i-34b_i\alpha\), the square relation implies \((x_i-c_i)^2-4b_i^2 17^3\) is a nonzero integer multiple of \(2^k\). Nonzeroness holds because the second term is not a square. The negative side is bounded, so for large \(k\) the absolute difference forces the size claim. Thus \(k=O(L(N_k))\).

Over \(\mathbb Z_2\), \(G(\alpha+y)=G(\alpha)+3\alpha y^2+y^3\). The aggregate \(P_1P_2\) has an odd quadratic coefficient about \(\alpha\), and zero linear coefficient. Its first terminal cylinder along this parameter is therefore at depth \(\lceil k/2\rceil\). This uses recentering within a cylinder by translation by an element of \(\mathbb Z_2\), which preserves coefficientwise divisibility in both directions. Both outputs are constant on the cylinder by the same expansion, so \(h=0\) even though the cylinder contains \(2^{\lfloor k/2\rfloor}\) representatives. This example is not needed for the probability claim.

**Cancellation in the product rather than in the blocks.** Take \(P_1=1+6T\), \(P_2=3-10T\) and \(\alpha=1/15\in\mathbb Z_2\). Use the product of their least residues at \(\alpha\), again with both multiplicities one. The two odd values there are \(7/5,7/3\); their least residues have size of order \(2^k\) for large \(k\) since neither fraction is an integer. The product \(3+8T-60T^2\) has zero derivative at \(\alpha\) and quadratic coefficient of valuation two. The cylinder containing it is first terminal at \(\ell=\lceil(k-2)/2\rceil\) for \(k\ge3\). On it the affine block slopes in the free parameter both have valuation \(\ell+1\). The common period exponent is then \(k-\ell-1=\lfloor k/2\rfloor\). Thus the small root-cylinder count alone does not justify enumerating the outputs of that cylinder. This example is about the certificate only, not a lower bound, and allows other factorizations or arithmetic proofs.

## Scope and sources

Dwivedi, Mittal and Saxena, [Counting basic-irreducible factors mod \(p^k\) in deterministic poly-time and \(p\)-adic applications](https://arxiv.org/abs/1902.07785), Theorem 9 and §3.3, give a much more general compressed root partition and multiplicity-budget method. Section 1 is the elementary fixed-\(p=2\) specialization, not a new general root theorem. Finite differences and the polynomial sublevel estimate are standard; the proof spells out the needed finite precision. The contribution here is the **vector output period** after compressing the aggregate fiber, the verified ordinary integer split with all parameters absent from the input, and the uniform-in-multiplicity valuation argument, not a purported average-case result for prime inputs.

Agrawal, Saxena and Srivastava, [Integer factoring using small algebraic dependencies](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2016.6), concern a different, supplied relation and finite-field polynomial method. The repository's earlier archimedean common-orbit promises and recursive exact polynomial equalities do not use compressed fibers of wrapped maps. The trivial affine special case can of course be studied by separate integer relations; the period guarantee above is for nonlinear maps as well. No concrete generation system, parameters, or security inference are used.
