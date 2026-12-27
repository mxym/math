# The shared low remote cannot be the private neutral of the third opposite triple

Zhang, Yongxian

**Scope.** In both residual selected E212, rank-seven, negative-center, t=4, m=3 spectra (119/5 and 120/6), the point R shared by C₁,C₂ lies in one of the two opposite-color slots x,y of F₄. It cannot be the private neutral b₃ of F₃. No hypothesis on the two low mate choices, the common p,q triangle, or the full signed root board is added. This does not exclude the opposite-color slots or either whole spectrum.

Use the necessary footprints and pairings proved in 0c32191875a03a8686af0fa7fb6d98ac11265ec0; the neutral p,q triangle fact of 1b28927d67b07c76cec8bdd0b46dd7c32da576c6; the remote-z/neutral-ordinary-q-mate prohibition 8846a00fb0bae1c82bf3f40527245bdd6aa43249; and the genuine 228 field V of 5bd96335a5f3d9eea7ddbd19730767d62c62fc48. Write S(o) for the physical X-neighbors of an ordinary o, f(Cᵢ)=Fᵢ, and s for the signed field at p. Say local for adjacency to p. The local vertices of H are called physical anchors. Cᵢ are local and independent, and every Fᵢ has exactly two p-anchors (counting both physical and ordinary). C₄ has no F contact except F₄. Write uᵢ for the number of physical p-anchors at Fᵢ.

## The rare identification forces the p-anchors

Suppose R=b₃. The relevant triples and quadruples are
```
S(Cᵢ)={p,Uᵢ,R},    S(Fᵢ)={z,v,bᵢ}        (i=1,2),
S(C₃)={p,U₃,R₃},  S(F₃)={z,a₃,R},
S(C₄)={p,z,t,D},   S(F₄)={v,R,x,y}.
```
Here z,v,a₃ are s-positive. The two physical sites U₃,R₃ have opposite nonzero colors; U₃ is local and R₃ remote. The mixed Gram identity gives S(C₃)∩S(Fᵢ) nonempty for each i=1,2 because R belongs to S(Cᵢ)∩S(F₃). It cannot use z, which is in S(C₄) and all four C-footprints meet pairwise only in p except for the twin intersection. If it does not use v, U₃,R₃ must be b₁,b₂, impossible since those have the same nonzero color. Thus v is U₃ or R₃.

Neither C₁ nor C₂ can be adjacent to F₃: the edge F₃–R already has its unique common neighbor, the mate of R in S(F₃), whereas both Cᵢ see R. Nor is C₄ adjacent to F₃. Hence u₃≥1. The s-sum at C₃ gives s(U₃)+s(R₃)=1−u₃. If v=R₃ this forces u₃=1 and U₃=q (the only s-negative physical p-neighbor). C₃ is then an s-neutral common vertex of p,q seeing an s-positive v, forbidden. Thus v=U₃ is local; now u₃=1 and R₃ is s-negative. The positive z is remote: otherwise F₁,F₂ have the same two p-anchors z,v, yet any pair of p-neighbors other than a matched edge has at most one common neighbor other than p. Equivalently, the nonadjacent z,v would already have p,F₁,F₂ as three distinct common neighbors. The only local physical anchor at F₃ is therefore a₃; at F₄ it is v.

Each low Fᵢ sees v, so uᵢ≥1. If uᵢ=2, then s(Uᵢ)=1−uᵢ=−1 and the ordinary neutral Cᵢ is the mate of q in the matching on N(p), impossible for remote z by the cited two-spectrum theorem. Thus u₁=u₂=1 and b₁,b₂ are remote; U₁,U₂ are s-neutral. Also t is local because z is remote. In particular Uᵢ occurs neither in S(F₃) nor in S(F₄), and bᵢ occurs neither in S(C₃) nor in S(C₄): in S(C₃) the only remote candidate R₃ is negative, in S(C₄) the neutral t is local. The physical footpoints used here are all true vertices, not color counts.

## A signed-field sum freezes both sandwiches

Let d_J(a)=|N(a)∩J|. For {i,j}={1,2}, the actual signed field V=Δ_{bᵢ}+(3I−A)e_{Uⱼ} obeys, for every ordinary o,
```
Σ_{a∈S(o)} V(a)
 = 3 [Uⱼ∈S(o)] + 3 [bᵢ∈S(f(o))] − d_{S(o)}(Uⱼ) − d_{S(f(o))}(bᵢ).     (1)
```
Indeed evaluate the ordinary-footprint transfer Σ_{a∈S(o)}Δ_a=Σ_{a∈S(f(o))}(3I−A)e_a at bᵢ, then add Σ_{a∈S(o)}((3I−A)e_{Uⱼ})(a). The only positives of V are U₁,U₂,R; its only negatives in N(p) are C₁,C₂, so V(v)=V(a₃)=0 and V(R)=1. Every V value is at least −1.

Apply (1) to F₃. The left side V(z)+0+1 is nonnegative; the right side is minus the sum of two nonnegative integers. Thus neither bᵢ sees any of S(C₃), and in particular neither sees v. Both bᵢ are consequently adjacent to z, as each is paired to one of z,v in S(Fᵢ). Now apply (1) to F₄. The left side 0+1+V(x)+V(y) is at least −1. The right side is at most −1 already because bᵢ sees z∈S(C₄). It follows that d_{S(F₄)}(U₁)=d_{S(F₄)}(U₂)=0.

Finally write e(J,K)=Σ_{a∈J}d_K(a), counting all ordered incidences even when sets intersect. For i=1,2,
```
e(S(Cᵢ),S(F₄)) = 1+0+1 = 2;
e(S(Fᵢ),S(C₄)) ≥ 1+1+1 = 3.
```
The first sum uses the one local F₄ site v, the preceding vanishing, and R's unique mate in the internal perfect matching of S(F₄). The second counts z's unique mate in the internal matching of S(C₄), the edge v–p, and the edge bᵢ–z. These two counts are equal. Indeed summing Δ on S(Cᵢ)×S(C₄) in either order gives equality of the two corresponding sums of (3I−A) entries; the two Kronecker terms have the same multiplicity by mixed Gram (both intersections have size one). This is the desired contradiction.

The companion integer check verifies the short signed-sum and incidence contradiction over every possible unspecified V-phase. The graph-theoretic reduction and the transfer identity are proved above, not inferred by sampling.