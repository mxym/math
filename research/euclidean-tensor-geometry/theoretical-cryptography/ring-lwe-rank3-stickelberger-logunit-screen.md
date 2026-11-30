# Stickelberger and log-unit methods on the rank-three Ring-SIS kernel

**Status, 2026-11-30.** This is an applicability check and a finite screen toward the polynomial-time Ring-LWE recovery objective. It supplies no short-relation finder with an asymptotic guarantee. The reproducible experiment is `rank3_logunit_screen.py`.

## 1. The module has trivial ideal-class data

Put \(R=\mathbb Z[X]/(X^N+1)\), with \(N\) a power of two, and normalize a public unit sample to \(a_3=1\) in \(R/qR\). For any lifts \(a_1,a_2\in R\), the three-sample kernel is

\[
M=\{(u_1,u_2,u_3)\in R^3:a_1u_1+a_2u_2+u_3=0\pmod q\}.
\]

It has the explicit \(R\)-basis

\[
e_1=(1,0,-a_1),\quad e_2=(0,1,-a_2),\quad e_3=(0,0,q).
\]

Indeed \(w=(a_1u_1+a_2u_2+u_3)/q\in R\), and each \(u\in M\) is uniquely \(u_1e_1+u_2e_2+we_3\). Thus \(M\cong R^3\) and its determinant ideal is \(qR\), which is principal. In particular its Steinitz class is trivial. The Stickelberger class relations of Cramer–Ducas–Wesolowski act on ideal classes; applying those relations to this module's determinant class produces no nontrivial class correction. This does **not** rule out a new algorithm that uses Stickelberger arithmetic on additional ideals constructed from the module, but such ideals and an effective short-vector map would have to be specified.

## 2. What cyclotomic units can change

For a relation \(v=(u_1,u_2,u_3)\), multiplication by a unit \(\varepsilon\in R^\times\) preserves the kernel and scales all three coordinates by the same \(\varepsilon\). At every split CRT root \(\rho\), the projective point \([u_1(\rho):u_2(\rho):u_3(\rho)]\), wherever defined, is unchanged. Unit multiplication can rebalance spectral energy, but cannot select a new projective direction in the two-dimensional kernel plane of a slot. The CDPR short-generator decoder starts from an **already known generator** of a principal ideal. An explicit basis of the rank-three module is not a short generator of the module, so that decoder is not directly a search procedure for \(v\).

There is an exact continuous lower bound on every unit orbit. Let \(\zeta=\exp(\pi i/N)\) and

\[
S_h(v)=\sum_{i=1}^3|u_i(\zeta^{2h+1})|^2,\qquad
Q(v)=\frac1N\sum_{h=0}^{N-1}S_h(v).
\]

For every algebraic unit, \(\prod_h|\varepsilon(\zeta^{2h+1})|^2=|N_{K/\mathbb Q}(\varepsilon)|^2=1\). Hence AM–GM gives

\[
Q(\varepsilon v)=\frac1N\sum_h|\varepsilon(\zeta^{2h+1})|^2S_h(v)
\ \ge\ \left(\prod_h S_h(v)\right)^{1/N}=:Q_{\rm cont}(v). \tag{1}
\]

Equation (1) permits arbitrary positive spectral scalings with product one, so it is an optimistic lower bound even for a perfect log-unit decoder. It applies separately to each already known vector. For a fixed reduced integer basis, \(\min_{v\text{ a nontrivial basis row}}Q_{\rm cont}(v)\) bounds any algorithm that only multiplies its basis rows by units **as integral vectors**. It says nothing about new linear combinations of basis rows or coefficientwise reduction modulo \(q\) after multiplying by a unit.

## 3. Finite rank-three screen

For each instance, construct the same q-first rank-three kernel basis as the generic screen, run integer LLL and two BKZ-20 tours, then scan **every nonzero-mod-q basis row**. The script computes (1), searches products of \((1-X^j)/(1-X)\) and their inverses for odd \(3\le j<N\) by unit-orbit coordinate descent, and verifies the chosen resulting vector with exact integer negacyclic arithmetic and the mod-\(q\) kernel equation. A synthetic unit-multiplied vector checks that the optimizer can make a nontrivial move. The script also checks all **single** unit moves followed by coefficientwise centering modulo \(q\), which lies outside the scope of (1). At \(N=128\), BKZ uses 192-bit MPFR because default double precision aborts in Babai reduction.

| \(N,q,\sigma\) | Fourier \(Q\) budget | Best BKZ-20 basis row \(Q\) | Best unit result \(Q\) | Lowest continuous \(Q_{\rm cont}\) among basis rows | Largest unit-only \(Q\) gain allowed by (1) |
|---|---:|---:|---:|---:|---:|
| \(64,6529,6\) | 249,481.19 | 516,135 | 516,135 | 373,354.77 | 1.38243 |
| \(128,12289,7\) | 757,583.96 | 189,134,528 | 189,134,528 | 128,442,381.23 | 1.47252 |

The continuous lower bound itself misses the Fourier budget by about \(1.50\times\) at \(N=64\) and \(169.54\times\) at \(N=128\). Therefore no **exact integral** unit scaling of these particular BKZ basis rows can meet this chosen target, regardless of the log-unit search algorithm. The actual greedy unit orbit does not shorten the best row in either instance. Among all basis rows, applying one cyclotomic unit and then centering coefficients modulo \(q\) also gives no improvement: the best resulting \(Q\) remains 516,135 and 189,134,528 respectively. Products of multiple units with intermediate modulo-\(q\) centering are not bounded by (1) and were not exhaustively searched.

The displayed Fourier budget is a sufficient threshold for roughly \(1/N\) character bias, not a sharp boundary between polynomial and negligible bias. For example, \(Q/B_F\approx 2.07\) at \(N=64\) still corresponds to an inverse-polynomial Gaussian bias in that finite parameterization. These one-seed observations do not imply an asymptotic barrier to polynomial-time Ring-LWE recovery.

Reproduction under WSL Python with NumPy and fpylll:

```sh
python3 rank3_logunit_screen.py --N 64 --q 6529 --sigma 6 --seed 0 --bkz-block 20 --bkz-loops 2 --modular-neighbors
python3 rank3_logunit_screen.py --N 128 --q 12289 --sigma 7 --seed 0 --bkz-block 20 --bkz-loops 2 --precision 192 --modular-neighbors
```

## 4. Algorithmic consequence

The missing operation is one that *changes the projective kernel directions* while controlling coefficient norm. Unit balancing and Stickelberger class relations do not supply that operation on the normalized rank-three kernel. This is a precise limit of the tested transfer of CDPR/CDW, not a hardness proof for Ring-LWE.

Primary sources: Cramer–Ducas–Peikert–Regev, *Recovering Short Generators of Principal Ideals in Cyclotomic Rings* (EUROCRYPT 2016), https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf ; Cramer–Ducas–Wesolowski, *Short Stickelberger Class Relations and Application to Ideal-SVP* (EUROCRYPT 2017), https://eprint.iacr.org/2016/885.pdf .
