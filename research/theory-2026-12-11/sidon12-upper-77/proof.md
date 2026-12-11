# No 78-point binary Sidon set in F₂¹²

Let s₂(12) be the largest size of a subset of F₂¹² with all unordered distinct-pair sums different. The author proof gives s₂(12)≤77, using old published geometric inputs and three separate finite searches. It does not determine the maximum, exclude size77, or claim a full ordinary rank-10 H46 enumeration.

## Fixed external and computational inputs

1. Old proof: a binary Sidon set of size at least 65 in F₂¹² has no affine eleven-section larger than 46. This is the eleven-dimensional 48/47 stability and mate theorem at commit 7b88fc83fc56b211f7f6a0e55f8955fffdd621ee, [stable proof](https://github.com/mxym/math/blob/7b88fc83fc56b211f7f6a0e55f8955fffdd621ee/research/theory-2026-11-20/binary-sidon-eleven/exact48/stability47/README.md). The independent earlier upper79 proof uses the local absence of 46 binary Sidon points in F₂¹¹ with largest affine ten-section 29; this is a standalone scoped lemma, not merely an ambient-80 assertion. For provenance consult [upper 79 package](https://github.com/mxym/math/tree/1b0d053b4eca9c8c0fe364673cbaa7df06a2d574/research/theory-2026-11-20/binary-sidon-twelve/upper79), and its downloaded archive. Also use the standard nonexistence of a binary [29,11,≥10] code (D. B. Jaffe, Optimal binary linear codes of length ≤30, DOI 10.1016/S0012-365X(99)00135-1); a binary [28,11,≥9] would give one by parity extension. The exact small binary Sidon bound s₂(7)=12 follows from [Czerwinski–Pott](https://doi.org/10.3934/amc.2023054).
2. Pinned complete affine nine-dimensional source census: d9.txt in [exact48 archive](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/Sidon11_exact48_v1.zip), commit 8022fae01a2c79356c0cb3c9123a778bac0fb986, Git blob ca20bb5717a3a397b810db43ea18dd3e42ff201f. It has exactly 127 22-point and 738 21-point classes, by the [labeled incidence-mass proof](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/README.md#2-certified-source-classes).
3. Finite local certificates, kept distinct:
   - **Q22:** No actual H46 with cap10≤30 contains a real C22. The complete cases are 3 local A18, 41 local A17, 83 ordinary; own cap9≤22 follows locally. See [the separate Q22 package](q22/README.md) and its terminal index. No dependency on K9 or K8.
   - **T20:** No actual H46 of max10=30 has any actual A30 whose own max9 is 20. A30 always has a half with at least20 points by the same Jaffe obstruction: a true A30 spans its ten-space since cap9≤21; if its max9 were≤19 then affine evaluation gives a binary [30,11,≥11] code which punctures to the forbidden [29,11,≥10]. If preferred, an A30 with smaller affine span already has a 30-point nine-section and cannot be in the max≤19 case. The fixed 475 A30 charts cover that max20 case. Test all three physical splits (8+8),(9+7),(10+6) of its opposite 16-bank under real pair-difference and Walsh restrictions. See [T20](t20.md), the separate K8/K9 and isolated K10 executables and their terminal ledgers. Its local scope is crucial; no assumption that the chosen A30 maximizes peak width outside its own H46.
   - **K9:** Given an actual H46 with cap9≤21 and cap10≤30, no 21+9+9+7 four-bank configuration. See [K9](k9.md), its full 738-source partition, and replay instructions. No dependence on K8.
   - **K8-low:** In the same local H46 bounds, no 21+9+8+8 configuration with real rank≤9 of the peak-normal span of its A30=C21+R9. Rank10 ordinary cases are not a dependency. The fixed end-to-end enumerator builds every normalized R9 and Q8, rank-selects only R9, tests all Q8, intersects the physical fourth-bank hole, and checks distinct pair differences and the full signed Walsh cap. See [K8](k8.md) and the complete two-part conditional index. Technical receipt recaptures are named separately from the proved source partition.

## 1. Geometric setup

Suppose S is Sidon of size 78. For W(u)=Σ_{x∈S}(−1)^{u·x}, off-principal T₂=313404 and T₄=37106160 by orthogonality and the all-equal and double-pair pattern of a zero-XOR four-tuple. If max eleven-section were ≤44, all off-principal |W|≤10 and T₄≤100T₂, contrary to 5,765,760 positive difference. Let m be the true maximum eleven-section, so m∈{45,46}. A 10-section of size a has three other parallel companions, each ≤m−a because their pairings with the fixed section are real eleven-sections. Hence 78≤3m−2a, forcing cap10≤28 for m45 and ≤30 for m46.

For m45, an actual H45 spans its eleven-space (a smaller affine span would violate cap10≤28), so affine evaluation gives a length45 dimension12 code with d≥17. If necessary zero out a nonzero coordinate of a minimum word throughout the code, preserving length and dimension and lowering its exact distance one per operation, until exact d=17. Puncturing out its minimum-word support gives length28 dimension11 and min distance≥9: the kernel on that support is precisely {0,c}, and each other coset can be chosen with support at most floor(17/2) in those discarded coordinates. This contradicts the old residual input. Thus m=46. If any actual H46 had internal max10≤28, use the same argument with length46 and exact d=18, yielding the identical forbidden residual code. Max29 is excluded by the old local theorem. Therefore every actual H46 has a real A30.

Every true nine-section has size ≤22 because its seven parallel companions are individually at most 30−t, giving 78≤210−6t. A true C22 would have all seven widths8, and any genuine two-plane in the three-dimensional quotient yields a real H46=C22+8+8+8 with cap10≤30. Q22 contradicts that. Now global cap9≤21; T20 implies every actual A30 in every actual H46 contains a true C21.

## 2. Fano geometry: all actual C21s have a unique size-9 companion

Let C be any true C21; in Q=F₂³ with C at label0, exterior bank sizes n(x)≤9 sum57. Deficits d(x)=9−n(x) sum6. The seven lines each have Σd≥2 because their four-bank eleven-sections have size≤46. Write e(u)=Σ_{x≠0,u·x=0}d(x)−2 over nonzero dual u. Then Σe=4 and the exact Fano incidence inverse is Σ_{u⊥x,u≠0}e(u)=2d(x). Thus the multiset of four nonzero dual normals repeated by e has XOR zero (every evaluation has even parity). It is four equal, two equal pairs, or four distinct in one affine plane not through zero.

The corresponding actual width multisets are 9⁴7³, 9²8⁴7, or 9·8⁶. In the first case the width9 labels are the affine complement of a plane; the sum of any distinct two is a width7 label. In the second there are two width9 labels with both chosen independent dual values 1; their sum is the unique width7 label. Each gives a physical H46 of forbidden width pattern 21+9+9+7 and violates K9. Thus always the third pattern. The two odd-sized actual banks in Q are C and the unique exterior9; their labels show the projection of g=XOR(S) into Q is nonzero. In particular g≠0. No g=0 polar theorem is needed below.

## 3. Nonzero-g restricted polar rank is at least six

Let E=g⊥ (in frequency space), η=1_{Δ(S)}(g), k(u)=#{x:u·x=1}, q(u)=binom(k(u),2) mod2. The polar of q on E is the restriction of the alternating pairing vᵀMu with M=Σ xxᵀ, since k(v) is even for v∈E. Choose u₀ with u₀·g=1 and put J(u)=W(u₀+u)² on E. Identify the dual of E with V/⟨g⟩, choosing a representative x̃ with u₀·x̃=0. Squaring W and using that its two-point XOR distribution is 78 at zero and twice the indicator Δ elsewhere gives the normalized Fourier coefficients
```
Jhat(0)=N=78−2η,
Jhat(x)=2(1_Δ(x̃)−1_Δ(x̃+g)) for x≠0.
```
In particular every nonprincipal |Jhat|≤2.

Suppose rank of q's polar on E is 2s. The Boolean affine quadratic Q(u)=q(u₀+u) has this rank as well. Set A=1_{Q=1} of average δ. Because k is odd on this coset and |W|≤14, for Q=0 the possible J values are 16,144; for Q=1 they are 0,64. The normalized Walsh transform of (−1)^Q has support one affine coset of the annihilator of its radical, with size 4^s and magnitude 2^(−s): on squaring the coefficient the inner sum cancels off the radical and is a character sum on the radical. Therefore for s≥1, δ≥(1−2^(−s))/2 and |Ahat|≤2^(−s−1) at at most 4^s nonprincipal places. Parseval and J≤64 on A imply (N−64)δ≤2^s. This is false for s=1 (left≥3) and s=2 (left≥4.5). If s=0 with Q nonconstant, it is affine and the same bound gives left≥6>1; if Q≡1, E[J]=N>64 contradicts the palette.

Only rank zero and Q≡0 remain. Then q|E is linear and can be made zero by a physical translation: for even k, flipping the frequency's sign, k↦78−k, toggles k/2 mod2, giving an arbitrary translating linear functional. On the odd coset that flip preserves odd k modulo4, so Q≡0 stays true.

Let T be the number of distinct physical 4-sets summing to g. The odd-coset mean of W⁴ is 18096−(920η+24T): the signed repeated-term count is [12(78−2)+8]η. By the Q≡0 palette there, W⁴=160W²−2304; averaging gives T=330−25η. On the even E normalized above, the nonprincipal palette is −10,−2,6,14. Put h=|S∩{0,g}| and their multiplicities a,b,c,d. Their moments of degree 0,1,2,4 are respectively
```
2047,
2048h−78,
2048(78+2η)−78²,
2048(18096+920η+24T)−78⁴.
```
Solving this nonsingular four-by-four system gives
(a,b,c,d)=(1500−30η−80h−2T, −1944+122η−80h+6T, 2980−154η+144h−6T, −489+62η+16h+2T).
One can check by substitution; nonsingularity follows from Vandermonde times the nonzero sum 8 of the palette.
The function r(u)=(W(u)−6)/8 mod2 on E is 1+k/4 mod2. Integer XOR expansion gives term of degree j coefficient divisible by 2^(j−1); every coefficient is divisible by 4 since every k is, by Boolean-cube Möbius inversion. Terms at least fourth vanish after division and reduction. Thus r is cubic on an 11-dimensional space. It is 1 at precisely the −2 and14 nonprincipal slots and at the principal slot. Its weight b+d+1=208−16η−64h is positive and at most208, contradicting the elementary minimum cubic weight 2^(11−3)=256. The elementary bound uses induction in the last coordinate: if restrictions coincide, weight doubles; if not, their nonzero degree-decreased difference has weight at most the sum. Hence the restricted rank is at least six.

## 4. There is a genuine H46 with h=XOR(H46) outside span(g)

Every 46-normal lies in E, since both opposite widths are even. The XOR in its physical side1 is Mu and that in side0 is g+Mu. Thus a given H46's XOR lies in span(g) precisely when u is radical for B_q on E.

There are at most 25 such radical 46-normals. The radical has dimension at most 5 by §3 and, if smaller, has at most 7 nonzero vectors by parity of alternating rank. At dimension5 translate to kill linear q on the radical. The change of M on E is only in the g-line, and the XOR of an even physical 46-side is unaffected. As above, off-principal radical W-values are −10,−2,6,14. If m of them are 14, orthogonality gives
```
32 |S ∩ ann(rad)| = Σ_{u∈rad} W(u) ≥ 78+14m−10(31−m).
```
The physical annihilator is a genuine seven-space and can contain at most12 Sidon points, giving m≤25.

There are at least 31 actual 46-normals in E. On E off principal the possible squares are 4,36,100,196. The test polynomial Φ=(W²−4)(W²−100) is nonpositive except at 196, where Φ=18432. Thus their number is at least ceil((T₄−104T₂+400·2047)/18432) from actual even moments
```
T₂=2048(78+2η)−78²,
T₄=2048(18096+920η+24T)−78⁴.
```
Here without any rank-zero assumption T≥319 when η=0: 3003 pairs project to 2047 nonzero directions mod g, each with capacity two, so at least956 are doubled. Each doubled pair consists of disjoint actual pairs, since no g-pair is possible, and each distinct 4-set sum g gives exactly three doubled directions. For η=1, the unique g-pair uses both lifts of each of the 76 other point directions from its projected label. Among the 2850 pairs of the other points the remaining 1971 directions then force at least879 doubled directions and T≥293. Plugging in gives respectively 31 or 41. Therefore at least six real H46s have h outside {0,g}. No g=0 argument has been used.

## 5. Low-rank transfer to a fully enumerated local target

Choose one actual H46 as above, and any actual A30 within it per §1. Set d=h+g≠0. For every true C21 in this H46, §2 shows exterior widths 9·8⁶ in its actual global quotient. The three companion banks in this particular H46 must be 9+8+8 (otherwise its width is45); its real quotient includes the unique width9. Thus XOR(H46) and XOR(S) have the same projection to the quotient modulo the direction of that C21: there are precisely the same odd banks. Their difference d lies in every such direction. Apply this to all maximum-21 halves of A30; its own direction contains d, and every actual peak normal in its ten-dimensional dual annihilates this nonzero d. Their rank is at most9. The chosen H46 admits C21+9+8+8 in a true affine chart and now satisfies all K8-low guards. The completed rank≤9 catalogue rejects it. Contradiction to S78.

Any larger Sidon set would have a 78-subset. Therefore the resulting theorem is s₂(12)≤77. The known lower bound 66 is unchanged.