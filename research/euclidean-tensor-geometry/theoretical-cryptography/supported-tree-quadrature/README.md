# Supported moment quadrature of finite tree laws

See [PROOF.md](PROOF.md) for the exact model, algorithm, proof and bit
bounds. The method keeps only legally reachable atoms while matching
all prescribed fixed-order moments. In the same pass it certifies a
Wasserstein error relative to the observation's own centered moment.

Replay with Python 3 standard library only:

```sh
sha256sum -c SHA256SUMS
python3 verify_conditional_quadrature.py
python3 verify_scalar_witnesses.py
```

[RESULTS.md](RESULTS.md) records finite checks; [UPSTREAM.md](UPSTREAM.md)
separates the prior cubature and martingale methods from our
conditional tree construction. The weights in the small output law
are quadrature weights, not necessarily the true atom frequencies.
The certificate is the explicit coupling cost, not asserted optimal.
