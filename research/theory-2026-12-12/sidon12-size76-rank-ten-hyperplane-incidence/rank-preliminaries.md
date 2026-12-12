# Projected section ranks at a radical preserving the second weight bit

**Theorem.** Let S be a binary Sidon set of size 76 in dimension twelve, with at most 45 points on any affine hyperplane. Let g=∑S≠0 and H=g⊥. On H let k(v) be the number of ones on S and q(v)=k(v)/2 mod 2. Suppose the polar rank of q is ten and that q(a)=0 for the unique nonzero vector a of its polar radical. Translate each of the two sections a·x=0,1 into ker(a), then project along g onto X=ker(a)/⟨g⟩, keeping all multiplicities.

In both projected lists the binary matrix ∑xxᵀ has rank **at least two**, and in a section of size 32 its rank is **at least four**. The latter conclusion also holds in a section of size 36 or 40 whose point sum before projection is zero. The proof gives further restrictions on rank two below. These are necessary local constraints only. A separate argument handles q(a)=1.

The main device is to bound a weighted sum of two squared Walsh values on the support of one quadratic bit. The last section includes the signed-spectrum argument needed when that support is empty.

## 1. Setup

Being Sidon means all unordered pairs of distinct points have different sums. The polar form of q is the sum over S of products of the two evaluations, by counting the weight of their sum. Thus the point sum of each section is in the annihilator of H, namely {0,g}. The sizes of both sections are multiples of four by q(a)=0, and translating to ker(a) leaves their sums unchanged. Each projected list has point sum zero and its matrix is independent of the translations. Its diagonal is zero, so the matrix is alternating.

Write n,N for the section sizes in either order; they sum to 76 and each belongs to {32,36,40,44}. Write U,V for the corresponding unnormalized Walsh transforms on the dual of X and m,l for the projected counts of unordered pairs of distinct original points. In particular

    U²=n+2 m̂,          V²=N+2 l̂,         m(x)+l(x)≤2.

The bound follows because a projected sum has only two lifts into ker(a). Put e=m(0), f=l(0).

Both transforms are divisible by four by even size, zero projected sum and the fact that n,N are multiples of four. A character of X is represented by a coset in H/⟨a⟩; for a nonprincipal character its two lifts give the sum and difference of U,V up to signs, both of magnitude at most 14. Hence |U|+|V|≤12 at every nonprincipal character.

On this ten-dimensional frequency space set

    α=(−1)^(U/4),      β=(−1)^(V/4),      σ=(−1)^q.

Here q descends to the quotient because a is radical and q(a)=0. We have αβ=−σ since the ambient Walsh value divided by four has parity 19−k/2 and signs on U,V do not affect parity. Each exponent of α and β is quadratic: if b is the number of ones on a projected list of size N then V/4 mod 2 equals N/4+binom(b,2) mod 2, since b is even. Its polar matrix is the matrix in the theorem, by the same weight calculation.

Write p,b,κ for the means of α,β,σ respectively, and r for the polar rank associated with β. We use the elementary quadratic sign formula: on a binary space the normalized inverse Walsh transform J of β has 2ʳ nonzero entries of magnitude 2^(−r/2). Squaring the unnormalized transform and collecting differences leaves only differences in the radical, on which the exponent minus its value at zero is linear, proving the magnitude formula; Parseval gives the count. Thus

    |κ|=1/32,           |p|≤2^(−(10−r)/2),

the latter by subadditivity of matrix rank since αβ=−σ. Also J(0)=b, and ∑J=s where s=(−1)^(N/4).

## 2. A restricted energy inequality

At nonprincipal frequencies with β=−1 one has

    U²+V²/2 ≤ 48+24α.

Indeed when α=−1 both magnitudes are four. For α=+1 either |U|=8 and |V|=4 or U=0 and |V|≤12. Multiply by 1−β and average over all 1024 characters, correcting at zero if necessary. By αβ=−σ the result is

    (1−b)(n/2−10) + 2e+f
       ≤ ∑_x (2m(x)+l(x))J(x) + 24(p+κ) + d_N,

