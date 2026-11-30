# Finding sparse readable Pauli characters without an axis scan

For a static Clifford record on independent equatorial resources, low signed-sum complexity is not sufficient for a deterministic simulation unless the contributing strings can **be found**. This note gives two explicit search algorithms. They concern a given system, not a compiler of arbitrary quantum circuits.

1. With an exactly uniform record, enumerate **all** compatible physical representatives of the retained Pauli observables in time polynomial in the description and in the size of the actual list. No low affine rank or graph shape is needed. The method can stop and certify a list-size budget has been exceeded. It also works for certain balanced selected families of observables.
2. For a **single** retained Pauli and a fixed number of retained qubits, find the exact affine span of its compatible representatives with at most \(n-k\) extra fixed-codimension rank tests after finding its first representative. Small affine rank then gives an exact deterministic evaluation, whether or not the other observables' lists are large.

## 1. Readable labels and constant axis occupancy

Let \(G\subseteq\mathbb F_2^{2n}\) be the binary unsigned record group of dimension \(n-k\). The local expectation at each resource site is nonzero on \(I\) and the two equatorial axes \(X,Y\), and zero on \(Z\); if one of the two equatorial components is zero, use the single available axis instead. A clean \(|0\rangle\) site uses only \(Z\). All sites are independent. An allowed axis profile \(\xi\) selects one available Pauli direction at each site. The corresponding \(D_\xi\) is a Lagrangian subspace, consisting of labels with each local factor either identity or the selected axis. A label is **readable** if it belongs to some \(D_\xi\). The profiles compatible with one readable word form a subcube \(C_w\): fix the chosen direction on every site where the word is nonidentity, leaving the other profile bits free.

There is one physical group element per record Fourier character. Thus exact uniformity is equivalent to
\[
                              G\cap D_\xi=0\quad\text{for all }\xi.
                              \tag{1}
\]
Write \(Z_\xi=G^\perp\cap D_\xi\), where the perpendicular is for the binary symplectic form. The pairing map from \(D_\xi\) to the dual of \(G\) has rank \(\dim G-\dim(G\cap D_\xi)\) because \(D_\xi^\perp=D_\xi\). Consequently
\[
                         |Z_\xi|=2^k|G\cap D_\xi|.
                         \tag{2}
\]
In particular, for a uniform record **there are exactly \(2^k\) readable centralizer labels available at each profile**, counting the identity. The number of distinct words across all profiles can be much larger.

The logical space is \(\mathcal Q=G^\perp/G\), with its induced symplectic form. The projection of \(Z_\xi\) to \(\mathcal Q\) is a Lagrangian \(L_\xi\) of dimension \(k\). This also holds without uniformity, since by (2) the intersection with \(G\) removes precisely the extra dimension. Each class in \(L_\xi\) then has multiplicity \(|G\cap D_\xi|\) inside \(Z_\xi\). In the uniform case every class present has precisely one representative at that profile. These statements are about the full centralizer and not about the number of representatives of a particular observable at all profiles combined.

## 2. Deterministic inventory by exact volume deficit

Under (1) let \(F\) be the set of readable words in \(G^\perp\) found so far. For any prefix cube \(Q\) of permitted profiles, compute
\[
      \Delta(Q)=2^k\,|Q|-\sum_{w\in F}|Q\cap C_w|.
      \tag{3}
\]
The intersections are just checks of consistency of fixed bits, followed by one power of two. By (2) the difference is a nonnegative integer: it counts the missing word/profile incidences inside \(Q\). Thus \(\Delta\) is additive under splitting any free profile bit. This uses **constant occupancy**, not an assumption that the different physical words' cubes are pairwise disjoint.

If the initial \(\Delta\) is zero, the list is complete. Otherwise split successively along a child with positive deficit until an axis point is obtained. Linear elimination gives a basis of \(Z_\xi\) at that point. A missing word can be found without listing all \(2^k\) words: express the already-known compatible words in basis coordinates and select a binary coordinate vector absent from that finite list, for example by prefix count. Add its physical label to \(F\) and repeat. In particular this can be stopped upon finding more than any supplied budget, giving a list of distinct witnesses, not a failed search mistaken for a lower bound.

