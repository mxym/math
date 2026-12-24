# The saturated independent r8 triangle must have exactly 20 inner edges

Zhang, Yongxian

Fix any actual independently shored r8 source triangle at parameter four, at any rank, in the setting of [the three-cube theorem](https://github.com/mxym/math/commit/e83c8e2fdb846f76200f41083ab9f6fddee1ed96). In the 24-site frame let M and L be the sets of 12 majority and 12 minority sites; let X be the common exterior on 14 sites. Set E=Σ eᵢ, with eᵢ the number of edges among the four majority sites in cube i. Each cube has two majorities of each intrinsic sign, so its four complementary minority sites induce the same number of internal edges (both counts equal 4 minus the number of matched labels present on both corresponding sides). The cross-cube cycles alternate. Thus e(M)=e(L)=E and e(M,L)=60−2E, as the full frame has 3·12+3·8=60 edges.

Summing the frame-to-X degree formulas from [the real extension theorem](https://github.com/mxym/math/commit/32d9a4ed24a653e3ce833320851c3f1904b67dfb) gives e(M,X)=36−2E and e(L,X)=24−2E. Indeed the internal sum of majority neighbor counts over L is 36−2E, every minority has two cross-majority neighbors, and each starts with demand one. Finally e(X)=12+E as in the triangle theorem (also by summing all three source 4-regular incidences).

The matrix 27I−9A+J is positive semidefinite: on the all-ones direction its eigenvalue is 27−9·14+99=0, and on the other two eigenspaces its eigenvalues are 27−9·3=0 and 27+9·4=63. Its Gram matrix on the three ordinary indicator vectors of M,L,X is therefore positive semidefinite. If E=10 this is
```
288  −216   24
−216  288  132
  24  132  178
```
The determinant is −93,312. So e(X)=22 and the entire eᵢ spectrum (3,3,4) are impossible independently of rank and of any 337 or other field. This lemma alone leaves e(X)=20,21.
## The next layer: exclude all 32 words with 21 inner edges

Use X₀ for the seven common sites with positive source sign and X₁ for the seven with negative sign. Thus a site of Xₛ may see only core sites of permanent sign negative for s=0, positive for s=1. Let Dₛ(i) be the known core-to-X demand if the signs permit it, and zero otherwise. There remain exactly 61 vertices O outside the frame and X. We set up exact nonnegative integer multiplicities using only real neighborhood rows; the final contradiction holds even if these multiplicities are relaxed to nonnegative reals.

A row from Xₛ is a 24-bit frame-neighbor set m of the outside-row form proved in [the cross-word extension](https://github.com/mxym/math/commit/32d9a4ed24a653e3ce833320851c3f1904b67dfb): at most one contact of either sign per cube, and the signed differences on the three cubes coincide. Thus there are 5,041 trial rows before forbidding any pair that has used its codegree on the frame. Every core neighbor must lie where Dₛ is positive. Let h=4−|m∩supp(u₁)|, restricting the support to the frame. This is its number of neighbors in the opposite X shore, the same in all three sources. In each source the consumed core degree is at most three: for a single-sign row there are at most three contacts, and in a balanced row each of the at most three cubes with an opposite pair must give it two sites with the same permanent sign, so only one is occupied in each source. Also enforce |m∩Ncore(i)|≤2−1_{i∈m}. An O-row is (m,p₀,p₁), with m a trial row and pₛ its contact counts on Xₛ. It has ≤14 total contacts, 0≤pₛ≤7, and p₀−p₁ cancels the signed sum of u₁ on m, since the source is zero at that outside point. For every core i the number

    |m∩Ncore(i)| + max(0,D₀(i)+p₀−7) + max(0,D₁(i)+p₁−7)

cannot exceed 2−1_{i∈m}: the two last terms count obligatory common contacts on seven-site shores. No calibration from a sample graph is used.

Here is the full system; sums over rows include multiplicity. Denote n=e(X), Nᶜ(i) the frame neighbors, and i∼j the actual frame adjacency. The variables are the frequencies of the allowed row types described above. There are seven rows of either X type and 61 O rows. For each core vertex i, the sum of 1_{i∈m} on O is 9−D₀(i)−D₁(i) (five known frame neighbors), and on Xₛ is Dₛ(i). On O, Σpₛ=98−n−ΣᵢDₛ(i). For each core pair i<j, the sum of 1_{i,j∈m} over all three sets of rows is 2−1_{i∼j}−|Nᶜ(i)∩Nᶜ(j)|. The following remaining identities count common neighbors between a core point and a shore, or between two shore points:

    Σ_O 1_{i∈m} pₛ + Σ_(X_{1−s}) 1_{i∈m} h
       = 14−Dₛ(i)−Σ_{j∈Nᶜ(i)} Dₛ(j).
    Σ_O binom(pₛ,2) + Σ_(X_{1−s}) binom(h,2)
       = 42−Σᵢ binom(Dₛ(i),2).
    Σ_O p₀ p₁ = 98−n.

For the last identity two sites from opposite X shores have no common neighbor in the frame or X, since the shore supports are bipartite and the two types of allowed core contacts are disjoint. For the previous one the seven vertices of a shore are independent, giving 2·binom(7,2)=42 available common-neighbor incidences.

The standard-library checker regenerates the 5,184→36 frame classification and all 48 saturated words, distributed 8/32/8 by n=20/21/22. Within a fixed matching frame it explicitly checks each extra vertex permutation used to identify its majority words, including preservation of the actual frame adjacencies. The 32 words with n=21 reduce to ten fixed-frame classes. For each, the accompanying integer vector y has nonnegative product with **every** trial column and strictly negative product with the exact prescribed right-hand side. No solver, floating-point comparison or certificate search enters verification. Run `python3 -I verify.py`.

Combining the two obstructions, every actual saturated triangle must have **e(X)=20 and sorted (e₁,e₂,e₃)=(2,3,3)**, leaving eight words in four frame/word classes. In particular, in the [actual 028 receipt inventory](https://github.com/mxym/math/commit/e83c8e2fdb846f76200f41083ab9f6fddee1ed96), each such triangle has two marks charged to the one-link isolated-edge pairs and a third charged to zero-link pairs (with the existing two-to-two inverse convention). Hence 2T₄≤ΣI₁, T₄≤ΣI₀, and 3T₄≤Σ(I₀+I₁). Do not add any other receipt use of the same W without the corresponding shared-inventory subtraction. These conditions do not yet prove T₄=0.
