# No three true 226 records on a physical four-cycle, at any rank

Zhang, Yongxian

At any graph rank and palette, the number u_T of true 226s on one fixed positive diagonal P of a square T and zero on its other diagonal R is **at most two**. Hence the real square-class double unsigned exchange-25 supports obey

    D_square ≤ Σ_T w_T u_T ≤ min(198 G444, 2 Σ_T w_T)
            ≤ min(198 G444, 14 G333, 4 G230).

Here w_T counts the true 333s containing T as an isolated component. No signability or large-branch exclusion follows from this upper bound. The [square transport](https://github.com/mxym/math/commit/ecb02a5063386dcb2a0f5c91c2bc8723d9281003) and [unconditional radius ≥11](https://github.com/mxym/math/commit/d3dcda9acabc3ebe340c5a8163dcfeb01525d1f3) are the inputs. The result below excludes the three-record layer, not every 020 or every square.

## From three presumed records to four forced zero-frequency sites

Use four selected sites in each ten-site wing per record (the complements of the six negative sites at each P root, and the four negative sites themselves at each R root). For three distinct U_i let a_w in {0,1,2,3} denote the wing frequency, with n_j the number of frequency-j sites. Put L=Σ_w C(a_w,2)=48−Σ_{i<j}r_ij≤15, since r_ij≥11. Then n_3≤5, n_2=L−3n_3, n_0=L−8−n_3, by Σa_w=48 and 40 wing sites in total.

The neutral integral field Z=Σ_i U_i−2D_P−D_R (D_X=(3I−A)1_X) vanishes on caps and far sites. At a wing its value is σ(a_w−1), where σ=+1 on P wings and −1 on R wings; its own root has value −σ. Each wing site sees precisely one root and at most five wing neighbors, with capacities 1,1,2,1 cyclically from its own wing. These are geometric facts, not a restriction on the other unknown edges of the graph.

If there is a double of Z then it is a frequency-three wing site. Its root contributes one unit of opposite sign, so the −4 equation demands seven further units from its wing neighbors. This requires at least two opposite doubles. The ≤5 doubles cannot split 2 and 3 between signs, since all three on the larger side would need the two smaller ones as common neighbors; so there must be two on each side, all joined across. Each of these occupies its two allowed adjacent-wing connections with the two opposite doubles; its three remaining wing neighbors must contribute three more opposite units, hence are all frequency-zero sites in its own or opposite wing (same σ). Two doubles of the same sign already share the two opposite doubles and cannot share another neighbor. Thus at least six distinct zero-frequency sites would be needed, whereas n_0=L−12≤3. This contradiction removes all doubles.

Now Z is a genuine signed-unit neutral field, nonzero already on T. With n_3=0 its norm is 4+n_0+n_2=2L−4, at least 14 by the neutral minimum. Thus 1≤n_0=L−8≤7. At a frequency-zero site, its root has the same Z sign. Its total signed degree is 4+2 times its same-sign degree and is at most six (root and five wings), so it must have exactly that one same-sign root and all five wing neighbors opposite. The two adjacent wings each contain one of those neighbors, necessarily frequency zero; the other three must be frequency two in its own-side wings. The cross adjacency therefore gives a perfect matching of frequency-zero sites between each pair of adjacent wings: in particular their counts in all four wings agree. The only multiple of four among the possible n_0 is four. Thus L=12, Z is an actual 020, and each wing has frequencies 0,1,2 distributed 1,6,3 (sum of frequencies 12 per wing).

## Uniform twenty-site support

The four frequency-zero sites form another induced square T' matched to T by the own-root links. These eight points induce the ordinary cube. Each of the two same-side T' vertices already shares both other T' vertices with its opposite, so they cannot share a frequency-two neighbor. Together their two sets of three such neighbors cover all six frequency-two sites on that side. Each frequency-two (auxiliary) site therefore sees its T root and exactly one T' root, both of the opposite Z sign. It sees no T' vertex on the other side because every such vertex has its five opposite neighbors already accounted for. If an auxiliary site saw any same-sign support neighbor, it would again need all five wing neighbors signed. All three own-side wing slots would have to be occupied; only one of them can be the opposite-signed T' vertex, so at least two would be same-sign auxiliaries, contrary to total degree at most six. Hence all auxiliary same-sign degrees are zero. Their two remaining opposite neighbors are auxiliaries in the adjacent wings, one in each. We have found **all edges of the support**, not just a subgraph.

Write i=0,1,2,3 cyclically, with P the even roots. For each i there are three auxiliary sites at T_i. Precisely one of these sees T'_i (the own-wing neighbor of T'_i); the two others see T'_{i+2}. Label the first 0 and the other two 1,2 in either order. Between auxiliaries in consecutive wings there must be an arbitrary bijection on the three labels. These are the only choices, giving (3!)⁴=1296 labeled cores. Equivalently, the four special auxiliaries are unique caps of vertical cube edges and the other eight are both common neighbors of all four antipodal pairs. The only same-sign Z edges are the four vertical cube edges, so the true 020 identifies its eight cube sites; the argument that follows excludes this whole marked 020 support type even independently of how the records would be completed.

## Exhausting the real exterior footprints

For each complete 20-site core adjacency C first require 2−C_ij−|N_C(i)∩N_C(j)|≥0 for all distinct core sites. Exactly 1264 mothers fail immediately. For **all remaining 32** and every one of the 2^20 masks m, retain m precisely when the following necessary conditions hold:

1. A zero vertex sees equal numbers of positive and negative core signs (all 20 signed sites have been included).
2. It cannot simultaneously see a core pair with zero residual common-neighbor stock.
3. For each core i, the known core neighbors shared by i and this exterior site number at most 2−[i∈m].

Every one of the 79 real outside sites must contribute one retained column (1; [i∈m]; [i,j∈m]). Their total must be b=(79; 14−deg_C(i); 2−C_ij−|N_C(i)∩N_C(j)|). For each of the 32 boards a sparse integer vector y has y·b<0 and y·column≥0 for every retained mask. This rules out all the remaining boards. No LP solver, real-valued threshold, fractional relaxation success or probabilistic symmetry claim is needed to check the contradiction.

Run `python3 -B verify.py` (Python 3.10+, standard library; GCC/Clang C++17). It generates every labeled core, scans all exterior bitmasks, and checks all integer prices. The radius-eleven global 022 injection from the preceding work remains an independent constraint on the surviving two-record layer.
