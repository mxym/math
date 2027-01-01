# Physical endpoint projection: a native coclique permits at most 19 Fano axes

Zhang, Yongxian

At station rank 38 on every palette, J≥1 implies F≤19. The [pin-cycle theorem](../2027-01-01-native-pins-twenty/) excludes 21, but its signed path laws and at-most-one-cycle proof apply to *any* selected family with full ternary native rank and at most two owners at each native pin. Both hypotheses already hold for at least 16 axes: before knowing ternary rank, a native pin has no red pair by the singleton-pair theorem and no set of four owners by the [red-pair-through-four theorem](../2027-01-01-fano-four-through-red/). Thus 16 axes mark at least ceil(32/3)=11 different C-points by singleton Hoffman endpoints. The [ternary theorem](../2027-01-01-native-c-ternary/) gives full rank, forbidding a same-pin blue; a same-pin triple would now be a strong triangle. All these arguments are hereditary.

Let E range over the signed Hoffman ends of selected Fanos. The centered vector 1_E−2·1/9 is a real −4 field; write p(E) for the unique pin on C. The Gram of the −4-point projections restricted to C is (27I+J)/63, with inverse (7/3)(I−J/49). Subtract the projection onto these 22 station directions. The residual Gram of the end vectors, multiplied by three, is
~~~
H(E,E')=3|E∩E'|−17−7[p(E)=p(E')].
~~~
Indeed the centered product is |E∩E'|−44/9, the values on C are e_p−2·1/9, and the subtracted term is 7[p=p']/3+7/9. Thus H is positive semidefinite on *all* the ends simultaneously. All its entries for one ordered pin component are fixed by the signed pair tables of the preceding theorem.

On any subpath of eight axes the two end axes of the subpath have only one compulsory strong contact *inside* the subpath. They are allowed two nonconsecutive strong contacts, while the interior axes may have at most one. path.cpp uses this weaker rule at both ends (equivalently it does not enforce the end cap); it does not mistakenly require spare degree at free ends. Calling the signed mod-three and mod-seven path enumeration as in the cited work now gives 333 open octuples. All 333 are excluded by exact positivity testing of H. The four closed octagon templates are also all excluded by H. Consequently every open component has at most seven edges and the only possible cycle lengths are five and six.

Suppose 20 axes were selected. There are four unused pin slots, so at most two open components containing edges, and there is at most one cycle. To reach 20 with these caps requires *exactly* a hexagon and two open seven-edge paths. Fix its unique oriented hexagon. Use its 12-end block H₀, which is positive definite. For an axis exterior to the cycle, both pins are distinct from every cycle pin, so the 12×2 cross block is X(E,E')=3|E∩E'|−17. Its own 2×2 block is H₁. The necessary inequality H₁−XᵀH₀⁻¹X≽0 is tested with integer arithmetic (the common denominator of H₀⁻¹ is 19656). It is important to try both admissible common-site orientations at every red contact. Among the 22,752 finite vector/transfer states this retains 3,704: there are 472 named feasible transfer diagrams, 470 distinct projected keys before lifting. If two shore patterns share a key, *either* is allowed, relaxing the second-stage test.

Take now just the middle five axes of one of the required seven-edge components. Each has two compulsory strong contacts, so its strong slots toward the hexagon number at most one. All nine five-edge necessary templates are regenerated. At each step try all filtered states with the previous terminal ternary hash equal to the next initial hash, test the proposed finite product against all earlier axes, and forbid use of an already saturated strong slot at a hexagon vertex. The path is open: no last-to-first hash equation is imposed. All nine full searches are empty. This excludes 20 axes and proves the claim.

~~~
python3 -IB verify.py ../2027-01-01-native-pins-twenty
~~~
The only upstream executable source imported is tables.py in the preceding proof. All positivity tests are exact, with zero pivots explicitly handled.

For the no-018 entrance, substituting J≥1 and F≤19 in the whole-stock price of the [two-native bound](../2027-01-01-two-native-fifteen/) gives 6508 T ≥ 13,929,579−6,954,955+748,548+29,806(54−19) = 8,766,382, hence T≥1,348.
