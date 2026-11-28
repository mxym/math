# Graph-directed exact observation

An exact criterion for finite memory with expanding, neutral and contracting blocks, permitting neutral Jordan blocks. The obstructions are a visible neutral direction and an infinite orbit of rational envelopes of noncontracting kernel directions. Plain kernels can move infinitely even in the regular case.

A polynomial-size list of actual suffixes encodes the stabilizer. With algebraically encoded splittings the decision is coNP for arbitrary rank and P for bounded effective dimension/codimension; it does not list the DFA or find a splitting. See PROOF.md and UPSTREAM.md.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_transport.py
python3 -B verify_quotients.py
```
