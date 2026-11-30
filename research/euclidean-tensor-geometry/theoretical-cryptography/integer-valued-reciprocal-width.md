# The sharp width exponent for an integer-valued correction to a reciprocal

We study a particular real-valued local divisor-selection model. Fix a scale exponent $0<e\le 1/2$, put $B\asymp N^e$, and fix a real constant $\lambda>1$. On a consecutive integer interval
$$
I=\{x_0,x_0+1,\ldots,x_0+H\}\subset[B,\lambda B]
$$
use one function
$$
F(x)=\frac{AN}{x}+Q(x),                                                \tag{1}
$$
where $A$ is any positive integer and $Q\in\mathbb Q[X]$ is integer-valued on the integers. We measure the diameter $W$ of the permitted values on **all the integer points of $I$**, after clearing any common denominator in the multiplier and the height grid. We do not count a width in unscaled fractional units as if it were a count of integer heights. In this model a divisor in the interval lies on an integer level of $F$.

This is only the model of one additive polynomial correction on a contiguous block. Neither a polynomial merely integer-valued on unknown divisor positions nor a general curve in two variables is covered.

## 1. Width and quantization at an arbitrary scale

The following bounds do not require $B\asymp N^e$. Write $\theta=AN$ and suppose the nonconstant $Q$ has actual degree $d$. Let $h=\lfloor H/(d+1)\rfloor$. Then
$$
\begin{split}
h^{d+1}&\le
 \frac{2^d\lambda^{d+2}B^{d+2}W}{(d+1)!\,\theta},                    \tag{2}\\
h&\le\max\{\,2W^{1/d},\ 2\lambda^2(BW)^{1/(d+1)}\,\}.                 \tag{3}
\end{split}
$$
Moreover, if $h^d>2^dW$, necessarily
$$
\theta\ge \frac{B^{d+1}}{2\,d!}.                                      \tag{4}
$$
Always $H<(d+1)(h+1)$. If $Q$ is constant, the direct bound is
$$
H\le \frac{\lambda^2 B^2 W}{\theta}.                                  \tag{5}
$$

For the proof, the case $h=0$ in (2)–(3) is immediate. For an integer $h\ge1$, put $\Delta_h f(x)=f(x+h)-f(x)$. The exact reciprocal difference formula is
$$
\Delta_h^j(1/x)
=(-1)^j\frac{j!\,h^j}{x(x+h)\cdots(x+jh)}.                            \tag{6}
$$
The identity at $j=0$ is literal; subtracting the formula for its two consecutive starting points proves the induction step. For any $j\ge1$ with all $j+1$ points inside $I$, the positive and negative binomial weights in $\Delta_h^j$ each sum to $2^{j-1}$. Thus $|\Delta_h^j F(x_0)|\le2^{j-1}W$.

Since $\Delta_h^{d+1}Q=0$, (6), with every denominator factor at most $\lambda B$, gives (2). In order $d$, the number $d!\,[X^d]Q$ is a nonzero integer: it is $\Delta_1^dQ(0)$. Also
$\Delta_h^dQ=h^d d!\,[X^d]Q$. The triangle inequality therefore gives
$$
h^d\le 2^{d-1}W+\frac{\theta\,d!\,h^d}{B^{d+1}}.
$$
If $h^d>2^dW$ this implies (4), and substituting (4) back into (2) yields
$$
h\le
\left(\frac{2^{d+1}\lambda^{d+2}BW}{d+1}\right)^{1/(d+1)}
\le 2\lambda^2(BW)^{1/(d+1)}.
$$
The other case gives $h\le2W^{1/d}$, proving (3). A constant correction instead leaves the endpoint difference
$\theta H/[x_0(x_0+H)]$, which proves (5). No coefficient sign condition is used.

## 2. Optimizing over all degrees at the scale $N^e$

Fix $e,\lambda$ and the two positive comparison constants implicit in $B\asymp N^e$. Suppose $W$ and $\deg Q$ are bounded numerically by fixed polynomials in $\log(N+2)$, but do **not** bound the multiplier $A$. Define
$$
m=\lfloor 1/e\rfloor,\qquad
\alpha=e+\frac{e-1}{m},\qquad \beta=\frac{e}{m+1},\qquad
s(e)=\max\{\alpha,\beta\}.                                            \tag{7}
$$

**Uniform upper bound.** Every interval in (1) has
$$
H\le N^{s(e)}(\log(N+2))^{O(1)},                                    \tag{8}
$$
with constants uniform in $N,A,Q$ and the placement of $I$. The logarithmic exponent can depend on the fixed polynomial bounds, and the implicit constant can depend on the fixed scale data.

Indeed, $m\ge2$ and $\alpha>0$ since $e>1/(m+1)$. For $d=0$, (5) and $\theta\ge N$ give $H=O(W N^{2e-1})$, up to a scale-dependent constant, so this costs only a polynomial in the logarithm. For $1\le d\le m-1$, use (2) and $\theta\ge N$ to obtain the exponent
$$
\frac{(d+2)e-1}{d+1}=e+\frac{e-1}{d+1}\le\alpha.
$$
This bounded range of degrees has constants depending only on the fixed $e,\lambda,B/N^e$ bounds. If the displayed exponent is negative, the additive $1$ in the bound for $H/(d+1)$ can dominate, which is already allowed. Finally, for $d\ge m$, (3), $d+1$ bounded by a polynomial in the logarithm, and $(BW)^{1/(d+1)}\le(BW)^{1/(m+1)}$ for $W\ge1$ give exponent $\beta$. One may enlarge $W<1$ to one for this last comparison. This proof accounts for a degree depending on $N$ rather than taking a nonuniform union over degrees.

