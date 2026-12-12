# An XOR-zero 31-point binary Sidon set with ten-cap at most 22 has positive polar rank

Author: Zhang, Yongxian.

Let B be a Sidon subset of F₂¹¹ of size 31 and XOR zero. Suppose every affine ten-dimensional section has width at most22. Write W(u)=Σ_{b∈B}(−1)^{u⋅b}, k(u)=(31−W(u))/2, and q(u)=binom(k(u),2) mod2. Since k is even, W≡3 mod4 and q=k/2 mod2; the nonprincipal bound is |W|≤13. We prove that the polar rank of q cannot be zero. The theorem concerns a true local 31-set. Its application to size76 is limited to the specifically aligned common rank-zero case.

## If q is identically zero

Then the nonprincipal Walsh values are −9,−1,7. The exact principal correction for p(W)=(W+9)(W+1)(W−7)=W³+3W²−61W−63 is p(31)=30720. On the whole frequency space, unnormalized moment averages of W,W²,W³ are respectively f(0),31,91f(0)+6τ(0), where f indicates true membership and τ counts unordered distinct triples of B with the specified target. These follow directly from orthogonality and the 3·31−2 repeated-term coefficient. Therefore 30720/2048=15 must equal 30+30f(0)+6τ(0)≥30, contradiction.

## If q is a nonzero linear functional

Write q(u)=u⋅α with α≠0, let H=α^⊥, and project to V=F₂¹¹/⟨α⟩, of size1024. For a physical function a let a⁺([x])=a(x)+a(x+α). For the actual pair-sum indicator η (η(0)=0) and the actual distinct-triple function τ, the same cubic identity holds on H with just its principal source. Inversion on V yields the exact pointwise equation
```
5 f⁺(x)+τ⁺(x)+η⁺(x)=5(1−δ₀(x)).
```
Indeed the full inverse of p(W) on the physical tape is 30f+6τ+6η+30δ₀, and the true principal source on H inverts to the constant 30720/1024=30. At quotient 0 all three genuine counts on the left are nonnegative. Thus no 0 or α belongs to B, neither is a triple target, and α is not a pair sum. Distinct B points therefore project to distinct points in V. Let C=B̄∪{0} in V. The nonprincipal Walsh values of C are exactly confined to −8,0,8 because B̄ has the true H-spectrum −9,−1,7 and 0 is added. The second moment gives 496 nonzero off-principal values, so the normalized fourth moment is (32⁴+496·8⁴)/1024=3008=3·32²−2·32. Since C is a genuine set of size 32, the difference from this baseline is 24 times the number of zero-XOR four-subsets of C; hence C is Sidon.

Now use the odd coset, choosing a frequency u₀ with u₀⋅α=1. It is the Walsh transform on V of the actual signed indicator h of B̄, giving each uniquely lifted physical point b the sign (−1)^{u₀⋅b}. The function h has no support at0. Because C is Sidon and contains0, there are no distinct B̄ triples summing to0 and no distinct B̄ quadruples summing to0. Thus the averaged first, second and third moments of the signed Walsh are 0,31,0. The averaged fourth moment is exactly 3·31²−2·31=2821: every zero ordered four-tuple in B̄ is equality-paired, so its weight-sign product is +1. There is no hidden use of sign averages or histogram realizability.

On the odd coset q=1, its only legal Walsh values are −13,−5,3,11. Their root polynomial is
```
(w+13)(w+5)(w−3)(w−11) = w⁴+4w³−154w²−316w+2145.
```
It vanishes on every odd frequency, but averaging with the four actual signed moments gives 2821−154·31+2145=192>0, a contradiction.

This proves the local theorem without any catalogue or numerical solver.

## Scoped application to a hypothetical size-76 set

For a 76-set of max11=45 with nonzero XOR g and q|g^⊥=0, choose the actual canonical translate making its full q zero. Translation preserves q on even frequencies and adds the translation functional on odd frequencies; on the odd coset q was affine-linear, so the translate exists. Then M=gg^T. Every true H45 has odd normal u and W(u)=−14 in the canonical chart, hence the large bank is the u=1 side. Using the actual g (u⋅g=1) as common transverse coordinate identifies that bank with A45+g and the other with B31. Their common-coordinate XORs are zero (the bit-one XOR is M u=g), and their intrinsic quadratics on the common eleven-space agree because the total even-side count is the sum of the two actual even bank counts. At nonprincipal common frequencies, the two lifts give |W_A|+|W_B|≤14. Both side sizes are odd, so |W_A|≥1, hence |W_B|≤13 and B has ten-cap at most22. The theorem above therefore excludes the **common local rank-zero** aligned branch. It neither excludes a positive common local rank nor proves the global upper bound 75. The two true quotient A32 atlas types explored separately are not needed as an input for this contradiction.
