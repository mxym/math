# A joint five-mother edge is required on each surviving fourth support

Zhang, Yongxian

On either surviving rank-38 fourth entry, let g count true directed 121 fields, D count ordinary 016 axes, E_5 count the physical edges bearing at least five ordinary axes, and M_5 the subset of E_5 carrying both centered 121 directions. We prove **M_5≥4**. This promotes the four-mother overlap theorem to five mothers, a threshold at which the five ordinary fields and two centers already have a singular seven-by-seven Gram matrix over F7. We do not prove those configurations impossible.

Use the port, full square and private-label definitions of the [four-mother overlap](https://github.com/mxym/math/commit/1c3f027b38e6dc2c420a8aef77339360d2889331) and the [four-block star](https://github.com/mxym/math/commit/a02e76f8a8dbb068d79739de7541ba4f17ca1318). Fix a vertex carrying m≤23 ordinary fields. Label as high the h neighbors whose connecting edge bears at least five ordinary axes; all others are low. For each incident field, its four neighboring tips form one block with one distinguished private pair; its other five pairs are full. A pair jointly in several blocks must be full in every one. A pair in just one block may be private or full. For a port with r through fields, use its full square multiplicity histogram n=(n0,…,n5) and its number u of private pairs in the blocks at this port; d=12−n0. These have Σjn_j=3r−u and u≤n0, as in the original physical books. Each of the d full labels matches a *specific* other tip: a full nonmate pair here is counted once on each of its two actual ports. Private pairs also match uniquely. The published slot bound is Σd≤168−4m.

We claim
```
474m ≤ 10080 + 57 C(h,3).
```
Here is an objectwise integer certificate. Write w_R=(105,45), w_U=(−40,−15) on low and high tips, respectively. A pair with t=0,1,2 high endpoints has interaction charge K_t=(−20,5,−6), and if private a further P_t=(20,−5,0). Give at each port a j-fold full label the price W_j: on low ports j=1…5 this is (−10,−20,0,20,40); on high ports it is (15,30,15,0,−15).
* Each block costs −234 plus w_R on each of its four tips, w_U on the two tips in its private pair, K on all six pairs, P on that private pair, and 57 per all-high triple in the block. Its nine possible values are 6,21,21,0,0,30,0,30,108, all nonnegative.
* At each port charge −r w_R−u w_U+60d−Σn_j W_j. A high port's price is identically 30n1≥0 by Σjn_j=3r−u. For a low port r≤4: exhaust all twelve-label histograms with 0≤u≤min(r,n0), n_j=0 for j>r, and ΣC(j,2)n_j≤C(r,2). The last bound holds because two different through fields cannot share two full labels. All 87 histograms give nonnegative price.
* Each private pair pays −K−P≥0; each j-fold full pair pays −jK+W_j(left)+W_j(right)≥0. An unused pair contributes nothing.

Summing cancels all port/pair transactions. What remains is −234m+60Σd+57 times the number of all-high block triples. The latter cannot exceed C(h,3) by the triple-packing theorem. This proves the claim. In particular m=23,h=5 would force 0≤−252. The balanced pair/triple counts of the previous star proof allow 64h<53m−857 in **only** that case, so we have 64h≥53m−857 everywhere. Summing over 99 vertices yields 128 E_5≥848D−84843.

Finally apply the original 221 coordinates with the same dual prerequisites as the four-mother package. The new 85-positive/51-equality certificate yields 4g+53D>16416, hence ≥16417. Since g≤2772−2E_5+2M_5, we obtain 128 M_5≥16·16417−857·99−64·2772=421, i.e. at least four distinct physical edges. No charge for a fifth through field is assumed present without this calculation.

Run `python -IB verify.py` from the checkout (split-location invocation identical to the four-mother package), or `python -IB star.py` for just the local proof.