Each iteration uses a polynomial number of bit operations in \(n+|F|\), including the integer volume sizes with \(O(n+k)\) bits. Therefore the algorithm is deterministic output-sensitive (indeed incrementally polynomial), rather than a \(2^n\) profile scan. If the final list has size \(N\), then \(2^k\le N\); the polynomial total cost allows \(k\) to grow whenever \(N\) does so only polynomially. One immediate sufficient condition is that all compatible words have support of size \(O(\log n)\) on the two-axis sites and \(k=O(\log n)\): their subcube fractions are at least inverse polynomial, and by (2) the sum of those fractions is \(2^k\). The method actually tests a word-count budget and makes no such support assumption.

**Balanced logical families.** Instead of all centralizer labels, choose positive rational weights on desired logical classes, zero elsewhere, with a known pointwise total
\(\sum_{q\in L_\xi}\lambda(q)=c\) for every profile. Replace \(2^k\) by \(c\) in (3) and count each found word with weight \(\lambda(\overline w)\). The proof is unchanged. At a leaf select a missing word from a positive-weight logical class; an explicitly listed family can be checked class by class by linear algebra, without listing the whole \(Z_\xi\). For instance, for any prescribed nonzero logical Pauli \(p\), weight \(p\) by \(2^{k-1}\), every class anticommuting with \(p\) by one, and all other classes by zero. If \(p\in L_\xi\), only \(p\)'s weight contributes. Otherwise \(q\mapsto[p,q]\) is a nonzero functional on \(L_\xi=L_\xi^\perp\), so exactly \(2^{k-1}\) of its classes anticommute. The same constant \(c=2^{k-1}\) holds at every profile. This yields a smaller sufficient inventory for \(p\) **when that whole selected family is sparse**. The requirement is not guaranteed just because \(p\)'s own list is small.

**Nonuniform normalization supplied separately.** Suppose the list \(B\) of readable words of \(G\), including identity, is supplied as a complete list. The base term of (3) is now
\[
                           2^k\sum_{b\in B}|Q\cap C_b|;
\]
replace \(2^k\) by \(c\) for a balanced logical family. Formula (2) and the multiplicity calculation show this is the exact total incidence number before subtracting the words found so far. Thus any such supplied normalization list yields the same output-sensitive method without (1). It does **not** find that normalization list in the general nonuniform case. For arbitrary \(k\), one can use the whole-centralizer version without supplying a list of logical classes, or the balanced-family version with explicit desired classes. In particular for fixed \(k\) the anticommuting example is explicit; no general unbounded-\(k\) sparsity claim for that family is needed.

## 3. A target-only affine span with fixed retained dimension

Now suppose (1) holds and \(k\) is fixed. For a particular logical observable choose unsigned representative \(O\in G^\perp\setminus G\), and let
\[
           \mathcal A_O=\{w\in O+G:w\text{ is readable}\}.
\]
A rank witness for the isotropic extension \(\langle G,O\rangle\) is necessarily in that coset, since \(G\) has no readable nonidentity word. The deterministic [guarded principal test](FactorGuardedAxisRecognition.md) finds such a witness or excludes existence in \(n^{2^{k+1}+O(1)}\) bit time, with a fixed-parameter polynomial exponent. To extract a word rather than a Boolean answer, retain the binary kernel witness. Equivalently first check a fixed axis profile; if it has no nonzero word, use a [local-axis chart](FactorThresholdStarRecord.md) in which that profile is all \(Z\), then apply the small-principal-set lemma directly. When a site has only one allowed axis, map it to \(Z\) and leave it fixed; the search for a principal witness simply omits flips on that site. The short-witness proof still applies to the remaining principal candidates.

