# Typical and unique star-binary expansions (Erdős #261)

Research note, 1 December 2026. Author checked.

For a binary sequence \(\epsilon=(\epsilon_n)_{n\ge1}\), put
\[
             \Phi(\epsilon)=\sum_{n\ge1}\frac{n\epsilon_n}{2^n}.
\]
For \(x\in[0,2]\), let \(\mathcal F(x)=\{\epsilon:\Phi(\epsilon)=x\}\), equipped with the binary prefix metric \(d(\epsilon,\epsilon')=2^{-i}\) when \(i\) is the first differing index. Three different notions of size have the following behavior.

1. For Lebesgue-almost every \(x\in(0,2)\), the fiber \(\mathcal F(x)\) is homeomorphic to Cantor space. In fact this holds on a dense \(G_\delta\) subset of \((0,2)\) of full measure.
2. For every \(x\in[0,2]\), if \(A_N(x)\) counts the length-\(N\) prefixes of sequences in the fiber, then
   \[
      \log A_N(x)
          \le \bigl((\log 2)^2+o(1)\bigr)\frac{N}{\log N},   \tag{1}
   \]
   where the \(o(1)\) is uniform in \(x\) and \(\log\) denotes the natural logarithm. Thus every fiber has upper box dimension zero in this metric, even when it has continuum cardinality.
3. The set of real numbers \(x\) having exactly one expansion has Lebesgue measure zero but Hausdorff dimension one in the ordinary real metric.

The weights and greedy rule are those of [Borwein–Loring (1990)](https://www.cecm.sfu.ca/~pborwein/PAPERS/P46.pdf), who studied the possible numbers of expansions, exhibited a dense set of irrational \(x\) with continuum fibers (Proposition 3(a)), and exhibited uniquely representable rationals (Proposition 5). For comparison, see [Sidorov (2003)](https://research.manchester.ac.uk/en/publications/almost-every-number-has-a-continuum-of-beta-expansions/) for the continuum-fiber phenomenon in fixed noninteger bases and [Głąb–Marchwicki (2020)](https://arxiv.org/abs/1911.01206) for the general representation count of subsums of an absolutely convergent series. The argument below concerns the changing relative overlap for the particular weights \(n2^{-n}\). The almost-everywhere theorem does **not** settle whether a rational \(x\) has continuum many expansions, as asked in [Erdős #261](https://www.erdosproblems.com/261); it also does not settle the separate question of a finite nontrivial expansion of \(n/2^n\) for every \(n\).

## 1. Feasible prefixes and the overlap

Write \(w_n=n2^{-n}\), \(R_n=\sum_{j>n}w_j=(n+2)2^{-n}\), and let \(s(w)\) be the sum specified by a finite word \(w\) of length \(n\). The possible remainders after \(w\) are exactly \([0,R_n]\): the two child intervals \([0,R_{n+1}]\) and \(w_{n+1}+[0,R_{n+1}]\) cover \([0,R_n]\), since \(w_{n+1}\le R_{n+1}\), and choosing a child successively leaves a remainder tending to zero. In particular the feasible set for the word is the interval \(I_w=[s(w),s(w)+R_n]\).

For a feasible word, put \(r_n=2^n(x-s(w))\in[0,n+2]\). The two possible next digits are both feasible precisely when
\[
                r_n\in B_n:=[(n+1)/2,(n+3)/2].             \tag{2}
\]
The greedy continuation uses digit \(1\) when \(2r_n\ge n+1\) and \(0\) otherwise. Its update is
\[
        r_{n+1}=2r_n-(n+1)\mathbf1_{\{2r_n\ge n+1\}}.       \tag{3}
\]
The core \(0\le r_n<n\) is forward invariant for \(n\ge1\): with digit zero the bound follows from the threshold, and with digit one \(r_{n+1}<n-1\). From any feasible starting value \(r_n<n+2\), the greedy orbit enters this core in finitely many steps. Indeed, as long as \(r_j\ge j\) for \(j\ge1\), it chooses digit one, and the positive deficit \(j+2-r_j\) doubles at each step; it cannot stay at most two forever. The sole upper endpoint \(r_n=n+2\) has the all-ones tail and will not affect any measure statement. Small indices can always be passed first by choosing feasible greedy digits.

## 2. A conditional hit of the overlap

Fix a starting time \(n\ge4\) and a unit interval \((a,a+1)\subset [0,n)\), with \(a\) an integer. Suppose \(r_n\) is uniform on that interval. Put
\[
                         L_n=\lceil \log_2(2n+4)\rceil.
\]
For all sufficiently large \(n\), with probability at least \(c/n\) for an absolute \(c>0\), its greedy orbit visits the interior of \(B_i\) at some \(n\le i<n+L_n\).

To see this, follow the image of the whole unit interval until it has a positive-length intersection with \(B_i\). Before that first intersection, the interval cannot cross the threshold \((i+1)/2\) in its interior, since immediately to the right of the threshold lies the interior of \(B_i\). Each intervening update is therefore affine with slope two and integer translation, except for irrelevant endpoints. At time \(n+t\) the image is an interval with integer endpoints of length \(2^t\), still inside the core. There must be a positive-length intersection before \(t=L_n\), since otherwise this interval would have length \(2^{L_n}>n+L_n\), larger than the entire core there. Both endpoints of \(B_i\) are integers or half-integers, so a positive-length intersection with the integer-ended image interval has length at least \(1/2\). Its preimage has length at least \(2^{-t}/2\ge2^{-L_n}\ge c/n\), which proves the claim.

For the infinite continuation, take Lebesgue measure on an initial unit interval at any core time and let \(\mathscr D_j\) be the information in the first \(j\) ordinary binary digits of its fractional part. Conditional on \(\mathscr D_j\), the state at time \(n+j\) is uniform on one interval of length one with integer endpoints. One can prove this inductively: the current interval is split into two half-intervals by the next ordinary digit, and on the interior of each such half-interval (3) is affine, since its threshold is a half-integer. The event of being in the interior of the overlap at a given time is likewise determined, up to dyadic endpoints, by the ordinary digits through one step later because both endpoints of the overlap are half-integers.

Use consecutive blocks of times \(n_0,n_1,\ldots\) with \(n_{j+1}=n_j+L_{n_j}\). The event of a hit during block \(j\) is measurable by the end of that block. Conditional on ordinary digits read before it, its probability is at least \(c/n_j\). Moreover,
\[
 \sum_j\frac1{n_j}=\infty:
 \qquad
 \int_{n_j}^{n_{j+1}}\frac{du}{u\log u}
         \le \frac{L_{n_j}}{n_j\log n_j}
         \ll \frac1{n_j}.
\]
By iterating the conditional bound, the probability of no hits from block \(J\) to block \(K\) is at most \(\prod_{j=J}^K(1-c/n_j)\), tending to zero for each \(J\). Thus almost every starting point in this unit interval has infinitely many interior hits.

It follows that for any fixed feasible word \(w\), for almost every \(x\in I_w\) the greedy continuation after \(w\) has infinitely many interior hits. Here is a justification of the transfer from the core: omit the upper endpoint of \(I_w\); every other starting point enters the core after a finite greedy continuation. There are countably many finite continuations. At each possible entry index, the preceding result gives a null bad set on each integer unit interval, before any restriction to the entry event. Along each fixed finite continuation the transformation from \(x\) to that scaled remainder is affine with nonzero slope, so its inverse image of the corresponding null set is null as well.

There are countably many words \(w\), and the preceding conclusion can be required simultaneously. Then every nonempty prefix cylinder in \(\mathcal F(x)\) has a later feasible descendant with at least two next options, each extendible to an infinite digit sequence. Hence \(\mathcal F(x)\) has no isolated points. It is a nonempty closed subset of compact binary sequence space, so it is perfect and homeomorphic to Cantor space (as a nonempty perfect compact metrizable space with a basis of closed-and-open sets). For nondyadic \(x\), every such digit sequence has infinitely many ones, since every finite subsum is dyadic. Thus the generic result also applies if the representation is required to list an infinite strictly increasing sequence of indices.

To see the dense \(G_\delta\) formulation, for each word \(w\) let \(J_w\) be the union, over all descendant words extending \(w\), of the interiors of the corresponding next overlap intervals in the real \(x\) coordinate. This is open and has full measure in \(I_w\), by the argument just proved, and is therefore dense in \(I_w\). The intersection over all \(w\) of the open dense sets \((\mathbb R\setminus I_w)\cup J_w\), restricted to \((0,2)\), has full measure and gives exactly the needed branching property. Dyadic \(x\) can be omitted, if desired, without losing either property.

## 3. Spacing of splits and the size of one fiber

At a split time \(n\), (2) implies that after the digit one the new remainder is in \([0,2]\), whereas after the digit zero it is within two of the upper endpoint \(n+3\). Reflecting all later digits is the same as reflecting each remainder \(r_i\) to \(i+2-r_i\); (2) is invariant under this reflection. Thus it is enough to consider a child at distance at most two from zero.

From such a child, until the doubling remainder can reach the next lower overlap threshold, digits are forced zeros. At a later time \(i>n\), as long as the relevant early steps have doubled the remainder, it is at most \(2^{i-n}\). In particular all the times \(i\) satisfying \(2^{i-n}<(n+1)/2\) have forced digits, by induction. Therefore any two consecutive splits along one path are separated by at least \(\log_2 n-O(1)\). This bound includes splits at overlap endpoints and is independent of \(x\).

Before time \(N/(\log N)^2\) there are at most \(O(N/(\log N)^2)\) splits on any path. After that time their minimum spacing is \(\log_2 N-O(\log\log N)\). Thus each length-\(N\) root-to-leaf path has at most \((1+o(1))N/\log_2N\) splits, uniformly in \(x\). A finite binary tree with at most \(b\) splits along any root-to-leaf path has at most \(2^b\) leaves: contract vertices with a single child, then apply the usual binary tree height bound. This proves (1). All length-\(N\) cylinders have diameter at most \(2^{-N}\), so the upper box dimension and hence the Hausdorff dimension of the fiber are zero.

## 4. The exceptional set of unique expansions

To bound its Hausdorff dimension below, fix an integer \(R\ge3\) and choose \(n_0>2^{R+3}\). Begin a sequence with zeros through index \(n_0+1\), then concatenate length-\(R\) blocks whose first two digits are \(01\) and whose other \(R-2\) digits are free. Every run in the tail beginning at index \(n_0+2\) has length at most \(R-1\).

For a resulting value \(x\), we have \(x\le R_{n_0+1}<w_{n_0}\). All expansions must therefore omit the terms up to index \(n_0\), whose weights are at least \(w_{n_0}\). If this sequence had a competing expansion, their first differing digit would occur at a split time \(n\ge n_0\) (the digit itself has index \(n+1\)). Starting just after that split, the endpoint estimate of §3 forces the next \(R\) digits to be equal. Indeed \(2^R<(n+1)/2\), so the below-threshold induction there applies, with reflection in the upper case. That run lies entirely in the constrained tail, a contradiction. These real values all have unique expansions.

The family of constrained sequences has dimension \((R-2)/R\) in the prefix metric: the number of full \(k\)-block prefixes is \(2^{k(R-2)}\), and the product measure on the free digits gives each such prefix mass \(2^{-k(R-2)}\), proving the matching lower bound by the mass distribution principle. The restriction of \(\Phi\) to this family has a Lipschitz inverse onto its image. In fact, if \(\epsilon,\epsilon'\) first differ at index \(i\), relabel so that \(\epsilon_i=1,\epsilon'_i=0\). In the worst possible cancellation all later differences would be \(-1\); but among the first \(R\) later positions this is impossible by the tail run bound, saving at least \(w_{i+R}\). Therefore
\[
 \Phi(\epsilon)-\Phi(\epsilon')
       \ge w_i-R_i+w_{i+R}
       =2^{-i}\left((i+R)/2^R-2\right)\ge 2^{-i}.
\]
The real image has Hausdorff dimension at least \((R-2)/R\). Taking arbitrarily large \(R\) gives dimension one for the uniqueness set, whereas §2 shows that this set is null.

As finite consistency checks, the integer-ended interval calculation in §2 was enumerated over all \(320{,}394\) pairs \((n,a)\) with \(4\le n\le800\) and \(0\le a<n\); the first positive-length intersection occurred by \(t=9\). The split-gap inequality in §3 was also checked by exact dyadic residuals through 19 levels for \(x=m/2^k\) with \(1\le k\le9\) and \(0<m<2^{k+1}\). These checks are not used in the proofs.
