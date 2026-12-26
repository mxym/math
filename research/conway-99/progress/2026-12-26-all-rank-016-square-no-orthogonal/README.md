# Orthogonal true 016 lines never share a physical four-cycle

Zhang, Yongxian

At every rank, in every palette (in particular also in the presence of 018), two different genuine 016 lines of ordinary product zero cannot share a physical four-cycle. This strengthens the angle-zero square interface previously priced by possible 018 output; it does not exclude all orthogonal 016 pairs.

Write K=3I−A, d_p=K e_p; K²=7K+2J and Kf=7f for a neutral field. The two shores of every true 016 are independent and its bipartite support is the [canonical 16-site C8 deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). Orient the two fields f,g so they agree on their common square Q. The common support divides into agreements and disagreements; there is no edge between the two groups, since one of the two fields would have a same-sign edge.

There cannot be a third common positive coordinate: for three such sites p,q,r, the integer vector z=d_p+d_q+d_r−f−g has sum −33 and square 29 because p,q,r are nonadjacent, their d-vectors have square 23 and mutual product 2, and each evaluates to 7 on f and on g. This contradicts ∑z(z+1)≥0. The same holds for negatives after reversing both fields, so the agreements are precisely the four on Q. Orthogonality forces exactly four disagreements, all outside Q and missing Q completely. Inspecting every square of the literal 016 deck, exactly four sites outside Q miss it: two positive and two negative. They induce two disjoint edges in 12 squares, and a three-edge path in 8. In particular they never induce a four-cycle and in each case at least one negative site sees just one of the two positives. The included independent finite check uses only the canonical deck and has 20 instances.

Replace g by −g; on the four sites just identified the fields f,h=−g now agree. Let p,q be their positive sites. For z=d_p+d_q−f−h, its sum is −22, square is 26, and z(p)=z(q)=1. Hence its entire nonnegative integer budget ∑z_i(z_i+1)=4 is spent at p and q: every other coordinate is 0 or −1. But a common negative site n adjoining exactly one of p,q has z(n)=−1−(−1)−(−1)=1. Contradiction.

A shared edge without a four-cycle is not ruled out. This proof uses neither the recent exclusion of absolute product six nor the absence of any colour. To replay the only deck census, run `python3 -I verify.py`.
