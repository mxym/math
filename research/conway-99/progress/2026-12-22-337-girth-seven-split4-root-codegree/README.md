# A local root-near codegree cut for a true 337

Zhang, Yongxian.

Assume no signed-unit 026 and let S be the negative shore of a true 337 with positive roots p,q. Its four zeros adjacent to root p form Y. For i∈S write t_i=|Y∩N(i)|=2-1_{i~p}−|N_S(i)∩N_S(p)| (the roots are nonadjacent). For each y∈Y, the two vertices y,i have 2−1_{i~y} common neighbors; among these are their shared original root p if i~p, plus all shared vertices in S. Summing this inequality over the four choices of y proves

    t_i + Σ_{j∈N_S(i)}t_j ≤ 4(2−1_{i~p}).

It is valid independently of rank, and the same test applies after exchanging p and q. Since S is a union of components, all quantities on this line depend only on the component containing i and its two root-contact subsets.

On component label 4 of the published (n,e,h)=(16,4,1) small-side catalogue the neighbor bit masks indexed 0 to 15 are [34816,18432,10240,17408,9216,33024,32896,4160,544,20736,32792,7,8832,4116,522,1121]. The stored root masks are 36352={9,10,11,15} and 61440={12,13,14,15}; use p equal to the latter. At the hat i=15, its four neighbors 0,5,6,10 and itself all have t=1, so the two sides are 5 and 4. This excludes this rooted component before attaching any other component and remains true for either relative phase or simultaneous root swap.

Run `python verify.py ../2026-12-22-337-girth-seven-55-balanced/verify.py` with the base committed in 9c042cba1ebf26a53242ba525267eacb6ac3c3f0. The source catalogues and ordered-row digests are independently documented at 278d1aca12cf078e2e5fbd1cf356bab3730b8b55: ae2cff808217ff413cebdbcba8956ae05a8cbce72e40e0bfc31fa7f2bb959450, 4f9a0b3b358f48d565935d58c6b42073acb17de24b235babc5fe4b11be24f231, d27679f790998f25a180667fc3bb7b372a08cf271ca1298f08ae502e7b86a45e, in the verifier's order. Among those full two-component Gram-admissible rows, the 54 rejected are precisely all 27 distinct 19-side labels paired to the displayed small component, each in both relative phases. The three old totals 48,132,144 become 48,78,144, respectively. This cut alone gives no new uniform heptagon lower bound, and does not eliminate the one-hat-each 16/19 case, rank 38, or the graph.
