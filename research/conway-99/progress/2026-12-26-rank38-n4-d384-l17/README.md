# A nonintegral original neutral shell eliminates the 17-Fano candidate at N=4, D=384

**Zhang, Yongxian.** Here and throughout this note the fourth rank-38 entry has neither 018, 026 nor 125, and either 228 support status is allowed. The preceding D=384 inventory proof shows that if L=17, then C028/2=376, g=2772, U=46, J=0, and I=Q0=0. We now exclude this possibility without inspecting individual 121s or constructing a graph.

All new prices are exact on the original 221 coordinates. Rows and notation in the preceding D=384 package carry over. The first integer is H=G222−G014, nonnegative by the Fano-coclique injection of the [fourth-face proof](https://github.com/mxym/math/commit/90798ce21cceb7f13e1a965d857ca51fa2583600). Write P=693a486, the count of raw native 028 positive-mark edges (only +1 on both endpoints), which is a nonnegative integer even for nonunit raw fields.

| Quantity | Exact lower and upper bounds, in order | Forced integer |
|---|---|---:|
| H | 0, 163/1844 |0|
|G020/2|588802/229, 36013/14|2572|
|G333|15, 47/3|15|
|P|96, 4734/49|96|
|G226|8930, 53585/6|8930|
|C042/2|2777653/49, 2777653/49|none|

Each earlier integer is substituted before computing the next bound. C042 counts original native charge-zero norm-42 vectors, which come in distinct opposite pairs. Its half is an integer, whereas 2777653/49 is not. This excludes all L=17 at D=384. Only L=16 survives at this D, and no statement is made here about larger D or N≤3.

Use the same pinned inputs as for the D=384 inventory:

    python -IB verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py

Independent cold replay passed all eleven exact identities, including both identical C042/2 endpoints. The parent D=384 inventory is pinned at https://github.com/mxym/math/commit/d7c71bc1f727993b0275f783f610884089186eb9.
