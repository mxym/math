# Whole-rank-38 two small-shelf prices with the real mixed-angle inventory

Zhang, Yongxian

Let L20 and L24 count actual unoriented neutral field axes of squared norms 20 and 24. Write B for the physical positive-charge 337 population, T for the **unoriented signed-unit** 026 stock, and g for the positive-charge, cost-21 population. For each actual unoriented 016 axis let n be its number of decompositions as a pair of true 018 fields and put η=Σ(n−17)_+. These are real inventories, not lattice extensions counted several times. No assumption on the presence or absence of 016, 018, 026 or 337 is used in the following two necessary inequalities, throughout rank 38:
```
L20 + c20,B B + c20,T T + c20,g g + c20,η η ≥ b20,
L24 + c24,B B + c24,T T + c24,g g + c24,η η ≥ b24.
```
For the exact rational constants, in the order (b;c_B,c_T,c_g,c_η):
```
20:
1715293204905451587536301076251990400956/8023415580357261385125658771535350849;
19298422224138898379256509671327728093/208608805089288796013267128059919122074,
84236439254451670403693432828375838621/208608805089288796013267128059919122074,
63510846346383693634273226957398466618/104304402544644398006633564029959561037,
8521531716975024254051377076535056444/104304402544644398006633564029959561037.
24:
19635002426451790379307600/2719714237343496793074323;
4199717895546830293800/2719714237343496793074323,
18477533540924753041800/2719714237343496793074323,
27544420446085974727200/2719714237343496793074323,
129681230082620042400/247246748849408799370393.
```
The bounds on the right are respectively 213.78591046… and 7.21950937…. In particular **if the raw 026 and the true 337 stocks are empty, L20≥214 and L24≥8** (at least 428 and 16 directed fields). This does not exclude that face. If only true 026 is absent, g does not disappear.

**Integer dual and scope restoration.** The original 138 coordinates are lifted by actual unoriented pair and four-corner populations. For 018/018, 016/016, and mixed 016/018 pairs, a_j,b_j,x_j count absolute inner product j, and the 13 genuine box types count their complete four sources, with 028 sectors kept distinct. Additional coordinates count genuine mixed double-split incidences of type (s,t,d) as defined in [the oblique correspondence](https://github.com/mxym/math/commit/60f63fcfe4d78ffb77537cc515eec24c4d1a09c0); in particular there is no four-cycle fake opposite field. On the real side, the [mixed angle 10 exclusion](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7) yields one shared small-shelf budget: the price here uses the [joint S32 inequality and C32+C34≤E10](https://github.com/mxym/math/commit/a7d3eb1f179a7f067168a126315fab877831d3c7), not three independent copies of the same low shelf. The global two-axis uniqueness, real-frame projections for 020/022/024, signed harmonic rows, high shelf costs, and 016 angular Sidon accounting use [the preceding full-domain row library](https://github.com/mxym/math/commit/073c539bb4bb487b71953fda02625f37da392ac0), [the four- and six-degree anchor computation](https://github.com/mxym/math/commit/11bb7de3d4428b8e0dd9bb986a13421910fbeec9), [the support frames](https://github.com/mxym/math/commit/98a0c2bafa25911257c2539a15fe5985ec2df7d8), and [the calibrated high inventories](https://github.com/mxym/math/commit/cb98492cd03feb19876df0468fcc3e21e60050b2).

For q=20 one column-price row uses L20≤213, in the form W_(20,20,32)≤212 L20/2: two actual, distinct 020 axes determine at most one box. If L20≥214 the asserted inequality is automatic since every other coefficient is positive. For q=24 no restriction on either stock is needed.

The two original dual decompositions consist of 83 nonnegative rows and 55 identities, or 87 and 40 respectively, including two book-keeping *forms* (L26=the raw unoriented stock, B) that are nonzero in general and are not to be silently discarded. Every other priced identity is an original unrestricted colored identity; no absent-shell zero for any angle/box is used. The only two positive rows needing restoration from an absence hypothesis are
```
17 D − E10,    16 E10 − 2 Σ_(boxes) mult_16 W ,
```
where D is the unoriented 016 count. Restore them respectively by +η and +19η. Indeed each n≤19, Σn=E10, and the second expression is Σ n(17−n); each excess is at most nineteen times its contribution to η. By the [two-026 inverse of repeated e12 incidences](https://github.com/mxym/math/commit/f70f880a22f45a7e1e0092536b3f45bb6a384ea1), or simply by the absolute per-axis cap, η≤min(2D,3A_(26,16)), where A_(26,16) counts actual unordered raw norm-26 pairs of absolute inner product 16, including nonunit axes; these are not four-source W boxes. In particular η=0 if the entire raw 026 shell is empty. No such conclusion follows merely from absence of its signed-unit part.

The third useful row is 302L26−E5. For any actual 026 direction, put w=(x−y)/2 for each 018 split. On q-perpendicular dimension 43, w²=23/2 gives price 529/172 by the trace inequality. Nonred split pairs have |w·w′|≤3/2, and |w·w′|=7/2 consumes an actual angle-10 neighbor of an endpoint, with at most 12 neighbors; the standard quadratic count gives at most 302 splits. On the nonunit directions use the [actual 121 inverse, with 55/51 split caps](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2) instead: L26=T+4g and E5≤302T+216g. This replaces the original row by that row minus 992g. With u,t the price coefficients of the book-keeping equality forms L26,B, respectively, p the price of 302L26−E5, and λ,μ the two 016 occupancy prices, the four restored coefficients are (−t,−u,−4u−992p,λ+19μ), all strictly positive. Hence the first conditional calculation proves the displayed **unconditional** prices, not just a zero-shell subcase.

Reproduce with the standard library: `python -I verify.py DIRECTORY_WITH_ATLAS_AND_UNRES prices.json`. The verifier hashes the two original inputs, builds all 221 coordinates, verifies all 138 or 127 nonzero rational prices, and reconstructs the actual restored coefficients. Unused library rows are not assertions in this proof.