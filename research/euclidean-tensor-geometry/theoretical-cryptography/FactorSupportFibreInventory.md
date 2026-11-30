# Discovering support fibres and exactly summing their Clifford+T characters

A uniform static Clifford receiver can have exponentially many compatible Pauli words even on a single output. The right sparsity parameter for equatorial Clifford+T resources can instead be the number of **different physical supports**, forgetting the \(X\)-versus-\(Y\) decision on each occupied site. The actual support list can be found deterministically in output-sensitive time, not guessed from a syndrome matrix. A whole \(X/Y\) fibre over a fixed support can then be summed in polynomial time by a quadratic Gauss sum, regardless of its number of words.

In particular, this is an exact deterministic polynomial-time conditional-state simulation when the global support count is polynomial, even if the compatible Pauli count is exponential and the retained dimension grows. It is not a theorem that general BQP circuits can be compiled to that sparsity condition.

## 1. Group the axis inventory into affine cylinders

Use the [same setting](FactorReadablePauliInventory.md) of a signed commuting record with unsigned binary space \(G\) of dimension \(n-k\), and a product resource state. For clarity divide the sites into a set \(R\) of truly equatorial qubits, with both \(X,Y\) expectations nonzero, and a set \(F\) of fixed-axis Pauli eigenstate qubits. A local Clifford on \(F\) carries its available axis to \(Z\). On \(R\) an unsigned readable label \((x,z)\) must have \(z_i=0\) whenever \(x_i=0\); on \(F\) it must have \(x_i=0\). A profile \(\xi\in\mathbb F_2^R\) chooses \(X\) or \(Y\), so on these sites it imposes \(z_i=\xi_i x_i\). At fixed-axis sites it does not constrain \(z_i\).

Define a **key** to be \(h=(x_R,z_F)\). It gives the active equatorial support \(S=\operatorname{supp}(x_R)\), together with the occupied fixed-axis sites. If \(F\) is empty this is simply the \(X\)-support. For any fixed key, the readable labels in \(G^\perp\) have \(z_{R\setminus S}=0\), and their possible \(z_S\)'s form an affine binary space \(T_h\) (possibly empty). To find it, solve the linear equations specifying \(G^\perp\) and the fixed key/zero coordinates. The profiles on which a nonempty key is present form the affine cylinder
\[
                       C_h=\{\xi:\xi|_S\in T_h\}.
\]
For a partial profile \(Q\), its intersection size with this cylinder is found by adjoining the fixed restrictions of \(Q\) to the affine equations and taking \(2^{|R|-\mathrm{rank}}\) for the combined system on \(\mathbb F_2^R\), or zero if it is inconsistent.

Crucially, at one full profile there is **exactly one** readable label per present key: every remaining \(z_i\) on \(S\) is already specified by that profile. Thus for a uniform record the occupancy count is still exactly \(2^k\) **after grouping by keys**, by the [axis-centralizer identity](FactorReadablePauliInventory.md). Replace the subcubes in the earlier inventory algorithm by the affine cylinders \(C_h\), with their exact sizes. On any prefix subtract the sum of already-known cylinder sizes from \(2^k|Q|\). A positive deficit can be followed by binary splitting down to a profile with a missing key. At that profile Gaussian elimination gives \(G^\perp\cap D_\xi\), and the key map is injective there. To recover a fresh key, express the already-known keys active at that profile in this basis and choose a missing basis-coordinate string by exact prefix counts. Add its affine cylinder and continue. A zero whole-space deficit proves completion. Stop at any count budget by producing one more distinct true key.

This gives total deterministic time polynomial in \(n+M\), where \(M\) is the actual number of keys, and does not enumerate their individual labels. In the uniform case \(M\ge2^k\) because all \(2^k\) labels at one profile use distinct keys. An exact inventory in a nonuniform instance can also use a separately supplied complete list of grouped normalization fibres, with the base volume adjusted by the multiplicity in the [preceding note](FactorReadablePauliInventory.md); no such normalization-list algorithm is asserted here.

