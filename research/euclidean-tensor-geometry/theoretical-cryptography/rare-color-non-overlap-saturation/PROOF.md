# Rare-color saturation and microscopic deletion rigidity

Let a fixed alphabet be \(F=\{0,1,\ldots,r\}\). Independent letters have probabilities \(p_{i,n}\), with \(n p_{i,n}\to c_i\ge0\) for \(i\ge1\), and \(p_{0,n}=1-\sum_{i\ge1}p_{i,n}\). Let \(M_n\) be the maximum mass of a length-\(n\) non-overlapping code, including self-overlap prohibition. Then
\[
 \limsup_{n\to\infty} nM_n=1/e
 \quad\Longleftrightarrow\quad
 \sum_{i\in J}c_i=1\ \hbox{for some }J\subseteq\{1,\ldots,r\}.
\]
In that case \(nM_n\to1/e\). If there is no such subset, the limsup is strictly below \(1/e\). Moreover, if \(\mathcal C_n\) is any sequence of non-overlapping codes with \(n\Pr(\mathcal C_n)\to1/e\), then
\[
 \min_{\substack{J\subseteq\{1,\dots,r\}\\\sum_{i\in J}c_i=1\\
                    \epsilon\in\{\mathrm{id},\mathrm{reverse}\}}}
       \Pr\bigl(\mathcal C_n\mathbin{\triangle}\epsilon((F\setminus J)^{n-1}J)\bigr)
        =o(1/n).
\]
Here \(F\) is the full alphabet and \(\triangle\) denotes symmetric difference. In binary the finite-intensity mass profile touches \(1/e\) only at \(c=1\); the regime where \(np\to\infty\) is not part of this statement.

## Weighted partition identity and its overflow

Use the nested partition theorem of Stanovnik–Moškon–Mraz, *In search of maximum non-overlapping codes*, DCC 92 (2024), Theorem 3 and Proposition 7 (and unique splitting, Theorem 6); see also Chee, arXiv:2611.28776v2, Proposition II.2. An inclusion-maximal non-overlapping code is \(W_n\) from \(W_1\) equal to the alphabet and successive disjoint splits \(W_j=L_j\sqcup R_j\) for \(1\le j<n\), with \(W_j=\bigsqcup_{i=1}^{j-1}L_i R_{j-i}\) for \(2\le j\le n\). A maximum probability code can be extended to an inclusion-maximal one without loss, since all weights are nonnegative. After reversal we may take \(0\in L_1\). In fact swapping \(L_i,R_i\) and reversing all words preserves the construction because the products reverse in order. This orientation can be fixed separately for each n.

Write \(a_j,b_j\) for the mass of \(L_j,R_j\), \(A(z)=\sum_{j<n}a_jz^j\), \(B(z)=\sum_{j<n}b_jz^j\), and \(\mu=\Pr(W_n)\). IID multiplicativity and disjointness give the weighted form of Chee's overflow identity (with the terminal coefficient of the right polynomial separated),
\[
 (1-A(z))(1-B(z))=1-z+\mu z^n+E(z),\qquad
 E(z)=\sum_{\substack{i,j<n\\i+j>n}}a_i b_j z^{i+j}.
\]
When \(\mu>0\), the smaller positive root \(\rho\) of \(1-A,1-B\) is strictly greater than 1 since the displayed right side is positive at \(0\le z\le1\); it is at most \(1/a_1\). The same conclusion holds if \(B=0\) by ignoring that factor, though then \(\mu=0\). Both \(A(1),B(1)<1\). With \(\lambda_n=\frac1n(1-1/n)^{n-1}\),
\[
 \mu=\frac{\rho-1-E(\rho)}{\rho^n}\le\lambda_n-\frac{E(1)}{\rho^n}.
\]
This proves the familiar upper bound, and retains its signed overflow defect. Along any subsequence where \(n\mu\to1/e\), \(a_1=1-O(1/n)\) and \(\rho^n=O(1)\), so \(nE(1)\to0\).