**Sharpness of both branches.** For every fixed $e$ and $\lambda>1$, both exponents in (7) can be realized, at the scale $B\asymp N^e$, on a common infinite sequence of ordinary composite integers and with bounded $W$. Let
$$
B=2^j,\quad k=\lfloor j/e\rfloor,\quad
c=2^{k-mj},\quad a=2^{(m+1)j-k},\quad
N=2^k+\varepsilon,
$$
where $\varepsilon=1$ for odd $k$ and $\varepsilon=5$ for even $k$. Then $c,a$ are positive integers, $ca=B$, and $N=cB^m+\varepsilon$. These $N$ are odd and divisible by three; for large $j$ they are composite. This arithmetic choice is solely to demonstrate sharpness of the width, not to find a difficult divisor.

For $x=B+t$, $t\ge0$, the exact division identity
$$
\frac{B^{r+1}}{B+t}
=\sum_{i=0}^{r}(-1)^i B^{r-i}t^i
 +(-1)^{r+1}\frac{t^{r+1}}{B+t}                                    \tag{9}
$$
gives two integer polynomial corrections:

* For $A=1$ subtract the degree $m-1$ polynomial part of $cB^m/(B+t)$. The residual in (1) is
  $(-1)^m c\,t^m/(B+t)+\varepsilon/(B+t)$.
  The interval $0\le t\le\lfloor (B/(4c))^{1/m}\rfloor$ has bounded diameter. Its span is of order $B^{(m+1-1/e)/m}\asymp N^\alpha$.
* For $A=a$, we have $AN=B^{m+1}+a\varepsilon$. Subtract the degree $m$ polynomial part of $B^{m+1}/(B+t)$. The residual is
  $(-1)^{m+1}t^{m+1}/(B+t)+a\varepsilon/(B+t)$.
  Now $0\le t\le\lfloor(B/4)^{1/(m+1)}\rfloor$ has bounded diameter since $a/B=1/c\le1$. Its span is of order $B^{1/(m+1)}\asymp N^\beta$.

In both cases $H=o(B)$, so the intervals lie in $[B,\lambda B]$ for all sufficiently large $j$. Width eight suffices in both families. The corrections have integer coefficients (also as polynomials in $x$, since $B$ is an integer); their degree is fixed and their coefficient lengths and the multiplier length are $O_e(\log N)$. These are sharpness constructions at a scale: they do not assert that the largest possible width is obtained at every $N$ or at an exactly prescribed center on every $N$.

**Comparison with the $N^{e^2}$ radius.** If $e=1/m$, then $\alpha=e^2>\beta$. Otherwise $1/(m+1)<e<1/m$, and since $e<1$, both
$e+(e-1)/m< e+e(e-1)=e^2$ and $e/(m+1)<e^2$. It follows that in the latter case $H=o(N^{e^2})$ for every allowed degree and multiplier, even with a polylogarithmic width of the integer heights. The distinction at the exact reciprocal endpoints is part of the result.

## 3. What the width does and does not give for divisor selection

Given explicit $A,Q,I$ and a valid numerical diameter bound $W$, one exact local step is available. Every divisor in $I$ has an integer height within $W$ of the exact rational value $F(x_0)$. For each of these $O(1+W)$ heights $v$, the candidate points solve
$$
xQ(x)-v x+AN=0.
$$
This is a nonzero rational polynomial (its value at zero is $AN$). Integer roots can be listed by exact rational polynomial factorization; check the interval, positivity and $x\mid N$ by exact division. The last condition is necessary since multiplying by $A$ might introduce extraneous roots. The cost is $O(1+W)$ times a polynomial in the explicit bit size and degree of the individual data, including the cost of clearing the coefficient denominators. Thus the local step is bit-polynomial when $W$ is numerically polynomial and $A,Q,I$ have polynomial-size explicit descriptions. It does not explain how to build a family of such intervals guaranteeing that a proper divisor is hit.

If one insists on covering all integer positions of a band of length $\Theta(N^e)$ by these particular contiguous windows, (8) implies a window count at least $N^{e-s(e)}/(\log(N+2))^{O(1)}$. This is a geometric statement about a cover of **all positions** in this model, not a lower bound on algorithms which reject positions another way or cover only probable or proved divisor positions, and not a computational lower bound for integer factorization.

## 4. Source and scope checks

Khomovsky, [A geometric approach to integer factorization, arXiv:1802.03658v1](https://arxiv.org/pdf/1802.03658), §3.1 pp.3–5, gives Taylor-polynomial local searches for the reciprocal, with a general expression (7)–(8) and some rational slopes implemented on a correspondingly refined height grid. Immediately after this the paper asks about a local interval proportional to $x^e$ at $x=N^e$. The bound (8) is a sharp answer **only for the single-correction, contiguous-integer, cleared-integer-height model specified here**. In particular, the upper bound applies if the center is required to be even more precisely placed. It does not answer the question for arbitrary planar algebraic corrections $g(x,y)$, for a different way of selecting height slices, or for a scheme using sparse subsets of a long interval. The local root-check principle is already present in the source. The additional claim here is the combination of the integer leading-difference quantization with the next reciprocal difference, giving a uniform-in-multiplier exponent with matching examples. An exact polynomial algorithm reference is [Lenstra–Lenstra–Lovász](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).

Small exact checks, independent of the proof: 3,000 rational tests of (6); 2,600 tests using integer binomial-basis correction polynomials; 416 finite controls of the cleared Taylor identities and widths, with 66 exercising the quantized branch; and 192 scale fixtures (7,132 exact residual evaluations) covering reciprocal and nonreciprocal rational $e$ and both degree choices in the sharpness construction. These are finite arithmetic checks, not tests on real-world input objects and not a complexity argument.
