# A uniform error bound for the published rank-56 Busy Beaver clock

**Acknowledgment and scope.** Pavel Kropitz supplied the M3 evaluator. Maxilism constructed the eight-state machine, proved its blank-tape halt and score, and **already gave its exact whole-machine clock and the lower bound τ>σ²/2** in [the follow-up paper](https://github.com/maxilism/busy-beaver-research/blob/a959a4ac70e2e5a3ae3f95cc622eee4dbe74a5a2/results/bb-8-2/rank56-time.pdf) and [the Lean theorem](https://github.com/maxilism/busy-beaver-research/blob/a959a4ac70e2e5a3ae3f95cc622eee4dbe74a5a2/support/verification/bb-8-2/rank56/lean/Clock.lean), in [commit a959a4a, 2026-11-29](https://github.com/maxilism/busy-beaver-research/commit/a959a4ac70e2e5a3ae3f95cc622eee4dbe74a5a2). An earlier version of this note cited only the original rank-56 paper and did not credit that prior exact clock. The recurrence below is an independent reconstruction, **not a priority claim**. The addition by mxym is an explicit uniform upper bound on the clock error. It locates the excess over σ²/2 to within a constant times the final register, not just on one side. This is not a new machine, population, or leaderboard submission.

Use the standard eight-state binary table, starting in A on the blank tape:

```
1LH1RZ_1LC1RF_1RE0LD_0RB0LG_1RA0RC_1RB0LC_0LC1RB_0LE0LB
```

Write `f₀(x)=x+1`, `fᵣ₊₁(x)=iter(fᵣ,2x+2,0)`. For r,p,x≥0 let `v(r,p,x)=iter(fᵣ,p,x)`. The three register values specific to the published machine are

```
a=v(56,2,0),  b=v(4a,30,0),  c=v(4b,2a+2,0).
```

The known exact population is σ=16c+8b+24. The final register `c` here is called `z` in the upstream follow-up. Let τ be the physical time through the final `1RZ`. We obtain the explicit estimates

```
128c² + (832b+464)c < τ < 128c² + (832b+4561)c,
(704b+80)c < τ − σ²/2 < (704b+4177)c.
```

In particular `128c² < τ < 129c²`. The lower side overlaps the earlier, machine-checked lower bound; the important distinction here is the matching upper estimate. Neither the upper estimate on this particular machine nor its exact runtime is an upper bound on S(8).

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

## A uniform upper bound for all register ranks

For r≥1, p,x≥0 and y=v(r,p,x), the excess cost satisfies

```
0 ≤ C(r,p,x) − 32(y²−x²) ≤ Bᵣ (y−x) < 4096(y−x)     if p>0,
Bᵣ = 4096 (1 − (3/4)^r).
```

For p=0 the excess and both non-strict bounds are zero. Single-unit bounds telescope. At rank one, y=2x+2 and R(1,x)=32(y²−x²)+304(y−x)−296, giving the assertion with B₁=1024. At r≥2 the nested computation is at rank r−1 from zero to y=fᵣ(x). The lower inequality follows immediately. The upper inequality will follow from

```
(Bᵣ−Bᵣ₋₁)y ≥ 128x² + (208r+352+Bᵣ)x + 184r+256.
```

Indeed the right side is R(r,x)+32x²+Bᵣx. To prove it, f₁(x)=2x+2 and f₂(x)=2^(2x+3)−2≥8(x+1)²−2. For k≥1, fₖ₊₁(x)≥2fₖ(x)+2: after x applications of fₖ from zero the value is at least x, and two more applications are allowed since x+2≤2x+2; use fₖ(u)≥2u+2. This last inequality holds by immediate induction on k from k=1. Thus y≥2^(r−2)f₂(x). Since Bᵣ−Bᵣ₋₁=1024(3/4)^(r−1) and (3/2)^(r−1)≥r/2, the left side is at least

```
256r (8x²+16x+6).
```

Its coefficients dominate 128, 208r+352+4096 and 184r+256 respectively for every r≥2. This completes the rank induction.

## Applying the uniform bound to this machine

Set K₀=128c²+(832b+464)c. The terminal polynomial and the lower register estimate yield τ>K₀. The earlier two stages and the constant part of the terminal polynomial give

```
τ−K₀ ≤ 4096c + 128a²+128b²+1664ab+29472a+6176b+50901
     < 4096c + 2600b² < 4097c.
```

The middle inequality uses 56≤a≤b. For the last one, c≥f₄ᵦ(0)≥2^(4b+1)−2>2600b²; the exponential bound follows by repeated rank doubling at zero as above. The lower bound also includes the positive cost 32b² from the second register computation and 96b² from its following rank-change polynomial. Hence τ−K₀>128b² > 32b²+192b+288 for b≥56. Finally, σ²/2=128c²+(128b+384)c+32b²+192b+288. Subtracting gives the stated interval for τ−σ²/2.

## Independent reconstruction checks

Run `python3 verify.py` (standard library only). It applies the *actual printed transitions*, after interchanging the internal labels A/F as in the source, to 75 small instances of the three macro clocks and six block programs. It separately checks the physical blank seed at 35,243 ticks, the first printed rewrite R(56,0)=10,560, and the resulting exact tape at tick 45,803. The universal statements use the clock composition and the upstream proofs, not extrapolation from these tests.

**Attribution:** Pavel Kropitz's M3; maxilism's rank-56 machine, proof, primitive clocks, exact total recurrence and σ²/2 lower bound (CC BY 4.0, linked above). The Python reconstruction and the uniform additive upper estimate with its application are by mxym.