## Overflow forces microscopic heavy-side departures

Take a putatively saturating subsequence and pass to a further subsequence where the first split is fixed. Let \(I\) be the set of rare letters in \(R_1\), \(s=\sum_{i\in I}p_{i,n}\), \(C_I=\sum_{i\in I}c_i\), and \(b=a_1=1-s\). Normalize \(\alpha_j=a_j/b^j,\ \beta_j=b_j/b^j\) for \(j<n\), and define \(\alpha_n=0,\beta_n=\mu/b^n\). Then \(\alpha_1=1,\ \beta_1=s/b\), and with constants allowed to depend on the fixed intensities,
\[
 \sum_{j=2}^n\alpha_j\le b^{-n}s=O(1/n),\qquad
 \beta_j=\beta_{j-1}-\alpha_j+\sum_{i=2}^{j-1}\alpha_i\beta_{j-i}\quad(2\le j\le n).
\]
The sum bound follows from \(A(1)<1\). Dropping the negative term gives \(\max_j\beta_j=O(1/n)\) by comparison with growth by \(1+O(1/n)\) each step. It also gives \(\beta_j-\beta_{j-1}\le O(n^{-2})\) uniformly. Since \(\beta_n\ge\kappa/n\) for some \(\kappa>0\) along the chosen subsequence, all \(\beta_i\) for \(n-\eta n\le i<n\) are at least \(\kappa/(2n)\) for fixed sufficiently small \(\eta>0\). The same lower order holds for \(b_i\) because \(b^n\) stays bounded below. Hence for every fixed \(\delta>0\), overflow \(E(1)\) contains every product \(a_j b_i\) with \(j\ge\delta n\) and \(i\) in a terminal window of length \(\min(\eta,\delta/2)n+O(1)\). The sum of the \(b_i\) there is bounded below by a positive constant. Therefore
\[
 n\sum_{j\ge\delta n}^{n-1}a_j=o(1),\qquad
 n\sum_{j\ge\delta n}^{n-1}\alpha_j=o(1).
\]
Choose a diagonal cutoff \(m=m_n\to\infty\), \(m/n\to0\) with \(n\sum_{j>m}\alpha_j=o(1)\). For example apply the preceding bound to \(\delta=1/k\) for successive \(k\), ramp \(k=k(n)\) arbitrarily slowly, and take \(m=\lceil n/k(n)\rceil\ge\sqrt n\).

## Microscopic bulk is a whole-color deletion

Every word in \(W_j\) for \(j\ge2\) ends with a letter from \(R_1\), by induction on the right factor in its unique split. Thus the words with exactly one rare letter in \(W_j\) are of the form \(0^{j-1} i\), \(i\in I\). Such a word can only be formed by \(0\in L_1\) followed by the corresponding word in \(R_{j-1}\): any left factor of length at least 2 already ends in a rare \(I\) letter, and the right factor ends in another. Thus each pure color persists one stage at a time until it is first sent to the heavy side \(L_j\), and then never returns. It is sent only as an entire word. For \(j\le m=o(n)\), its normalized mass \(p_{i,n}p_{0,n}^{j-1}/b^j=p_{i,n}(1+o(1))\) uniformly.

Write \(\alpha_j^*,\beta_j^*\) for the normalized masses of the parts with at least two rare letters. Such a word at stage \(j\) is formed either by \(0\) followed by an already non-pure word, by an additional rare letter of \(L_1\) followed by a word from \(R_{j-1}\), or by a composite left factor. Since \(p_{0,n}/b\le1\), \(\Pr(L_1\setminus\{0\})=O(1/n)\), and the two tail sums are as above, this gives
\[
 \alpha_j^*+\beta_j^*
 \le \beta_{j-1}^*+\frac{\Pr(L_1\setminus\{0\})}{b}\beta_{j-1}
                       +\sum_{i=2}^{j-1}\alpha_i\beta_{j-i}
 \le \beta_{j-1}^*+O(n^{-2}).
\]
No word in \(W_j\) is all common. Starting with \(\beta_1^*=0\) and summing up to \(m\), we get \(n\sum_{j\le m}\alpha_j^*=O(m/n)=o(1)\). Pass to a further subsequence fixing the set \(J_0\subseteq I\) of pure colors captured at some stage \(2,\ldots,m\). Then
\[
 n\sum_{j=2}^m\alpha_j\longrightarrow \alpha=\sum_{i\in J_0}c_i.
\]

