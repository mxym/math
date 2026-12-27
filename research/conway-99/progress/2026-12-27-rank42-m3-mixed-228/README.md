# Exact sign overlap of the two genuine minima forces the mixed phase

Zhang, Yongxian

For both remaining selected E212, rank-seven, negative-center, t=4, m=3 spectra (119/5 and 120/6), continue from the [true 228 fields](https://github.com/mxym/math/commit/5bd96335a5f3d9eea7ddbd19730767d62c62fc48) and [opposite-slot reduction](https://github.com/mxym/math/commit/2a8b3286683ff91bae1578daeb1873e05b1b5848). Neither entire spectrum is excluded.

## Only the mixed phase can occur

The true charge-one field s has six positive and seventeen negative sites. The true charge-two field T has three positive and 25 negative sites, including b₁,b₂ as positives, and s·T=−3. Each bᵢ is s-neutral. **F₁,F₂ are both negative for both fields**: for T, use T=Δ_{U₁}+d_{b₂}=Δ_{U₂}+d_{b₁}, the ordinary rule Δ_{o}=d_{f(o)}, and f(Fᵢ)=Cᵢ adjacent to Uᵢ. The second term is zero or negative at each ordinary site, and −1 is the minimum.

Let ν count the bᵢ paired to z rather than v. If ν=0 or 2, T's third positive is z or v respectively, both s-positive. Consequently s·T≥1−5+2=−2: the common positive costs +1, at most five of the six s-positive sites remain available to pair with a T-negative, no T-positive is s-negative, and the two common negatives contribute +2. This contradicts s·T=−3. Thus **ν=1**: one bᵢ is paired to z, the other to v, and T(z)=T(v)=0. In particular the five-vertex negative path in V of the true-228 theorem is now unconditional in both spectra.

Let a,b be the numbers of T-positive sites that are s-positive, s-negative, respectively; write x for s-positive/T-negative and y for s-negative/T-negative. Then a+b≤1, y≥2, x≤4−a (exclude z,v). The equality a−b−x+y=−3 forces
```
(a,b,x,y)=(0,1,4,2).
```
Hence T's third positive is s-negative, all four s-positive sites outside {z,v} are T-negative, and the only two common negative sites are F₁,F₂. These are exact support statements, not merely bounds.

## An exact p-anchor count and a forbidden identity

The two low anchors satisfy s(Uᵢ)=1−uᵢ, with uᵢ the number of physical p-neighbors in {z,v,bᵢ}. Evaluating T at p via Δ_{U₁}+d_{b₂} gives
```
 T(p)=1−|N(p)∩{z,v,b₁,b₂}|.
```
At least one of these four is local: if none were, F₁,F₂ would each require two ordinary anchors among the three low C vertices; they would share one in addition to their two physical common sites z,v. Since p is s-negative and not one of F₁,F₂, T(p)≥0. Thus **exactly one of z,v,b₁,b₂ is local, and T(p)=0**. The third T-positive is a negative site of H (not p): it is physical by the true-228 theorem. In particular neither U₁ nor U₂ is s-negative. If z or v is local they are both neutral; if a single bᵢ is local the corresponding Uᵢ is neutral and the other positive.

Also no Uᵢ belongs to S(F₄) and no bᵢ belongs to S(C₄), where S(o)=N(o)∩X. Suppose Uᵢ∈S(F₄). The mixed Gram equality gives bᵢ∈S(C₄), since the two common sites on the Cᵢ/F₄ side are Uᵢ,R, and on the opposite side z is present but v is not (z is the only positive of S(C₄)). Thus bᵢ=t, the neutral site of S(C₄), and exactly one of z,bᵢ is local because precisely one of z,t is matched to p there. By the exact p count, v is remote. Write S(F₄)={v,w,R,L}, where R,L have opposite colors to the rare pair v,w in the normalized physical plane. The color of Uᵢ is minus that of R, so Uᵢ cannot be R or L. It is local and therefore cannot be v; it must be w. Now uᵢ=1 since exactly one of z,bᵢ is local, so Uᵢ is neutral and w=b₃ is the neutral site of S(F₃)={z,a₃,b₃}. The mixed Cᵢ/F₃ intersection therefore forces S(C₃) to meet S(Fᵢ)={z,v,bᵢ}. Neither z nor bᵢ=t can be in S(C₃), since S(C₃) and S(C₄) share only p. Thus v∈S(C₃); since it is remote it is R₃. In particular s(R₃)=1. But S(F₃) contains the local b₃=Uᵢ, so u₃≥1. The low C₃ identity s(U₃)+s(R₃)=1−u₃ forces u₃=1 and U₃=q, the unique negative p-neighbor. The s-neutral C₃ is a common vertex of the unique negative edge p,q seeing the positive v, which the [negative-edge triangle theorem](https://github.com/mxym/math/commit/1b28927d67b07c76cec8bdd0b46dd7c32da576c6) forbids. The reverse implication bᵢ∈S(C₄)⇒Uᵢ∈S(F₄) is the same mixed intersection count. This proves both nonidentifications without any assumed color orientation of the third low pair.

The companion Python script checks the finite exact sign arithmetic; the physical anchor and intersection arguments are given above.