# Rare-letter activation for non-overlapping binary codes

Maximize the probability of a non-overlapping set of binary words of length n under independent letters with probability p of a 1. For all sufficiently large n, the one-word code consisting of a single 1 followed by zeros is optimal exactly up to odds \(1/\lfloor(n-1)/2\rfloor\). In the scale \(np\to c\), its mass is asymptotically optimal up to \(c=2\). In the first right-hand window the optimum divided by the singleton mass is \(e^{c/2-1}\). When \(p_n\to0\) but \(np_n\to\infty\), explicit marker codes reach the different sharp limit \(nM_n(p_n)\to1/e\).

The comparison works by reversing the internal gaps to obtain a weighted prefix-antichain constraint; at a balanced cut it is exact. The unrestricted probability optimum, the exact finite first threshold, and the local continuum formula are kept separate. For all finite intensities, an exact real gap-family variational profile has explicit \(O(1/n)\) grid error on compact intensity intervals. No closed evaluation outside the first window or result for uniform binary weights is claimed.

Read [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.txt](RESULTS.txt). The four checks are finite reproduction only and use the Python 3 standard library.
