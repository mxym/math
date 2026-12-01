# Recurrent multiplier words and a finite modular obstruction for prime chains

1 December 2026. The points below restrict possible multiplier words in Erdős #695. They neither show that the mean of the logarithmic multipliers diverges nor construct a chain with the proposed small growth. The modular calculation is a finite exact proof component, not a claim of unbounded enumeration.

## 1. Statement and precedents

A prime chain here is a strictly increasing sequence of primes \(p_i\) with \(p_i\mid p_{i+1}-1\). Write \(m_i=(p_{i+1}-1)/p_i\). Whenever \(p_i\) is odd, \(m_i\) is a positive even integer. The recurrence obstruction and the two finite-alphabet bounds are as follows:

1. If \(p_j\) divides none of \(m_j,m_{j+1},\dots\), then the one-sided word \((m_j,m_{j+1},\dots)\) reduced modulo \(p_j\) is not recurrent at its start. That is, some finite prefix of this word does not occur again strictly to its right. In particular no infinite prime chain with bounded multipliers can have an eventually recurrent multiplier word, and every sufficiently late suffix of any such chain must have a prefix unique among all later starts.
2. Every infinite prime chain has infinitely many multipliers at least 8. More precisely, in every contiguous block of steps with \(m_i\in\{2,4,6\}\) and all participating primes \(>47\), there are at most 146 steps with \(m_i\ne2\), independent of the block length and of the starting prime. In particular, for the steps after the finite prefix of primes \(\le47\), the number of 4 or 6 multipliers is at most \(146(1+\#\{i:m_i\ge8\})\) in the same prefix.
3. Extending the alphabet to \(\{2,4,6,8\}\), every infinite prime chain in fact has infinitely many multipliers at least 10. A contiguous block with this alphabet and all term primes \(>41\) has at most 1956 non-2 multipliers. The bound for the smaller alphabet remains quantitatively sharper. See §§5–7.

The original two questions are [Erdős, Astérisque 61 (1979), pp. 80–81](https://www.numdam.org/article/AST_1979__61__73_0.pdf#page=8), [Erdős Problems #695](https://www.erdosproblems.com/695). [Ford–Konyagin–Luca, Prime chains and Pratt trees](https://arxiv.org/abs/0904.0473), notably its §2, already use residue-state transitions and sieving to count prime chains; their scope is not the finite alphabet \(\{2,4,6\}\) modular core described here. [Stones, On prime chains, Theorem 1](https://arxiv.org/pdf/0908.2166), following Löh and an exercise of Moser, treats impossibility in a fixed affine recurrence by Fermat, which includes constant multipliers. Fixed periodic words reduce similarly to one affine map per period. [Eisner–Farkas–Haase–Nagel, Operator Theoretic Aspects of Ergodic Theory, Proposition 3.15](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf#page=55) is the more general recurrence theorem for compact group extensions; the finite elementary version in §2 is enough. The [#695 working report](https://erdosproblemaday.com/report/695) describes the multiplier-cost reformulation and finite minimal terminal primes at fixed chain lengths, not this fixed alphabet obstruction.

## 2. A recurrent word in a finite group has arbitrarily late identity returns

A one-sided word \(x=(x_0,x_1,\dots)\) is recurrent at its start if every finite prefix occurs at arbitrarily large positive indices. Let \(G\) be a finite group and assign the letter \(x_i\) an element \(g(x_i)\in G\). Define the chronological prefix product \(C_n=g(x_{n-1})\cdots g(x_0)\). If \(x\) is recurrent, consider the elements \(h\in G\) such that, for every length \(L\), there are arbitrarily large \(n\) with \(C_n=h\) and the length-\(L\) block beginning at \(n\) equal to the initial block. This set is nonempty by finiteness and arbitrarily long recurrent prefixes. It is multiplication-closed: for two such elements \(h,g\) and target length \(L\), first choose \(s\) for element \(g\) with an \(L\)-letter return. Next choose an arbitrarily large \(t\) for element \(h\) with an \((s+L)\)-letter return. Then \(C_{t+s}=C_s C_t=gh\), and the resulting block starting at \(t+s\) agrees for \(L\) letters. A nonempty finite subsemigroup of a group contains the identity (some positive power of any element). Thus there are arbitrarily late identity products, even with a return of any prescribed prefix. With this factor order no commutativity is assumed.

Apply this to \(x_i=m_{j+i}\bmod p_j\) and to the finite affine permutations \(f_m(t)=mt+1\) on \(\mathbb F_{p_j}\); the assumption that these multipliers are \(p_j\)-units is exactly what is needed. Since \(p_j\) starts at residue zero, an identity product gives \(p_{j+n}\equiv0\bmod p_j\), impossible for a larger prime. Thus the modular word is not recurrent. The failure can be stated as a unique prefix at later starts: if every prefix occurred somewhere later but not arbitrarily late, either the occurrence positions for increasing prefix lengths would be unbounded (recurrence), or a fixed positive position would realize arbitrarily long prefixes, making the entire one-sided word periodic (again recurrent). Both are impossible. If all multipliers are bounded, take \(p_j\) larger than the bound. An integer word which is recurrent reduces to a recurrent word modulo any prime, and recurrence is inherited by suffixes (shift commutes with returning times). This proves the eventual-recurrence and uniqueness assertions. It does not rule out bounded nonrecurrent words in a larger alphabet.

## 3. Exact modular core for \(\{2,4,6\}\)

Take \(P=3\cdot5\cdot7\cdot11\cdot13\cdot17=255255\). Start with the \(92160\) residues
\(K_0=\{0\le a<P:\gcd(a,P)=1\}\).
There is a labelled edge \(a\xrightarrow{m}b\) when \(m\in\{2,4,6\}\) and \(b\equiv ma+1\bmod P\), \(b\in K_0\). Define inductively a descending sequence:
\[
 K_{t+1}=\{a\in K_t:
      \exists m,b,\ a\xrightarrow{m}b,\ b\in K_t,\quad
      \exists m',c,\ c\xrightarrow{m'}a,\ c\in K_t\}.
 \tag{3}
\]
For transparency the complete finite certificate is as follows. The sizes from \(t=0\) to 28 in order are
\[
\begin{array}{rrrrrrr}
 92160&34972&16922&10713&6848&4555&3281\\
 2526&1969&1552&1256&1016&805&643\\
 520&429&361&314&281&258&244\\
 234&228&224&222&220&218&216\\
 216
\end{array}
\]
so \(K_{27}=K_{28}\). The subgraph induced by \(K_{27}\) has precisely 216 directed labelled edges, one incoming and one outgoing edge at every vertex. Its eight cycles, each specified by its smallest residue, length, and repeated multiplier word from that residue, are
\[
\begin{array}{r|r|l}
 \text{smallest residue}&\text{length}&\text{word}\\
 2144&24&(2)\\
 4633&45&(4,2,6)\\
 6418&15&(4,2,6)\\
 7948&90&(4,2,6)\\
 8252&30&(6,4,2)\\
 45044&8&(2)\\
 109394&3&(2)\\
 255254&1&(2).
\end{array}
\]
These statements can be recomputed by (3) without computing strongly connected components or testing any primality: from each set \(K_t\), list the valid edges \(ma+1\bmod P\) with both ends in \(K_t\); keep exactly the intersection of source and target sets. At \(t=27\) count exactly one source and one target occurrence at each remaining residue, and traverse the displayed cycles using the multipliers from the table. Their lengths sum to 216; their residues are distinct and close at the indicated lengths. The set-and-edge iteration and a separately written exact bitset scan gave the same stable table. A direct strongly connected component computation also gives the same eight recurrent cycles with no within-component branching. There is no need to extrapolate in \(P\) or in the alphabet.

For a finite chain segment of \(N\) edges satisfying the alphabet restriction, whose \(N+1\) terms avoid the primes dividing \(P\), the vertex at step \(j\) lies in \(K_t\) for every \(t\le\min(j,N-j)\). This follows by induction because its two adjacent vertices lie in \(K_{t-1}\) if the original vertex is at least \(t\) from both ends. Thus its \(N-54\) central edges (when positive) stay in \(K_{27}\) and follow just one of the cycles. In any infinite such segment, every edge from step 27 onward follows one cycle; to deduce this, apply the finite assertion to a sufficiently long prefix for each edge in turn. All possible tails are either constant 2 or cyclic repetitions of \(4,2,6\). In either case the finite-group obstruction of §2 applies at a later prime \(>17\). Hence infinite prime chains cannot eventually use only \(2,4,6\), proving infinitely many multipliers \(\ge8\).

## 4. A separate prime kills long mixed interiors, giving a count bound

For three consecutive multipliers in the mixed pattern, the three possible phase maps are
\[
 t\mapsto48t+19\quad(4,2,6),\qquad
 t\mapsto48t+29\quad(2,6,4),\qquad
 t\mapsto48t+11\quad(6,4,2).
\]
Modulo 47 these are nonzero translations. After at most 46 periods (138 edges) starting at any nonzero residue, one of the period endpoints is zero modulo 47. So for true primes \(>47\) a mixed middle identified by (3) can have at most 137 edges. A mixed word of at most 137 consecutive steps contains at most 92 multipliers other than 2. A constant-2 middle contains none, and the two ends outside the middle have at most 54 edges in total. If the block is shorter than these end regions, simply bound the non-2 steps by 54. Thus the claimed bound is \(92+54=146\) in every block.

Partition the full multiplier prefix after primes \(\le47\) into blocks between steps \(m_i\ge8\); there is at most one more block than such steps. The count statement follows. In particular the conditional statement “the density of non-2 multipliers is positive” implies a positive lower density of \(\ge8\) multipliers if the premise is interpreted with positive *lower* density; the same implication holds separately for upper densities. Neither the count nor the recurrence obstruction proves that any non-2 set has positive lower density, and neither gives the divergent average cost asked in #695.

## 5. Product lift with exact core pruning

Fix the labelled alphabet \(\mathcal M=\{2,4,6,8\}\). For an odd prime \(p\), its residue graph has vertices \(1,\ldots,p-1\) and edge \(x\xrightarrow{m}mx+1\bmod p\) if the target is nonzero. Form a product with synchronized labels: for graphs with vertices \(x\) and \(y\), the edge at label \(m\) exists exactly when the two edges at label \(m\) exist, and advances both coordinates. The one-vertex starting graph \(C_0\) is a loop at every label. For each \(p\in(3,5,7,11,13,17,19,23)\) in order, lift the previous core \(C\) by this product, then repeatedly discard, *simultaneously*, vertices with no incoming or no outgoing edge in the current graph. Keep the induced edges at surviving vertices. Let \(u_p\) denote the number of changing deletion rounds at this stage. By exact arithmetic the counts are
\[
\begin{array}{r|r|r|r|r}
p&\text{vertices before pruning}&\text{vertices after}&
      \text{labelled edges after}&u_p\\
3&2&2&5&0\\
5&8&5&9&2\\
7&30&22&34&2\\
11&220&122&169&10\\
13&1464&883&1077&13\\
17&14128&7085&8019&44\\
19&127530&36317&38471&118\\
23&798974&635&635&707
\end{array} \tag{1}
\]
Thus \(\sum_p u_p=896\). These are not the total counts in the unpruned product; the first numeric column is the product of the previous surviving count by \(p-1\). All CRT coordinates are uniquely identified as their least nonnegative representatives modulo the current product; the final product is \(111546435\).

Here is the exact scope of successive pruning for actual finite paths. A path with \(L\) edges whose vertices are all nonzero modulo each tested prime has a middle subpath after discarding \(u_3\) edges from each end, which lies in \(C_3\). This follows by the same induction as in §3: during one pruning round the interior vertices retain both incident path neighbors, so omitting one edge from each end suffices. The same middle path lifts to the next prime, giving a path in \(C_3\otimes\mathbb F_5^\times\) under the synchronous edges; discard \(u_5\) more edges from both ends. Iterate. If \(L\ge1792\), its middle \(L-1792\) edges lie in the final 635-vertex core. If \(L<1792\) we only use the trivial bound of \(L\) edges. Infinite paths eventually lie in the final core by applying the finite claim to prefixes; no claim is needed about the unpruned vertices at the starting end.

## 6. Eleven cycles and absence of any other core edges

At the final stage every vertex has at least one edge entering and at least one leaving by construction. The equality of the exact labelled edge and vertex counts in (1) forces one of each per vertex. These edges form disjoint simple cycles. Their representatives (smallest residue), lengths, and primitive multiplier-word periods are:
\[
\begin{array}{r|r|r}
\text{representative}&\text{cycle length}&\text{word period}\\
529814&264&1\\
609118&169&169\\
802069&13&13\\
1426424&88&1\\
2812094&24&1\\
4849844&11&1\\
5963708&21&21\\
6561554&8&1\\
7621184&33&1\\
15935204&3&1\\
111546434&1&1
\end{array}
\]
Every period-1 cycle is constant multiplier 2. For transparency the following three strings encode the whole primitive words for the mixed cycles, starting at the stated smallest residue; each digit is half the multiplier.

* \(609118\): 3232143323214332443214321321321432132323213213232443213323324432323214332332332443213214321323232133232144332444332432323213232332332443213213232332443232433232132323323
* \(802069\): 2321332444323
* \(5963708\): 132132143324321321432

The words reproduce these three cycles by repeatedly taking the least residue of \(mx+1\) modulo \(111546435\). They are of lengths \(169,13,21\), each closes with distinct internal residues, and all eleven cycle lengths sum to 635. The finite enumeration can be reproduced directly from the adjacency definition: at each stage list all vertices of the Cartesian product with \(1,\dots,p-1\); keep a labelled edge only if both factors have it; then at each round keep exactly the intersection of the set of sources and the set of targets and pass to the induced graph. A direct simultaneous-set implementation and independently a queue implementation removing in/out-degree zero vertices gave the same final cores and cycle words. The latter need not count simultaneous rounds; (1)'s round column was separately verified by two simultaneous scans. No primality beyond the eight explicit moduli is needed for the calculation.

An infinite actual prime chain whose multipliers are eventually in this alphabet would have an eventually periodic word, by §5 and the fact the final graph is disjoint cycles. The finite-group recurrence obstruction in §2 (or iteration of one invertible affine map per full period modulo one later term prime) excludes such an infinite word. This proves infinitely many \(m_i\ge10\).

## 7. Uniform bound on the non-2 count

One can rule out long mixed interiors even without using a later term as a modulus; use the independent small prime indicated in the following table. For a given periodic word \(m_0,\ldots,m_{d-1}\), consider the phase/residue rule
\[
 (j,x)\longmapsto(j+1\bmod d,\ m_jx+1\bmod q).
\]
Start in every phase at every \(x\in\{1,\ldots,q-1\}\), and discard an edge as soon as its target is zero. The counts in the last two columns are separate maxima before the first zero, not necessarily attained by the same starting state:
\[
\begin{array}{r|r|r|r|r}
\text{representative of word}&d&q&
  \text{maximum edges with nonzero endpoints}&
  \text{maximum non-2 edges}\\
609118&169&41&186&164\\
802069&13&31&148&137\\
5963708&21&41&111&84
\end{array} \tag{2}
\]
All starts hit zero. These small checks require at most \(dq\) iterations per start even before using the results: the full affine-phase map on \(dq\) states is a permutation (the multipliers are units at \(q\)); if no zero has arrived by a whole cycle, one would have found a zero-free orbit. For independent verification, one enumeration traversed the permutation cycles and maximal paths between zeros, and a second walked each start until a zero. Both produced (2). The claimed finite bound could also use the larger \(dq\) bound instead of any maximum, but (2) gives the stated \(1956\).

For an actual chain block above 41, the central \(L-1792\) edges found in §5 either belong to a constant-2 cycle and contain no non-2 edges, or are a periodic segment of a mixed cycle and contain at most 164 non-2 edges by (2). The discarded ends contain at most 1792 edges. If no middle remains the bound is trivial. Hence the number of non-2 multipliers is at most \(1792+164=1956\). Over any prefix after the term primes exceed 41, the number of 4, 6 or 8 multipliers is at most \(1956(1+\#\{i:m_i\ge10\})\) in the same prefix, by splitting at those latter steps. This does not imply that the high multipliers have positive frequency, or that their logarithmic average diverges.
