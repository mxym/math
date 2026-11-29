# Rare-color saturation rigidity for non-overlapping codes

Take one common symbol and finitely many rare colors, with their respective probabilities asymptotic to \(c_i/n\). The sharp universal probability bound \(1/(en)\) is asymptotically attainable if and only if a subset of the rare intensities sums to 1. Every saturating code is, up to reversal and \(o(1/n)\) probability, a one-block code with such a terminal subset. In binary there is only one saturating finite intensity, \(c=1\).

The proof retains the overflow in the weighted nested-partition identity. Near equality forces resets to microscopic scales, where each pure rare color must be removed entirely or retained. A real-coefficient relaxation that splits this mass fractionally can saturate when actual codes cannot.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md) and [RESULTS.txt](RESULTS.txt). The two standard-library Python scripts are finite consistency checks, not asymptotic proofs.