Take a found \(w_0\) or return the empty set. Maintain an inner linear space \(S\) spanned by **actually found** differences \(w+w_0\), and an outer space \(T\) known to contain all those differences. Initialize \(S=0,T=G\). At each step with \(S\ne T\), choose a linear form \(f\) vanishing on \(S\) and nonzero on \(T\). Ask whether \(\mathcal A_O\) contains a word with \(f(w+w_0)=1\). To implement the query, take any \(g_1\in G\) with \(f(g_1)=1\), and put \(G_0=G\cap\ker f\). The desired words are exactly the readable words of
\[
                              w_0+g_1+G_0.
\]
The space \(\langle G_0,w_0+g_1\rangle\) is isotropic of dimension \(\dim G\), and \(G_0\) has no readable nonidentity word. Thus the same fixed-\(k\) test decides and finds a true word for this query. Upon success enlarge \(S\) by the returned difference. Upon failure shrink \(T\) by intersecting it with \(\ker f\). Each test reduces \(\dim T-\dim S\) by one. At the end \(w_0+S\) is exactly the affine span of the target list, with both witnesses for its dimension and a proof that no word lies outside it.

If this discovered rank is \(r\), enumerating its \(2^r\) elements and checking readability gives exactly \(\mathcal A_O\), with no dependence on the number of compatible labels in the other logical cosets. In particular \(r=O(\log n)\) gives deterministic polynomial time for this single Pauli. It is not claimed that a sparse list has to have logarithmic rank, or that this construction enumerates an arbitrary sparse **single** coset output-sensitively; that is a separate missing case.

## 4. Normalized values, scope, and replay

For a record \(y\), let \(U_g\) denote the signed commuting Pauli group element of label \(g\) with character sign \(\chi_y(g)\in\{+1,-1\}\) in the record projector \(2^{-(n-k)}\sum_g\chi_y(g)U_g\). For a signed physical Pauli with label \(O\), commuting with the measurement group, the conditional expectation is
\[
 \frac{\displaystyle\sum_{g:\,O+g\ \mathrm{readable}}\chi_y(g)\operatorname{Tr}(\rho\,O U_g)}
      {\displaystyle\sum_{g:\,g\ \mathrm{readable}}\chi_y(g)\operatorname{Tr}(\rho\,U_g)}.
 \tag{4}
\]
Here the numerator uses the signed operator represented by \(O\). The denominator is exactly one in the uniform case. In the nonuniform extension with a supplied complete normalizer, it is an exactly computable sum, and a zero denominator means the condition is undefined. Every product-state matrix element in (4) uses known single-site Bloch components and a tableau sign. For a fixed algebraic alphabet these are exact fixed-number-field operations of polynomial bit cost per word and in the input/list size. A complete centralizer inventory thus yields the entire logical density in Pauli coordinates. Clifford output coordinates and the \(4^k\) matrix or Pauli-table entries take polynomial work in the full inventory size because \(2^k\le N\).

Underlying tableau algebra and the logical stabilizer quotient are standard, as in [Aaronson–Gottesman](https://arxiv.org/abs/quant-ph/0406196). Compared with [Pauli propagation](https://arxiv.org/abs/1901.09070), the new search here is for the final compatible terms of a static conditional observable and does not propagate an exponentially large intermediate Pauli expansion. Compared with the earlier [low-active-quotient construction](FactorFlatPhaseTiltedBell.md) it discovers an actual readout support or affine hull rather than assuming a small influence quotient for an external decoder. The assumptions and work bounds are specific: the inventory can be exponential even in uniform examples, and no bound of the required kind for arbitrary BQP was shown.

Run \(\texttt{python3 verify_factor_readable_pauli_inventory.py}\) in ordinary mode. It compares complete and weighted inventory lists with exhaustive commuting words, replays the affine-span algorithm with exact principal rank witnesses, and compares signed product-Pauli values with direct computational-basis projectors, including supplied nonuniform normalizers.
