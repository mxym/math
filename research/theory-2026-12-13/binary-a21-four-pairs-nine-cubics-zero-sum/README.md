# Four deleted pairs: nine cubics and one leaf at zero sum

Suppose 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Remove their eight endpoints to get $Z$. In $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms and H-pairs. Degrees without further qualification count arms. Let $H$ be the H-endpoints, $W=Z\setminus H$ and $T$ the cubic vertices. The K-rows have degree two. Write $E$ for the number of unordered contacts in $Z$.

**Theorem.** If $E\le26$ and the 36 ordinary sign rows of $Z$ sum to zero, $W$ cannot consist of nine cubics, six K-rows and one leaf. No particular column energy is specified. The theorem does not exclude $E=26$ in general.

## 1. Cubic components

Use the local results and conventions of 57ca372a3a2e63168c22b75acbd0eaf63ceb2ee0 Section 1 and its cited inputs. In particular the arm girth is at least six, H-pairs are disjoint with no incident arms, and an H-pair has at most nine marks. Let $p_v,q_v$ count marks and contacts at $v$. For $v\in T$ write $l_v$ for its number of neighbours outside $T$; $p_v\le l_v$. Put $l=\sum_T l_v$. A set of rows exterior to the anchor of an H9 (a nine-mark H-pair and its marks) satisfies
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23\le3,
$$
where $c(D)$ counts its internal contacts. In particular for $D\subset W$ this applies whenever $\sum_D p_v$ is smaller than the number of H9.

At zero sum, $q_v+2p_v$ is respectively $10,5,8,11$ on $H,T$, K-rows and the leaf. Thus if $A,x,B$ denote the sums of mark degrees on $H,T,W\setminus T$, then
$$
 A+x+B=152-E\ge126,\qquad x\le l\le13,\quad B\le29.
$$
We must have $A\ge85$. Otherwise equality $x=l=13$ and $B=29$ is necessary. Every K-row then has four marks and two cubic neighbours. At most two of those K-rows have the leaf as a grandchild. At each other K-row the weight inequality from the cited Section 1 requires weight sum at least two on its two cubic neighbours, whereas every cubic is saturated and has weight zero.

Thus among ten H-pairs there are at least five H9. As in Section 2 of that proof, every four light cubics ($p_v\le1$) must have a contact among them by $F\le3$. There is at most one zero-mark cubic and it must be in contact with every other light cubic. In particular the ends of any three-edge arm path with two cubic interiors have distance ten (the two interiors cannot both be unmarked); siblings too have distance ten.

**Path-or-star rule.** In the graph induced by $T$, a vertex with three neighbours is unmarked, so each neighbour has at least two marks and hence at most one neighbour in this graph. The component is a four-vertex star. Every other component has maximum degree two. A cycle would contain four successive vertices with internal degree two, hence $l_v=1$ and light. Such a four-set has no contact by the path and sibling rules, impossible. Likewise each path has at most five vertices, including isolates as singletons.

The forest has $(27-l)/2$ edges, hence $(l-9)/2$ components. Nine vertices require at least two, so $l=13$ and there are exactly two: a five-vertex path with either a four-vertex path or a star.

## 2. Arm lists and signed cut prices

Every incidence from a K-row or from the leaf goes to a cubic. File gen.py labels the five-path $0,\ldots,4$, then the other path $5,\ldots,8$ or the star with centre 5. Select one available cubic incidence for the leaf. Pair off the remaining twelve incidences by matching the first to each possible vertex in turn. A K-row must join distinct cubics; repeated pairs or cubics at distance at most three in the forest would create cycles of length at most five. These are the only pair filters needed; in particular allowing any further short cycle would merely enlarge the search. Reversal of each path and permutation of the star leaves give genuine relabellings. Only these, with the induced permutation of K-rows, remove duplicates. The K-rows are numbered 9 through 14, the leaf 15. The two counts are 755 and 318, total **1,073**.

Use the integer separation mechanism of 57ca372a… Section 4. Normalize vertex zero to bit zero independently in each column. File cuts.cpp tries both bits at each next vertex, keeping the agreeing arms a matching as required by disjointness of incident agreement blocks. On each vertex pair $j$ put $b_j=5$ for arms and eleven otherwise. Pairs fixed to this many agreements are arms, siblings and ends of paths of three edges with both internal vertices cubic. Other pairs have at most eleven agreements. A price vector nonnegative on nonfixed pairs and strictly positive in dot product with each cut vector $21[\,\text{agreement}\,]-b_j$ is impossible for a true graph by summing over the 21 actual columns.

File int.cpp checks the final prices with signed 64-bit dot products. In search there are at most 1,000 updates of size at most 16 per entry per sweep, starting at absolute value at most 550,000. The 120 terms fit signed 32-bit together. Averages sum at most 32 such bounded vectors and are checked for the bound before use. **1,068** are separated. The remaining zero-based graph numbers in G are 38, 39, 97, 489 and 496.

## 3. The five interiors

For these five graphs use integer multiplicities of cuts with total 21, then agreement rows in order of arms in the list and remaining pairs $(i,j)$ in increasing nested order $i>j$. For nonfixed pairs add twice a nonnegative integer slack to obtain eleven agreements. Each sparse price in prices.txt (graph index, flag zero, zero-based index:value entries) gives a nonnegative dot product on every column including slacks. Only columns with price greater than the dot product on the target are removed, since each such column must have multiplicity zero. File verify.py checks these prices exactly.

In every case the cubic components are two paths. At most one pair of cubics retains a possible slack, as listed in CHECK, and it is never a pair among $1,2,3,6,7$. These five path interiors all have $l_v=1$. Any four are light and without internal contact, contradicting Section 1.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), GNU C++20, sha256sum and cmp. It regenerates all new lists and checks the prices. The cited earlier proofs are inputs, not rerun.