where d_N=(2n²+N²−144)/1024 if s=−1, and 0 otherwise. Indeed the left average before rearranging is (n+N/2)(1−b)+2e+f−∑(2m+l)J. At zero the excess, when present, uses α(0)=+1.

The total mass of positive entries of J is (2^(r/2)+s)/2. Since 0≤2m+l≤4, separating x=0 rewrites the necessary bound as

    (1−b)(n/2−10 + 2e+f)
       ≤ 2(2^(r/2)+s)−4 max(b,0)+24(p+κ)+d_N.                 (1)

Here are the constants:

| N | n/2−10 | s | d_N |
|---|---:|---:|---:|
| 32 | 12 | +1 | 0 |
| 36 | 10 | −1 | 17/4 |
| 40 | 8  | +1 | 0 |
| 44 | 6  | −1 | 15/4 |

For r=0 and b≤0, use 24(p+κ)≤3/2. The upper bounds on the right of (1) are 11/2,23/4,11/2,21/4, strictly less than the respective constants on the left. Thus r=0 would require b=1, i.e. β identically positive. This case is excluded in §3.

For r=2 the possibilities for b are 0,±1/2. For b≤0 we have 24(p+κ)≤9/4. For b=1/2 we have the stronger 24(p+κ)≤3/2. Indeed β is constant along the radical of its polar form because of nonzero bias. The negative locus is a single affine fiber over the two-dimensional quotient. The restriction of q to this codimension-two flat has polar rank at least six, since restricting to a hyperplane costs at most two in rank. Hence

    |p+κ|=|E σ(1−β)|≤2·(1/4)·(1/8)=1/16.

For N=32, b≤0 is impossible by 12>6+9/4, and b=1/2 by 6>6−2+3/2. For completeness, (1) also implies that in rank two:

* if N=36 then b=1/2, since 10>2+9/4+17/4;
* if N=40 or 44 then b≥0, since 12>6+9/4 and 9>2+9/4+15/4 respectively;
* if N=40 and b=0 then p=1/16, κ=1/32, and e=f=0. Indeed 24(p+κ)≥2 and p,κ are zero or signed powers of two with the stated bounds. The right side of (1) is then at most 8+1/4.

In fact the last case N=40, b=0 is impossible. We give the short extra argument since it uses information lost when averaging. Here β(0)=1. Write X₀ for the frequencies where U=0 and |V|=4. Inspecting the equality cases gives on the entire frequency space

    (1−β)(48+24α−U²−V²/2)=128·1_{X₀}.

The slack in (1), using p=1/16, κ=1/32 and e=f=0, is at most 1/4. Thus |X₀|≤2. On the other hand invert the displayed identity, and multiply the result by 8. At every physical point x this gives

    1̂_{X₀}(x) = 8 [−8(δ₀−J)+24(I+K)−R+J*R](x),

where I,K are the normalized inverses of α,σ, R=2m+l, and * is ordinary convolution. The coefficient −8 is 48−n−N/2. The rank of α is eight by its bias. Therefore 192 I is a multiple of 12 everywhere, 192 K is ±6 everywhere, and 8J is a multiple of four. Consequently every character sum of X₀ equals 2 modulo 4. This would require a set of exactly two elements with no vanishing character sum, which is impossible. Thus for both N=36 and N=40, rank two forces b=1/2.

There is a useful distinction between the two original sections in these middle sizes: if N=36 or 40 and its **original** (not just projected) point sum is zero, then its projected rank is at least four. Indeed, let W be the Walsh transform of this N-point section on its eleven-space. The sign γ=(−1)^(W/4) is quadratic there since the original point sum is zero, and |W|≤12 off the origin. Its restriction to the frequencies annihilating g is β. Let J₀ be its normalized inverse on the eleven-space. If β has rank two, it has bias 1/2 by what we just proved. Then J₀(0)+J₀(g)=1/2. The polar rank of γ is either two or four, since restriction costs at most two. Its inverse has entries of magnitude 1/2 or 1/4 on its support, respectively. In rank two, J₀(0) may be zero, but the identity below will exclude that. Otherwise J₀(0)≥1/4.

