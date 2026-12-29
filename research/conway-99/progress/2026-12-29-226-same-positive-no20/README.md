# A whole-graph common-neighbor price excludes the farthest same-positive-pair 226 distance

Zhang, Yongxian

**Theorem.** In every hypothetical SRG(99,14,1,2), at any rank and on every palette, two distinct genuine 226 fields with the same complete positive pair have half-squared distance at most **19**, never 20. On the first-entry L+226 support their only possible distances are now **11,14,15,16,17**. This uses neither a small-rank test nor the absence of another shell for the exclusion at 20. It does not bound distances when the positive pairs differ.

Write the two positives as P={p,q}. They are nonadjacent and their two common neighbors H={h,z} form the other diagonal of an induced square. Each edge of the square has its own triangle partner, forming a four-set L. In a genuine 226 field let c count negative caps among H. We use two published facts:

* The [rank-free far-end transfer](https://github.com/mxym/math/commit/42274052bbb80da291431cab142e1a459056cbeb) gives s≤20. If s=20, the cap sets are complementary (0/2 or 1/1 with opposite negative caps) and Y=b+b'-D_P is itself a genuine 226 with positive H and both caps P negative. Here D_P is the sum of the fields (3I-Adj)e_p and (3I-Adj)e_q. The strengthened L+226 spectrum follows directly from the other exclusions in that same theorem.
* The [actual square frame](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a) gives independent L when c>0 and ten separate exclusive tips V_v at each corner v after removing L. Each source is negative on all L. A zero cap of a source has four negative tips in its V; each is far from both positives and is isolated in the **entire** negative shore. A negative cap has no negative V tips. A two-cap source has four negative tips in each positive-root zone, and these eight tips induce exactly 4K2: their negative degree is one, their only possible negative neighbor is within these eight (not a hat, a leaf, or a far isolate). This statement covers all two-cap sources, whether or not some of those four edges are inside one zone.

At s=20 only the four leaves are common negatives, since each source has 24 negatives. In V_h,V_z the negative tips of Y are exactly the two four-sets coming from the zero caps of its inputs. If one source has c=0 and the other c=2, all eight are far isolates of the very same c=0 input. That contradicts their 4K2 in Y. In the remaining 1/1 case label b(h)=-1,b(z)=0 and b'(h)=0,b'(z)=-1. The four-set X_z in V_z comes from b and is independent; the four-set X_h in V_h comes from b' and is independent. In Y all four matching edges on the eight tips must run *across* between X_z and X_h. This proves the full matching with no unclassified m case.

### The fixed 26-site core

In each of V_p,V_q the two input fields occupy complementary five-sets: both choose five, and the only shared negatives in the graph are L. Write T_b,T_b' for the five far negatives of each field outside all four stars. They are disjoint. The full isolated-negative sets of the two inputs are F_b=X_z∪T_b and F_b'=X_h∪T_b', disjoint nine-sets. In Y each of the ten T-sites is again far negative and therefore isolated in its negative shore; in particular it misses every X and every other T-site. All four square leaves miss both F sets because both fields are negative on the leaves and each F consists of far isolates of its own field.

Thus the entire support of Y is a fixed induced graph: P,H,L (eight sites), four sites at each X linked in a transverse perfect matching (each joined to its own H corner), and ten isolates T_b∪T_b'. Its 2 positive sites are H; its 24 negatives are P,L,F_b,F_b'. Other than the square edges and their leaf edges, the eight X-to-hat edges, and the four transverse edges, **there are no other internal edges**. In particular every T-site is isolated in this 26-site induced graph (it sees no corner at all). The 73 other stations are all Y-zero. Their seven source classes have sizes 5,5 in V_p, 5,5 in V_q, 6,6 in the two hat-wings and 41 outside all four stars; the two five-classes per positive-root wing are the two choices of negative source.

### The price

For each exterior site write a,b,l for its neighbor counts in F_b,F_b',L respectively (the letter b in this formula is a count). It sees at most one square corner since every common neighbor of a pair of corners is already named. Set
~~~
 C2(j)=j(j-1)/2,
 W=5ab-10(C2(a)+C2(b))-5C2(l).
~~~
If the site sees p or q, add 10(a+b-l) to W. If it sees h or z, add 2(a+b)-8l. With no corner add nothing. Every exterior site has score **at most zero**. Indeed (Adj+4I)Y=-4·1, so a Y-zero site must have four more negative than positive neighbors. If it sees P then a+b+l=3 (the corner itself is negative) and ab=0 because it is negative in one input and cannot touch that input's isolated negatives. If it sees H then a+b+l=5 including no other corner. If it sees neither then a+b+l=4. Substitution, for nonnegative integer a,b,l, gives maxima 0,0,0 respectively. Equivalently for fixed a+b the quadratic term is greatest for a,b as equal as possible, except that the P case has ab=0.

The score sums common neighbors of unordered pairs of core vertices with weights. Each P-to-F pair has weight 10, each pair of a P-corner and a leaf on the *other* P-corner has weight -10. The same two weights for H are 2 and -8. Any exterior neighbor of a corner cannot also touch a leaf incident to that corner: the incident corner/leaf edge already has the other square endpoint as its unique common neighbor. Consequently these corner/leaf rules give exactly the displayed exterior score. All leaf pairs have weight -5; two sites in the same F set have weight -10, and one in each F has weight 5. Other pairs have weight zero.

For any core pair i,j the number of exterior witnesses is exactly 2−[i~j]−|(N(i)∩N(j))∩core|. The following counts are for *all* pairs in each row, not per ordered pair:
~~~
core-pair class                         exterior witnesses    weight     contribution
P with either F                                56               10          560
P with opposite leaves                          4              -10          -40
H with either F                                56                2          112
H with opposite leaves                          4               -8          -32
two leaves                                      8               -5          -40
two sites in the same F                       132              -10        -1320
one in each F                                 158                5          790
                                                                          sum 30
~~~
At each P-corner the eight X-sites have their own hat as a common neighbor, and the ten T-sites have no named common neighbor, giving 8+20=28. At each H-corner the four X-sites adjacent to it each need one outside witness (no named witness), the four on the other side each share precisely the corresponding matched tip with it, and the ten T-sites each need two; again 28. The two categories of opposite corner/leaf pairs have one named corner witness each. Four adjacent-side leaf pairs already share a corner and the two opposite ones do not, leaving eight. For either F, subtract C(4,2) named hat witnesses from 2C(9,2) to obtain 66. Across the two F sets there are four actual edges, no internal common witness for any such pair, hence 2·9²−4=158. The total required exterior score is strictly positive, contrary to the per-site upper bound zero. This disposes of the last s=20 pair type.

Run `python3 -IB verify.py`. The standard-library verifier independently constructs the 26-site graph, counts every residual witness and checks every nonnegative integer local count in the three categories. No enumeration of complete outside graphs, linear solver or floating point is involved.
