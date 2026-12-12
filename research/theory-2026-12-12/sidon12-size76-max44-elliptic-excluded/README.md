# Size 76 and maximum hyperplane width at most 44: elliptic ambient type is impossible

Author: Zhang, Yongxian.

This is a pure conditional nonexistence theorem, not a new global upper bound. Let S be a 76-point binary Sidon set in \(\mathbb F_2^{12}\) with every affine hyperplane containing at most 44 of its points. Then the ambient quadratic below is necessarily nondegenerate hyperbolic. In that remaining case its 36 positive holes include zero and reproduce the same quadratic form by the usual physical weight construction.

## 1. Input and conventions

The [companion proof](structure.md) proves from these hypotheses alone that the XOR of S is zero, that \(M=\sum_{s\in S}ss^{\mathsf T}\) is invertible, and that
\[
T(x)=330-409\delta_0(x)-28\eta(x)+104K(x)+4(K*\eta)(x).
\]
Here \(W(u)=\sum_{s\in S}(-1)^{u\cdot s}\), \(k(u)=(76-W(u))/2\), \(q(u)=\binom{k(u)}2\bmod 2\), \(\sigma(u)=(-1)^{q(u)}\), and \(K(x)=2^{-12}\sum_u\sigma(u)(-1)^{u\cdot x}\). The physical indicator \(\eta\) is 1 on unordered distinct-pair sums of S, and 0 elsewhere, including the origin. The function \(T\) counts unordered four-element subsets of S by actual sum. The polarization of \(q\) is the alternating matrix \(M\): its general formula is \(\sum_s(u\cdot s)(v\cdot s)+(\sum_s u\cdot s)(\sum_s v\cdot s)\), and the last term vanishes here.

Let \(\varphi=64K\) and \(s=\varphi(0)\), with \(s=+1\) denoting hyperbolic and \(s=-1\) elliptic. Completing the square in the Gauss sum gives \(\varphi(x)=s(-1)^{q(M^{-1}x)}\). In particular \(\lvert\varphi\rvert=1\), \(\sum_x\varphi(x)=64\), and exactly 2080 points have \(\varphi=1\). The inverse identity at zero, \(T(0)=\eta(0)=0\), gives
\[
\sum_x\varphi(x)\eta(x)=1264-26s .
\]
Since S is Sidon, \(\sum \eta=\binom{76}{2}=2850\). Thus the **actual distinct set**
\[
P=\{x:\varphi(x)=1\text{ and }\eta(x)=0\}
\]
has cardinality \(2080-(2057-13s)=23+13s\), namely 36 or 10. These are points, not pair multiplicities.

## 2. Integer congruence and physical rank

Use the unnormalized Fourier transform
\[
\widetilde h(x)=\sum_y h(y)(-1)^{x^{\mathsf T}M^{-1}y}.
\]
Its frequency as an ordinary dot-product transform is \(u=M^{-1}x\). The Gauss formula gives
\[
\varphi(x+y)=s\varphi(x)\varphi(y)(-1)^{x^{\mathsf T}M^{-1}y},\qquad
\widetilde\varphi(x)=64\sigma(u).
\]
Multiply the inverse identity from Section 1 by 16. Integrality of \(T\) yields \(26\varphi(x)+(\varphi*\eta)(x)\equiv0\pmod{16}\) at every x, including the origin. Substituting the Gauss product formula and dividing by the unit \(\varphi(x)\) gives \(\widetilde{(\varphi\eta)}(x)\equiv-26s\pmod{16}\).

The pointwise identity \(\varphi\eta=\varphi+1-\eta-2\,1_P\) holds on all four combinations of signs and occupancy. The transforms of \(\varphi\) and 1 are multiples of 16. Distinct-pair uniqueness gives \(\widetilde\eta(x)=(W(u)^2-76)/2\) exactly, including \(u=0\). Every k is even. Thus \(q=k/2\bmod2\), \(W=76-2k\equiv4(1-q)\pmod8\), and \(W^2/2\equiv8(1-q)\pmod{16}\). Consequently
\[
2\widetilde{1_P}(x)\equiv 14+8q(u)+26s\pmod{16}.
\]
Write \(p(u)=\#\{y\in P:u\cdot y=1\}\), so \(2\widetilde{1_P}(x)=2|P|-4p(u)\). The identity \(2|P|=46+26s\) gives
\[
-4p(u)\equiv8q(u)\pmod{16},\qquad p(u)\equiv2q(u)\pmod4.
\]
This holds for every ordinary linear functional u, not just those indexed by points of S.

The parity of \(p(u)\) being zero for all u gives \(\bigoplus P=0\). Also \(q_P(u)=\binom{p(u)}2\bmod2=p(u)/2\bmod2=q(u)\). Polarize both sides: \(\sum_{y\in P}yy^{\mathsf T}=M\). Its image is contained in the actual linear span of P, so \(12=\operatorname{rank}M\le |P|\). (The XOR-zero relation strengthens this to \(\le |P|-1\) for nonempty P, but is not needed.) This rules out \(s=-1\), which has only 10 elements in P. In the surviving hyperbolic case \(|P|=36\), \(0\in P\), \(P\cap\Delta(S)=\varnothing\), \(q(M^{-1}y)=0\) for each \(y\in P\), \(P\) has XOR zero and \(q_P=q\).

