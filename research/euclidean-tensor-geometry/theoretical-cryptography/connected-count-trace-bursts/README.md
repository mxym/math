# Connected count fibres give identifiable trace bursts

A finite ordered collection of independent optional bursts emits traces, i.e. words with prescribed commuting letters. Each burst can randomize the order of its letters and correlate that order arbitrarily. If its letter counts are fixed and its active mask is connected in the dependence graph, the full law determines every burst up to adjacent commuting swaps, on any ambient graph. A fully enumerated law is recognized and factored in deterministic polynomial bit time.

[PROOF.md](PROOF.md) gives the theorem, including exact computability, number-field heights, and a contrast with fixed-total-length conditional laws. It does not assume point masses or a common active mask. No general claim is made for disconnected active masks or compressed observations.

Run `sh replay.sh` from this directory. Two finite exact checks illustrate the count-cut and gcd mechanisms; the general statements use the paper proof. See [UPSTREAM.md](UPSTREAM.md) for fixed dependencies and related work.
