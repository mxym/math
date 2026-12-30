# Six positives are impossible on the ten-position four-direction sum

Zhang, Yongxian

In the rank-38 L+226 palette take four genuine one-cap 226 fields, one for each direction on the same physical square C. Let W be their sum minus (3I−A)1_C. If exactly ten positions of W are odd, at most **five** are positive. This closes the last six-positive case, a four-cycle together with six isolated vertices on the ten odd positions. It does not exclude the ten-position layer itself, or a less restricted palette.

The [ten-word census](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa), [pole exclusion](https://github.com/mxym/math/commit/1ec81cf485f405b8dbadeba92667db04a73e8db7), and [seven-positive bound](https://github.com/mxym/math/commit/c4f0390e69d8af06819f1444c7743143416b702b) leave signs +1,−1 on O and 0,−2 elsewhere. With six positives the twelve-edge case is already impossible by the leaf count in the census; the eight-edge and edgeless cases were excluded [here](https://github.com/mxym/math/commit/f60e11d0fbf56fba0a1b35a535d6fb553f85ba54) and [here](https://github.com/mxym/math/commit/99aefce32750f86429064dda62e57a032ccd1dd3). We now take e(O)=4. Write P={W=1}, I={W=−2}, and τ(x)=|N(x)∩O|/2. The 99 counts at τ=0,1,2 are 33,62,4. In I there are 23 vertices including four blind triangle leaves. We do **not** require the four-hits all to belong to I.

## Whole projected domain

The seven-positive proof specifies the four corner and four leaf coordinates, and the necessary wing/far mask and overlap counts. Run that same role enumeration at six positives with all 0,2,4 corner contacts. Up to dihedral relabeling there are 430 profiles (possible duplicates in a residual stabilizer do not matter). In each take the 18 sites O, the four corners and the four leaves, and the baseline adjacency G0 with the four unknown edges inside O suppressed. In particular G0 is **not** substituted for the actual graph when exact codegree is required.

Use the projected pair-choice equations from the eight-edge proof, now with four selected two-neighbor choices total and at most one choice at every odd vertex of either sign. In a real cycle precisely four vertices select their actual full two-neighbor sets, mutually symmetric. All other sites select none. Thus this relaxation covers every placement and orientation of the square on O. The 81 other sites have exact role populations; their options list their entire 18-site neighbor mask V, ordinary wing/far location and negative bits. Use the same degree, negative-neighbor, τ-neighbor, codegree, and center constraints as in that proof. A positive I-degree on a wing requires its actual positive mate; far I only links to complementary-mask far I. The at-most-three degree-two centers have disjoint missed pairs in P. The initial role upper bounds and population constraints do not identify equal options with distinct actual stations.

## Conditional external station

For any unexcluded option j, suppose one actual external station has it. Its candidate exterior neighbors have 25-component vectors

    F(k) = (1, [W(k)=−2], τ(k), four mother-negative bits, 18 adjacency bits to named sites).

Write V for j's named neighbor set, r=14−|V| for its number of exterior neighbors, and m_i(j) for its negative bit in mother i. No exterior site is positive for any mother. The sum of F over the r exterior neighbors has these necessary coordinates:

* Valency r. The I-count is 4+2W(j)+|V∩P|−τ(j) minus the number of named I neighbors (the incident leaves). This is AW=−4W−8.
* Total τ is 10−τ(j) minus the sum of actual τ on V. This is A²1_O=12 1_O−A1_O+20. When computed from G0, τ at odd vertices is zero; the actual cycle adds one at its four vertices. Therefore the G0 upper value may drop by at most min(4,|V∩O|), never below zero.
* The negative-neighbor count for each mother i is 4(1−m_i(j)) plus the number of its named positive neighbors minus the number of its named negative neighbors. This follows from A b_i=−4b_i−4 and b_i(j)=−m_i(j).
* For any named vertex v the common neighbors of j and v lying outside the named set number exactly 2−[v in V]−|V∩N(v)∩named|. The G0 quantity is exact at corners and leaves. At v in O it is an upper bound and can fall by at most min(2,|V∩(O minus v)|), clipped at zero.

Call these lower and upper vectors l_j,u_j. Each component is nonnegative. In a conditional argument decrement j's remaining population bound by one since the source station cannot be its own exterior neighbor. For every candidate k, having more than two common named neighbors makes even coexistence with j impossible. Having more than one forbids adjacency. An adjacent pair may not connect a negative isolated in a mother's negative shore to another negative in that mother. For each remaining candidate adjacency j ∼ k one must have, coordinatewise,

    F(k) ≤ u_j,    Fmax − F(k) ≤ r Fmax − l_j,

and the reverse bounds at k, where Fmax=(1,1,2,1,...,1). Indeed each of the r−1 other neighbors offers at most Fmax. An actual role has its initial known count minus the source if in that role: this is its required number among all coexisting stations and an upper bound among adjacent ones.

If any role has insufficient coexisting supply, or any component has insufficient eligible-neighbor supply, the station j cannot occur. Otherwise a signed integer price checks impossibility even for fractional counts of eligible stations in [0,h_k−[j=k]], with the displayed intervals and role caps. A verified exclusion sets h_j=0 for the entire profile; later tests use that proved elimination, never an unverified tentative assignment. After the conditional tests the original aggregate equations are priced with these narrowed caps. All contradictions use the strict box inequality b·y > Σ h_k max(0,(Aᵀy)_k), with nonpositive weights for upper inequalities. For a normalized interval price the left side uses l for positive weights, u for negative. Generation used numerical searches only to suggest signed prices. Replay uses integer arithmetic exclusively; it does not use a solver's status.

## Independent replay

Place the listed files together in an empty directory, with Python 3 and a C++17 compiler, and leave assertions enabled:

    python3 -IB parents.py > parents.rows
    python3 -IB unpack.py > prices.txt
    c++ -O2 -std=c++17 replay.cpp -o replay
    ./replay prices.txt < parents.rows

The numbered ASCII pieces contain one deterministic gzip stream. The decoder verifies the uncompressed SHA-256 before use. The checker constructs every projection anew, consumes every certificate record and demands a strict gap at every signed price.

Cold replay: PASS 430 four-edge domains, 423 primary, 0 direct, 7 extended, 340 primary prices; 5354 conditional prices + 11370 direct deletions; 1328295 aggregate columns; 60935603 candidate partners examined, min strict gap 1.
