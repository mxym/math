# A cycle of repeated labels is compulsory at cut (5,23)

Zhang, Yongxian

Consider any coherent seventeen of ordinary axes at (L,K)=(5,23) in an SRG(99,14,1,2). By the [four marked five-sites theorem](../2027-01-02-ordinary-seventeen-four-marked-fives/), the auxiliary set C has four positive sites of load five, called roots here. Join two roots in H if an ordinary label of the seventeen occurs at both. **H contains a four-cycle.** Up to isomorphism, only the square, the square plus a diagonal, and the complete graph remain. In particular at least four labels repeat. This is a cycle of shared labels, **not** a cycle of graph adjacencies: the four physical roots form an independent set. The cut is not ruled out.

## Allowed incidences

Each edge of H represents one distinct repeated label. For a repeated label on i and j, its eight negative sites consist of two marked sites in C and the union of its four negative neighbors at i and its four at j. The two lists overlap in both common neighbors of i,j, as proved in the cited theorem. No other positive site in C carries this label.

For a root i and another site y, write h_i for adjacency and l_i for the size of the label intersection. If y is on the positive shore, l_i≤1 and h_i l_i=0. If y is on the negative shore, **l_i=2 exactly on the neighbors of i, and l_i≤1 elsewhere.** Indeed on the ten opposite neighbors of i there are 20 occurrences of its five labels. The sum of binom(l_i,2) there is at least ten by balancing. There are only ten pairs of those labels, each occurring once on the entire negative shore. Thus every one of the ten neighbors takes two, with no pairs left over. Finally every site in C misses all roots because the roots are isolated within C.

To reconstruct all possibilities, assign one label to each edge of H, assign each root enough private labels to reach five, and leave the remaining labels unassigned to the roots. This is unique up to label permutation. For all other sites the verifier uses the actual subsets of the seventeen labels of the prescribed size, not just intersection estimates. It uses the exact single-site domain from the previous proof. A negative zero-load site cannot occur: changing its freely chosen sign would give L=7, where the [marked-site ledger](../2027-01-02-ordinary-seventeen-triply-covered/) leaves only K=23 and no zero-load site. The ledger's L=7 case can also be checked by running its verify.py. No other choice of the second family or station rank is assumed.

## Four integer certificates

Let e be the sign, m the load, d the opposite degree and q=9−d. Put each edge label in a separate class, group private labels by root and remaining labels together. Denote the class sizes by n_a and the counts at a site by t_a. Only identical columns are merged after testing the constraints. The following sums are over all 99 sites before subtracting the four specified roots.

* The totals of (1,m,m²,e,em,em²,q²,eq,mq,q) are (99,272,408·2,5,0,0,93,45,0,23). Index 10 of the certificate vector is unused.
* At each root, (h_i,e h_i,em h_i,eq h_i) totals (14,−6,−20,2). Indeed opposite degree is ten, A(em)=−4em, and A(eq)=3eq+5 since eq=(A+4I)e/2. For i<j, the sum of h_i h_j is two.
* For each class the sums of (t_a,e t_a,q t_a,m t_a,em t_a) are (16,0,0,48,0) times n_a. The first two are the shore sizes, the third uses orthogonality of each signed field to (A+4I)e, and the last two follow from the equal incidence Grams 7I+J on each shore. For every root the sum of e t_a h_i is −4 times its number of labels of class a.
* Within the same class loop, for all b≤a the sums of t_a t_b and e t_a t_b are 2n_a n_b+14n_a[a=b] and zero.

The seven graphs on four vertices with at least three edges are generated up to all 24 permutations. Exactly four lack a spanning square. In each row below an integer functional is nonnegative on every possible other-site column but negative on the required remaining total.

|H|Distinct columns|Target|
|---|---:|---:|
|Three-edge star|233|−16|
|Triangle plus isolated vertex|233|−3182|
|Four-vertex path|234|−8|
|Triangle plus pendant edge|481|−13644|

Run `python3 -IB verify.py` (Python standard library). The defaults use the sibling marked-site ledger and four-site package. Alternatively supply their paths in that order. The previous package is replayed; prices.json stores the four sparse integer functionals, not lists of approved columns.