## Effective count after the microscopic block

Set \(x_j=n\beta_j\), \(d_i=n\alpha_i\) for \(i\ge2\). They obey
\[
 x_j=x_{j-1}-d_j+\frac1n\sum_{i=2}^{j-1}d_i x_{j-i}.
\]
Here the \(x_j\) and total \(\sum_i d_i\) are uniformly bounded, \(x_1\to C_I\), and \(\sum_{i>m}d_i=o(1)\), \(\sum_{i\le m}d_i\to\alpha\). Summing the recurrence through \(m\) gives \(x_m=C_I-\alpha+o(1)\), since the convolution drift over \(m=o(n)\) steps is \(O(m/n)\). From \(m\) to \(2m\) the total variation is \(O(m/n)+\sum_{i>m}d_i=o(1)\). For any \(j>2m\), the same bound compares all \(x_{j-i}\) with \(x_{j-1}\) for \(i\le m\), because the entire interval of comparison is after \(m\) and has length at most \(m\). Thus uniformly for \(j>2m\),
\[
 x_j=(1+\alpha/n)x_{j-1}-d_j+o(1/n).
\]
The sum of all remaining \(d_j\) is \(o(1)\). Iteration and \((1+\alpha/n)^{n-2m}\to e^\alpha\) give \(x_n\to(C_I-\alpha)e^\alpha\). Consequently
\[
 n\mu=b^nx_n \longrightarrow
 (C_I-\alpha)e^{-(C_I-\alpha)}.
\]
The exponent is the total intensity of the surviving color set \(I\setminus J_0\). If the limit is \(1/e\), that intensity is precisely 1, since \(u e^{-u}\) has its unique maximum at \(u=1\) for \(u\ge0\). Conversely if a subset \(J\) has intensity 1, then the code \(A^{n-1}J\) with \(A\) the complementary letters is non-overlapping and has mass \((1-\Pr(J))^{n-1}\Pr(J)\sim1/(en)\). The universal upper bound closes the theorem.

## Stability in probability of the actual code

Consider now any code sequence tending to saturation and extend to inclusion-maximal codes as before. The weight of the extra words is at most \(\lambda_n-\mu(\mathcal C_n)=o(1/n)\). Along a subsequence with fixed first split, orientation and microscopic capture set, write \(S=I\setminus J_0\) for the surviving colors, of total intensity 1. We prove that the maximal code differs in mass \(o(1/n)\) from the one-block code with terminal set \(S\); this suffices for the original code as well.

First, restrict the right-part mass to words with last color in \(J_0\), writing \(\beta_j^{J_0}\) for its normalization. Define \(\beta_n^{J_0}\) from the analogous part of the final code. In each concatenation \(L_i R_{j-i}\) the right factor determines the last letter. Thus for \(j>m\) this sequence obeys the same recurrence inequality after dropping the nonnegative normalized weight of the left part with that terminal color:
\[
 \beta_j^{J_0}\le \beta_{j-1}^{J_0}+
                    \sum_{i=2}^{j-1}\alpha_i\beta_{j-i}^{J_0}.
\]
At time \(m\), no pure captured color remains in \(R_m\); its non-pure normalized mass is at most \(O(m/n^2)\) by the preceding telescoping inequality. For \(k>m\), sum the displayed recurrence from \(m+1\) to \(k\), splitting right indices \(j-i\) before and after \(m\). The total from \(j-i<m\) is \(O(m/n^2)\) because there are at most \(m\) such right indices, each weight \(O(1/n)\), multiplied by total \(\sum_{i\ge2}\alpha_i=O(1/n)\). The rest is bounded by \((O(1)/n)\sum_{h=m}^{k-1}\beta_h^{J_0}\). Discrete Gronwall gives \(\beta_n^{J_0}=O(m/n^2)=o(1/n)\). All terminal colors of \(W_n\) are in \(I\); therefore with error \(o(1/n)\) its terminal color lies in \(S\).

