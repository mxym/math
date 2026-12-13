# Nonzero common sum in W: an odd-frequency constraint

Use the same 18,6,6,6 split and residual eight-space E as in the common-sum proof. Suppose their common sum T belongs to W and is nonzero. Write P for the 18-set in E and B_i for the three six-sets after translating each cell into E. Put D=E/⟨T⟩ and denote projected sets by bars. They are ordinary sets separately since the still coarser projection by W is injective on each. Each projected set has sum zero.

Each six-set downstairs is an affine four-dimensional cap: translate one point to zero and its other five have sum zero with no proper nonempty dependency. Upstairs it spans dimension five since it has the additional direction T, the sum of its six points. Fix a splitting E=D⊕⟨T⟩. The affine frequency space on which the constraint acts is

    {θ∈E* : θ(T)=1} = { (z,1) : z∈D* },

of dimension seven. All four extensions to X of every such θ are nonprincipal on W, so the 36-point transform at each extension is in {0,±8}, by F §3. Write v_0(θ),…,v_3(θ) for the four separate transforms in E. Use cell translations from a linear splitting of the two label coordinates in X so that the four extension values are exactly the four two-bit Walsh sums of the v_i. Arbitrary translations would only change individual signs in the following magnitude tests.

Each v_i is a multiple of four: its cell size is 2 modulo four and its evaluation weight has parity θ(T)=1. All magnitudes are at most eight by four-term inversion. Put b_i=v_i/4 modulo two. The sum of the four v_i is a multiple of eight, hence

    b_0=b_1+b_2+b_3,  over the binary field.                        (1)

On small cells this is the indicator of magnitude four, and likewise on the large cell because its other possible magnitudes here are zero and eight. If |v_0|=8 then the four Walsh sums have squares adding to at most 256. By Parseval they add to 4∑ v_i², already 256 from the first cell, so all three small transforms vanish. Thus every small support avoids **all** these sites, separately.

For i>0 translate the small cell to include zero and take its other five points downstairs to be u₁,…,u₄ and u₁+⋯+u₄ with the first four independent. On the odd-frequency slice the evaluation bits on the first four points are x_j=z(u_j)+δ_j for their lift bits δ_j. The last bit is 1+x₁+⋯+x₄ because the lift bits sum to one. The number of ones over the six points is therefore one, three or five and b_i=1 precisely at

    (x₁,x₂,x₃,x₄) ∈ {0000,1000,0100,0010,0001,1111}.

Its indicator is 1+∑_{j<k}x_j x_k, of polar rank four (identity plus all ones). Thus on the seven-space each small support has 6·8=48 points and a three-dimensional radical. On the nondegenerate four-space the displayed homogeneous quadratic part has six zeros and is elliptic (Arf invariant one); the support is this zero locus in affine coordinates, not its ten-point complement. A different splitting shifts the frequency coordinates in common and preserves all the conditions. Equivalently all possible such supports are the inverse images of all affine six-caps over all rank-four quotients of D*.

For comparison, the T-even slice is the dual of D. On nonprincipal frequencies there the unsigned 18-set has magnitudes at most twelve, by the four-term inversion and the original F bound. Since its sum is zero the magnitudes are 2,6 or 10. This ensures full affine rank seven, but not minimum distance six: the affine evaluation code has dimension eight, and minimum weight four if any magnitude ten occurs. No appeal to [18,9,6] uniqueness is used on this slice.
