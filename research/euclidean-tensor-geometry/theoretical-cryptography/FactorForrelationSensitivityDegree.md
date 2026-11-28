# 2-Forrelation has sensitivity approximate degree N^(1/4) up to logarithms

In [Shao's sensitivity-constrained polynomial relaxation, Definition 2.5](https://arxiv.org/html/2611.26231v1#S2), standard two-fold Forrelation has sensitivity approximate degree O_η(N^(1/4) log N) at every fixed error 0<η<1. Together with Shao's Theorem 5.6 lower bound Ω_η(N^(1/4)), this fixes the exponent of N in that relaxation. The upper bound in fact works for every real norm-one-or-smaller bilinear form, not just a normalized Hadamard matrix. It is **not** a one-clean-qubit query upper bound, a classical simulation of the function, or a separation of P and BQP.

Shao's model requires a real polynomial on the Boolean cube with total degree at most d, absolute value at most 1 everywhere on that cube, additive error at most η on the promise, and every Boolean derivative of size at most d/(2n), where n is the number of Boolean inputs. The error and derivative conditions have different domains: we enforce the derivative bound on the entire cube, including off-promise inputs. The proof below in fact puts the range and derivative bounds on the full continuous box before multilinearization.

## 1. A polynomial clipping primitive with uniform bounds

For an odd positive integer m define
```
S_m(s) = sin(m arcsin(s))/(m s),            S_m(0)=1,       |s|≤1.
```
It is an even rational-coefficient polynomial of degree at most m−1. Indeed for m=2k+1 the finite geometric-series identity gives
```
S_m(s) = (1+2∑_{j=1}^k T_j(1−2s²))/m,
```
where T_j is the ordinary Chebyshev polynomial, T_j(cos θ)=cos(jθ). The same identity with θ=arcsin s shows that S_m is the average of cos(2jθ) for −k≤j≤k. Thus |S_m|≤1. The sine numerator also gives |S_m(s)|≤1/(m|s|) for nonzero s. Using 1−cos u≤u²/2 and |arcsin s|≤π|s|/2 gives
```
0 ≤ 1−S_m(s)² ≤ min(1, 3m²s²).
```
To see the constant explicitly, 1−S²=(1−S)(1+S)≤2(1−S)≤(m−1)²(arcsin s)², and π²/4<3.

Fix L>0, put K=L/m, and on [−L,L] set
```
g(t) = ∫_0^t S_m(u/L)² du,                h(t)=t−g(t).
```
These are odd polynomials of degree at most 2m−1. The following bounds hold on the entire interval:
```
|g(t)| ≤ 2K,        0≤h'(t)≤min(1,3t²/K²),        |h(t)|≤t²/K.   (1)
```
For the first inequality, integrate min(1,K²/u²) over u≥0, where the majorant has integral 2K. For the last inequality integrate the derivative, yielding min(|t|,|t|³/K²)≤t²/K. If L² is rational, all coefficients are rational, because the kernel is even.

## 2. Bilateral clipping

Let N≥1, let A be a real N×N matrix of operator norm at most 1, and set L=√N. For x,y∈[−1,1]^N write
```
F(x,y) = xᵀAy/N,
B(x,y) = F(x,y) − (∑_i x_i h((Ay)_i) + ∑_j y_j h((Aᵀx)_j))/N.
```
We have |F|≤1. The contractions of x and y have norm at most L, so (1) applies at every coordinate on the full box. The approximation and degree estimates are
```
|B−F| ≤ 2/K,              deg B ≤ 2m.                         (2)
```
The two errors are each at most 1/K: multiply |h(t)|≤t²/K by |x_i|≤1 or |y_j|≤1, sum, and use ||Ay||²,||Aᵀx||²≤N.

More importantly, differentiation cancels the potentially large linear term on **each** side:
```
∂B/∂x_i = [g((Ay)_i) − ∑_j A_ij y_j h'((Aᵀx)_j)]/N.
```
The absolute value of the second summand inside brackets is bounded by √(3N)/K: the row of A has Euclidean norm ≤1, |y_j|≤1, and
```
∑_j h'((Aᵀx)_j)² ≤ ∑_j h'((Aᵀx)_j) ≤ 3||Aᵀx||²/K² ≤ 3N/K².
```
The transpose yields the identical bound for a y-coordinate. Hence
```
max_i |∂_i B| ≤ 2K/N + √3/(K√N).                            (3)
```
Restricting the continuous derivative to a Boolean half-difference cannot increase this bound. Clipping just one of the two sums would not give this cancellation on both blocks. Unlike estimates using an entrywise bound on A, (3) does not depend on the maximum individual matrix entry.

## 3. Amplification with controlled degree and slope

Given −1≤a<b≤1, put Δ=b−a and define a promise function f(x,y) that is −1 when F≤a and +1 when F≥b, undefined otherwise. Reversing its signs has no effect on the bound. Put R=max(N^(1/4),8/Δ). First assume R≤√N. Choose m as the largest odd integer not exceeding √N/R. It is at least one third of √N/R, so R≤K≤3R and m≤N^(1/4)≤R. Then (2) gives error ≤Δ/4, and (3) gives max_i |∂_iB|<8R/N, using R≥N^(1/4).

Set t=(B−(a+b)/2)/4. On the full box t lies in [−1,1], since |B|≤|F|+2/K≤3 and |(a+b)/2|≤1. On the promise its sign equals f and |t|≥Δ/16. For an odd ℓ≥512/Δ use the monotone odd polynomial
```
J_ℓ(t) = [∫_0^t S_ℓ(u)²du] / [∫_0^1 S_ℓ(u)²du].
```
It has degree ≤2ℓ−1, image in [−1,1], and slope ≤8ℓ. Indeed the denominator is at least 1/(8ℓ), by integrating S_ℓ(u)²≥1/4 on [0,1/(2ℓ)]. Integrating the bound S_ℓ(u)²≤1/(ℓu)² shows that, for t>0, 1−J_ℓ(t)≤8/(ℓt). Thus on the promise f·J_ℓ(t)≥3/4.

For fixed error η≥1/4 no further amplification is needed. For smaller η use the majority polynomial of an odd number s=O(log(2/η)) of independent signs each of mean J_ℓ(t). As a function of their mean a∈[-1,1], the polynomial gives expected majority, lies in [−1,1], has degree ≤s, and has slope ≤s. For the slope, couple each sign for two mean values a,a′; their outcomes differ with probability |a−a′|/2, and any majority disagreement changes the output by at most 2. Hoeffding's bound gives promise error at most 2 exp(−9s/32), since the magnitude of the mean is at least 3/4. With s chosen accordingly the resulting polynomial p has approximation error ≤η and
```
deg p ≤ 4mℓs,                max_i |∂_i p| ≤ 16ℓs R/N.
```
Choose d=ceil(64ℓs R). The degree is ≤d and the derivative is at most d/(4N), the required value for n=2N variables. Replace powers of Boolean inputs with their reductions modulo x_i²=y_i²=1 to obtain the unique multilinear representation. This does not change the values or discrete derivatives on the cube. The earlier claims about the full box refer to the polynomial before this replacement.

Choose the least admissible odd ℓ. If instead R>√N, then 8/Δ>√N and Δ^(-2)>N/64. The exact Boolean polynomial for any completion of f has degree at most 2N and Boolean derivatives of size at most 1, so d=4N always works. This also gives a universal alternative in the first case. In all cases we obtain
```
sensitivity approximate degree_η(f)
   ≤ min{4N, C log(2/η) [N^(1/4)/Δ + Δ^(-2)]}
```
for an absolute constant C. In the branch R≤√N, the construction is explicit: use the above univariate recurrence, rational multiplication and integration, and matrix-vector multiplication. For rational entries and thresholds given in binary, the pre-multilinearized arithmetic circuit has size polynomial in N, input bit size, 1/Δ and log(2/η), and all fixed univariate coefficients have polynomial bit lengths. The analytic statement itself permits arbitrary real matrices.

## 4. Forrelation and the precise implication

For A the normalized Walsh–Hadamard matrix, use the promise of [Shao, §5 and Theorem 5.6](https://arxiv.org/html/2611.26231v1#S5): thresholds a=ε/4 and b=ε/2 for ε=(60 log N)^(-1). Our signs are reversed relative to that paper, which changes neither the norm nor the degree. The preceding general construction yields O_η(N^(1/4) log N). Shao's lower bound uses the [Girish–Raz–Zhan restriction/Fourier-growth reduction](https://arxiv.org/abs/2007.03631). Thus no argument using only these four polynomial constraints and that approximation promise can prove any query lower bound N^(1/4+c) with fixed c>0. A stronger lower bound for actual DQC1 algorithms could exploit additional constraints on their circuit polynomials; the construction here supplies no such circuit.

There is a sharp reason not to extrapolate to every multi-fold form by iterating the argument. For the analogous three-fold expression xᵀH diag(y)Hz/N with x=z=1 and H normalized Walsh–Hadamard, the value is exactly y_0. One bit flip takes it from one promise class to the other, so the discrete-derivative condition alone forces d≥6N(1−η) (there are 3N bits). This is not a lower bound for the interleaved two-fold case or for a promise that excludes those inputs.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_forrelation_sensitivity_degree.py
```
The checker verifies the rational clipping identities against independent trigonometric formula recurrences, replays exact clipping and amplifier checks, uses both signed Hadamard and nonsymmetric real rational contractions, and verifies bilateral partial and discrete derivatives on finite cases. The degree theorem uses the analytic bounds above, not a finite-grid approximation.
