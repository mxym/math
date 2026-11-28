# Output maps and the cost of changing characteristic

Fix a value table from a product of finite source fields to a target field. This note gives the sharp worst-case number of linear states needed to apply that table to the outputs of weighted word series. Same-characteristic coordinates pay a polynomial cost governed by base-prime digit sums, while active different-characteristic coordinates pay exponential costs. A mixed table can force products of those two costs.

The exact dot-product kernel rank uses independent monomial blocks on the compatible coordinates and anchored projective Fourier blocks on the others. Fixed-size alphabets and linear shift registers realize these kernels as genuine word Hankel submatrices. The argument applies even when the target characteristic divides the size of a multiplicative Fourier block. This is an exact dimension result, not a language-search or cryptographic claim.

See [PROOF.md](PROOF.md) for the full result, [UPSTREAM.md](UPSTREAM.md) for primary references and scope, and [RESULTS.md](RESULTS.md) for exact replays. Python 3 standard library only:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_digit_ranks.py
python3 -B verify_projective_ranks.py
```
