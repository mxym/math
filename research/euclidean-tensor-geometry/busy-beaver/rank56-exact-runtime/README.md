# An exact step count for the published rank-56 Busy Beaver machine

**Time analysis by mxym; the machine and its blank-tape halting proof are from the [maxilism rank-56 development](https://github.com/maxilism/busy-beaver-research/tree/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56), using Pavel Kropitz's M3. This is not a new machine, population, fast-growing-hierarchy level, or leaderboard submission.** We count ordinary physical transitions, including the final `1RZ`. The [upstream paper](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/results/bb-8-2/rank56.pdf) and its certificate give the exact population, constituent window clocks, and the first rewrite clock. Here we compose them into an exact total-time recurrence and an explicit two-sided estimate.

Use the standard eight-state binary table, starting in A on the blank tape:

```
1LH1RZ_1LC1RF_1RE0LD_0RB0LG_1RA0RC_1RB0LC_0LC1RB_0LE0LB
```

Write `f₀(x)=x+1`, `fᵣ₊₁(x)=iter(fᵣ,2x+2,0)`. For r,p,x≥0 let `v(r,p,x)=iter(fᵣ,p,x)`. The three register values specific to the published machine are

```
a=v(56,2,0),  b=v(4a,30,0),  c=v(4b,2a+2,0).
```

It halts with the known exact population `16c+8b+24`. Its physical running time τ satisfies **128c² < τ < 129c²**; more sharply, the entire excess above 128c² is at most `20000 b²c + 30000 b³`. Thus e.g. `S(8) > 128c²`, on an actual blank-tape halter. This strengthens the immediate runtime estimate obtained by counting its final ones; it does not outrun the original machine.

## Exact value, not just the estimate

For r≥1 define the physical tick costs of the three register rewrites (H ends just before the final halt instruction):

```
R(r,x) = 96x² + 208rx + 352x  + 184r + 256
G(r,x) = 96x² + 416rx + 1104x + 244r + 689
H(r,x) = 96x² + 208rx + 464x  + 140r + 371.
```

Let C(r,p,x) count evaluation of p rank-r units from register x. It is the following well-founded numerical recurrence (lexicographic order on (r,p)):

```
C(0,p,x) = C(r,0,x) = 0
C(r,p+1,x) = R(r,x) + C(r−1,2x+2,0) + C(r,p,fᵣ(x))   (r≥1).
```

Then the exact total, including the halt move, is

```
τ = 35243
  + C(56,2,0)        + G(56,a)
  + C(4a,30,0)       + G(4a+1,b)
  + C(4b,2a+2,0)     + H(4b,c) + 1.
```

The initial 35,243 transitions, all three phase boundaries, and the identity of the final tape are inherited from the pinned upstream proof. No recursion of infeasible size needs to be *executed* to define this integer or to prove the bounds.

## Clock derivation

Use the upstream words U=01, V=11, D=U⁴, T=V², K=011. By the [seven primitive certificates](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/certificate.py) and [the four-extra-ticks F0 guard simulation](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Record.lean), the printed machine's costs are

```
sh=22,  re(b,j)=24+6b+6j,  tu(j)=21+6j,  sk(m)=24+4m,
sp(m)=33+4m, cl(m)=22+8m,  rs(m)=144+4m.
```

Reset has four F0 detours; the other rows have one. Padding a blank, merging adjacent exponents, or reinterpreting four U's as D changes no physical cell and costs zero.

* Peel(t): sum re(1,2j) for 0≤j<t, giving P(t)=6t²+24t.
* Odd preparation: set m=j+s+4, with d≥3 odd. Its cost is Q(d,j,s)=re(d,j)+tu(j+2+s)+sh·m+((d−3)/2)(sk(m)+sh·m). This follows the initial Reflect, Turn, m Shifts, and the repeated Skip/Shift pairs.
* Finishing preparation costs L(d,m)=sp(m)+re(1,m)+re(1,m+2)+cl(m+4)+sh·(d−2).

Now put d=2r+1 and m=8x+4. The printed clocks of the three [physical rewrites](https://github.com/maxilism/busy-beaver-research/tree/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean) are respectively

```
R = P(4x)+Q(d,8x,0)+L(d,m)
G = P(4x)+Q(d,8x,0)+rs(m)+sh·(m−1)+Q(m−1,0,2r)+L(m−1,2r+4)
H = P(4x)+Q(d,8x,0)+sp(m)+re(3,m)+tu(m+2)+sh·(m+4).
```

Expanding gives the three polynomials above. In the proof of `Recursion.blocks` the rank-zero increment only rebrackets a D, hence costs zero. At positive rank each unit makes one R(r,x) rewrite, evaluates 2x+2 units at rank r−1 from zero, and resumes at rank r with register fᵣ(x). This proves the C recurrence. Summing the three upstream phases proves the exact τ.

## Why the short two-sided estimate holds

For r≥1, y=v(r,p,x), induction gives

```
32(y²−x²) ≤ C(r,p,x) ≤ 32(y²−x²)+1000r²(y−x).
```

It suffices to prove the single-unit increment; summing telescopes. At r=1, y=2x+2 and R(1,x)=32(y²−x²)+304(y−x)−296, which lies between the two bounds. For r≥2 put y=fᵣ(x). The lower-rank work is bounded by the induction hypothesis from zero to y. The lower bound follows at once. For the upper bound it is enough that

```
1000(2r−1)y ≥ R(r,x)+32x²+1000r²x.
```

Indeed fᵣ(x)≥2r(x+1): each of the 2x+2 calls to fᵣ₋₁ increases its argument by at least r, since fᵣ₋₁ is strictly increasing and fᵣ₋₁(0)≥r. Also fᵣ(x)≥f₂(x)=2^(2x+3)−2≥2(x+1)². (Pointwise increase with rank follows inductively from the defining iteration.) Averaging these bounds gives y≥r(x+1)+(x+1)². Substitution proves the displayed inequality by coefficient comparison for r≥2.

The last C contributes at least 32c², and H alone contributes more than 96c². For the upper bound insert the three C bounds and the polynomials into the exact τ, using 56≤a≤b. The terms containing c outside 128c² are `(16000b²+832b+464)c`; all remaining positive terms are at most 30000b³. The claimed explicit error follows. Finally c≥f₄ᵦ(0)≥2^(4b+1)−2>10⁶b³ for b≥56: use f₁(z)=2z+2 and fᵣ₊₁(0)≥2fᵣ(0)+2 for r≥1. This makes the error strictly less than c².

## Independent reconstruction checks

Run `python3 verify.py` (standard library only). It applies the *actual printed transitions*, after interchanging the internal labels A/F as in the source, to 75 small instances of the three macro clocks and six block programs. It separately checks the physical blank seed at 35,243 ticks, the first printed rewrite R(56,0)=10,560, and the resulting exact tape at tick 45,803. The universal statements use the clock composition and the upstream proofs, not extrapolation from these tests.

**Attribution:** Pavel Kropitz's M3; maxilism's rank-56 machine, proof and primitive clocks, pinned above (CC BY 4.0). This note's contribution is the total-time composition, evaluated rewrite polynomials and two-sided bound, not those source results.