Write η for the indicator of the pair sums in this section. Checking the five absolute levels including the principal value gives

    W⁴=(112−48γ)W²−1152(1−γ)+2048 c_N δ₀,

with c_N=720 or 1200 for N=36 or 40. Invert at zero, using the Sidon fourth moment 3N²−2N and inverse of W² equal to Nδ₀+2η, to obtain

    (N−24)J₀(0)+2∑ηJ₀ = −9/2 or −4,

respectively. In rank two the negative entries of J₀ have total absolute mass (2−s)/2, where s=(−1)^(N/4), so the left side is at least s−2. In rank four the corresponding lower bound is (N−24)/4+s−4. Both bounds exceed the required value. This proves the distinction.

## 3. Excluding β identically positive

Suppose β=1 everywhere. Then N=32 or 40, and V takes only 0,±8 off the origin. Let h be the projected multiplicity function for this section. Cubing and inverting yields, for ordinary unnormalized convolution,

    h*h*h=64h+(N³−64N)/1024.

The last constant is 30 or 60. Ordered triples with repeated original entries contribute (3N−2)h(x) at a given x, so no multiplicity can reach two. Hence h is an indicator, and the numbers of unordered distinct triples projecting to x are respectively 5−5h(x) and 10−9h(x).

Now regard the original N points as a list in the eleven-space ker(a). Frequencies in the half annihilating g give V. On the other half, choose an affine-linear parametrization using one fixed such frequency plus the characters of X. The corresponding Walsh values V′ are the transform of a signed version of h. In particular |V′|≤14 by the two-lift argument. For averages over this half we have

    E V′²=N,    E V′⁴=2(3N²−2N)−64N−(N⁴−64N²)/1024.

The full fourth moment in the eleven-space is 3N²−2N by Sidon, and the subtracted quantity is the fourth moment of V by its levels. The displayed fourth moments are 3008 and 4480.

Let k′ count ones at frequencies of the original eleven-space for this section alone. The quadratic function binom(k′,2) mod 2 vanishes on the half annihilating g since V is divisible by eight and N is a multiple of eight. Its restriction to the other half is therefore affine-linear (factor out the coordinate cutting out the first half).

If the original section has sum zero, then V′ is divisible by four and γ=(−1)^(V′/4) is an affine sign by the preceding observation. For constant γ, the fourth moments would be 64N or 160N−2304 by the respective levels 0,±8 or ±4,±12; neither works. Otherwise E γ=0, and

    V′⁴=(112−48γ)V′²−1152(1−γ)

gives E γV′²=−12 or −24. But multiplying by an affine sign just selects, up to sign, a nonprincipal-shift autocorrelation of the signed projection. At most two unordered pairs have any given nonzero projected sum, so this magnitude is at most four.

If instead the original section has sum g, k′ is odd on this half. By the same affine restriction, multiplying V′ by a suitable affine sign makes it everywhere 2 modulo 8 (the residue of k′ modulo four is determined by binom(k′,2) mod 2). Call the resulting spectrum T. This operation translates the signed projection and possibly reverses its signs. Translate h correspondingly; the triple counts in this paragraph refer to the translated indicator. If z is the signed value at zero, then |z|=h(0). Let τ count the signed unordered triples of distinct projected points summing to zero, weighting each by the product of its three signs. Then

    E T=z,     E T³=(3N−2)z+6τ.

Since T takes only −14,−6,2,10,

    T⁴+8T³−136T²−608T+1680=0.

The second and fourth moments thus imply τ=−7−3z or −15−7z respectively. For each z=−1,0,1 the magnitude exceeds the available 5−5|z| or 10−9|z| triples. This excludes the remaining case, finishing the proof independently of which projected list was taken second.