Secondly, denote by \(\alpha_i^{\mathrm{bad}}\) the normalized mass of words in \(L_i\) that contain any color in \(S\). Then
\(\sum_i\alpha_i^{\mathrm{bad}}=o(1/n)\): none is in \(L_1\), none at \(2\le i\le m\) can be pure by the definition of the captured set, and the total non-pure early mass and total late mass were shown to be \(o(1/n)\). Every word in \(W_n\) can be represented as a concatenation of left blocks followed by a single \(R_1\)-letter, by recursively splitting the right factor. An interior \(S\)-letter requires at least one bad left block. Let \(G_k\) be the summed normalized weight of all ordered lists of left blocks with total length \(k\), including \(G_0=1\). The recurrence \(G_k=\sum_{i\le k}\alpha_i G_{k-i}\), with \(\alpha_1=1\), gives \(G_k\le(1+O(1/n))^k=O(1)\) for \(k\le n\). Marking a bad block and allowing arbitrary lists of left blocks before and after it bounds the normalized total weight of words with an interior \(S\)-letter by
\[
 \beta_1\sum_i\alpha_i^{\mathrm{bad}}
             \sum_{t=0}^{n-i-1}G_tG_{n-i-1-t}
    \le O(1)\sum_i\alpha_i^{\mathrm{bad}}=o(1/n),
\]
using \(\beta_1=O(1/n)\). Allowing extra lists or several marked occurrences only overcounts. Returning to the unnormalized law multiplies by \(b^n\le1\).

Hence all but \(o(1/n)\) of the code's mass lies in \(T=(F\setminus S)^{n-1}S\). Because \(\Pr(T)\sim1/(en)\) and the code has the same asymptotic mass, its symmetric difference from \(T\) has mass \(o(1/n)\). To obtain the conclusion for the full sequence rather than the selected subsequence, a violating subsequence would admit a further subsequence on which the same selection and proof work, which is impossible. The minimum ranges over a finite set of possible \(S\)'s and both orientations. Conversely closeness at this scale to any such one-block code implies saturation by its mass. In binary a critical one-block code contains exactly one word, so eventual agreement follows as well for any saturating code sequence.

## The scalar real relaxation does not enforce the criterion

Fix \(c>1\) and take a binary source with \(p=c/n\) and \(b=1-p\). In the real coefficient relaxation with \(L_1\) weight \(b\) and \(R_1\) weight \(p\), set \(\alpha_2=(c-1)/n\), \(\alpha_i=0\) for \(i\ge3\), in the normalization above. Then \(\beta_2=p/b-\alpha_2>0\), and every subsequent \(\beta_j\) is nonnegative by \(\beta_j=\beta_{j-1}+\alpha_2\beta_{j-2}\). All coefficient constraints of the relaxation hold, including \(\alpha_2\le\alpha_2+\beta_2\). The microscopic recursion calculation gives \(n b^n\beta_n\to1/e\), because the removed mass in \(n\alpha_2\) is \(c-1\) and the effective surviving intensity is 1. Yet at stage 2 a binary partition has exactly one available word, whose normalized weight is \(p/b\); it cannot remove a strict fraction of it. The discrete theorem forbids saturation for this \(c\) in the actual binary problem. Thus continuous coefficient relaxation at the same first split does not imply the saturation criterion.

The result is an asymptotic rigidity theorem; neither the weighted nested-partition identity nor Chee's finite equality case is claimed new. The latter does not by itself exclude nonattaining arrays at every length becoming asymptotically tight. The added part is concentrated overflow, exact whole-color microscopic deletion, and the effective exponential growth.