For a given logical coset \(O+G\), restrict the \(z_S\) fibre further by that linear coset equation. This just changes the affine space; for a full output density there are at most \(4^k\) cosets to check, and \(4^k\le M^2\). For a target Pauli alone at fixed \(k\), the [affine-span query](FactorReadablePauliInventory.md) can instead be run **on keys**: project the actual witness before adding it, start the outer difference space at the projection of \(G\), and pull each queried linear form back along the key map. The same single additional parity constraint implements each query. It finds the exact projected affine hull and can enumerate its candidate keys if its dimension is \(O(\log n)\), regardless of the affine rank of the full \(X/Y\) words or the other cosets' support counts.

## 2. One fibre, two exact character bases

Fix one observable \(O\), one record character, and one key in its coset. Write the allowed \(z_S\)'s as \(z_0+K\), with \(d=\dim K\), \(s=|S|\). Here \(K\) is the subspace of pure-\(Z\) stabilizer differences supported in \(S\), since both \(x_R\) and \(z_F\) of the key are fixed. Keep the ordered Pauli convention \(X^xZ^z\) with a scalar phase. Along this fibre the ordered phase is a reference scalar times a sign character of \(K\): multiplying on the right by a pure-\(Z\) term changes only the \(Z\) label and its own stabilizer sign/record character. The fixed-axis expectations of the key are a known common sign. Combine these fixed factors into \(\gamma\), a Pauli phase in \(\{1,-1,i,-i\}\) of modulus one, and write the character as \((-1)^{\ell(v)}\) for \(v\in K\).

For \(\lvert +_{\theta_i}\rangle=(\lvert0\rangle+e^{i\theta_i}\lvert1\rangle)/\sqrt2\) the two active factors for the ordered word are \(\cos\theta_i\) and \(-i\sin\theta_i\). Thus this key contributes the exact block
\[
       B=\gamma\sum_{v\in K}(-1)^{\ell(v)}
              \prod_{i\in S}
                \begin{cases}
                   \cos\theta_i,&(z_0+v)_i=0,\\
                   -i\sin\theta_i,&(z_0+v)_i=1 .
                \end{cases}
              \tag{1}
\]
For a uniform record this is already at the conditional expectation's unit normalization: the projector factor cancels the exactly known record probability. The \(d\)-dimensional character sum is one way to evaluate it.

There is an exact dual way. Since \(-i\sin\theta=(e^{-i\theta}-e^{i\theta})/2\), choose \(t_i=0\) for exponent \(+\theta_i\), and \(t_i=1\) for \(-\theta_i\). The coefficient sum over \(v\) vanishes unless the character \((\boldsymbol1+t)\cdot v\) equals \(\ell(v)\) on \(K\). Hence
\[
 B=\gamma\,2^{d-s}
    \sum_{\substack{t\in\mathbb F_2^S:\\
                   (\boldsymbol1+t)\cdot v=\ell(v)\ (\forall v\in K)}}
       (-1)^{(\boldsymbol1+t)\cdot z_0}
       \exp\!\left(i\sum_{i\in S}(-1)^{t_i}\theta_i\right).
                 \tag{2}
\]
The exponent-sign patterns form an affine subspace of dimension \(s-d\). In particular a readable key is not silently discarded through cancellation across the entire formal angle family: its block is either absent or has exactly \(2^{s-d}\) nonzero Laurent coefficients of magnitude \(2^{d-s}\). At particular angles the numerical block can still be zero. For arbitrary fixed-alphabet algebraic angles one may enumerate the smaller side of (1) or (2).

## 3. At the standard T grid both sides are exactly tractable

Let every non-Pauli resource angle be an odd multiple of \(\pi/4\) (Pauli angles can be put among the fixed axes). Then the product in (1) is a sign times \(2^{-s/2}\) times \(i^{\sum_i c_i (z_0+v)_i}\), with an integer coefficient \(c_i\) per occupied site. The sine/cosine sign ratio contributes \(c_i=1\) or \(3\) modulo four. The character \((-1)^{\ell(v)}\) adds a linear phase with coefficient two. Parameterize \(v\) by binary affine coordinates. An XOR bit expanded over the integers, modulo four, is a linear form plus an even-coefficient quadratic form; every higher degree vanishes. Therefore the entire block, even with exponentially many terms on **both** sides, is one Clifford quadratic Gauss sum times an explicit dyadic normalization.

For completeness a sum of \(i^{q(u)}\), with \(q\) a linear-plus-even-cross-coefficient quadratic polynomial modulo four in binary \(u\), can be evaluated by elementary elimination. If a variable has odd linear coefficient \(a\), its sum gives
\[
           1+i^a(-1)^{L(u)}=(1+i^a)i^{-a L(u)}
\]
where \(L\) is a binary linear form on the rest. Substitution still leaves a quadratic phase modulo four. If all linear coefficients are even, factor out the constant phase and sum one variable in the remaining binary quadratic sign; it enforces the single binary affine equation making its coefficient zero and gives a factor two. Eliminate that linear equation or return zero if it is inconsistent. Repeating uses polynomial bit time, with magnitudes and denominators of polynomial bit length in the fixed field generated by \(i,\sqrt2\). This is the standard quadratic character-sum computation, not an assumption of coherent cancellation being easy for arbitrary phase degrees.

Combining exact per-key evaluation with the inventory gives a polynomial-bit algorithm in \(n+M\) for uniform receivers at the T grid, including the full conditional Pauli table and density. For a single fixed-\(k\) observable it gives a separate polynomial bound when the **discovered key affine rank** is \(O(\log n)\). The detector and the contraction costs are both explicit. Neither condition makes any use of quantum sample access.

## 4. Examples and prior work

**The word/keys distinction can be exponential.** On \(n\) equatorial resources, take the record generated by \(Z_iZ_{i+1}\) for \(1\le i<n\). It is uniform: every nonidentity record word has a pure \(Z\) position. It retains one qubit, and the readable centralizer has \(2^n+1\) words: the identity and all \(X/Y\) strings with full \(X\)-support. There are only two keys. The logical \(X\)-expectation at the positive record is \(\cos(\sum_i\theta_i)\), obtained from the even-\(Z\) fibre, with an analogous sine in the odd fibre. The dual side has just two terms for these full-support fibres.

**The key sparsity condition does not hold in general.** Take the graph-Pauli generators \(X_i\prod_{j\sim i}Z_j\) for a path on \(n\) sites, but omit the generator of the last vertex from the record. A nonempty support of a path generator product with no pure-\(Z\) position must contain both endpoints, since just outside its first or last selected position there would otherwise be an odd neighbor. Thus this one-output record is uniform. Every support obtained by removing any subset of the even-indexed internal positions from the full path gives a readable centralizer word, already in one logical coset. The omitted positions are pairwise nonadjacent, so each sees both neighbors selected. This supplies exponentially many distinct keys at fixed \(k=1\), even though that particular chart has other efficient path-transfer methods.

The underlying [stabilizer quadratic forms](https://arxiv.org/abs/quant-ph/0304125) and [tableau evaluation](https://arxiv.org/abs/quant-ph/0406196) are standard. This result uses that algebra to sum each actual physical support fibre, and replaces the previous word inventory by affine-cylinder volume so the fibres can be found without enumerating the \(X/Y\) words. It does not follow just from knowing that some representation is sparse. The remaining compilation question is whether unrelativized BQP's constant decision gap can generally be preserved while obtaining polynomially many discoverable keys or an equally effective substitute; no such compilation is proved here.

Run \(\texttt{python3 verify_factor_support_fibre_inventory.py}\) for exact smoke tests comparing grouped volume against full Pauli lists, direct and eliminated Gaussian sums, and Laurent coefficient fusion.
