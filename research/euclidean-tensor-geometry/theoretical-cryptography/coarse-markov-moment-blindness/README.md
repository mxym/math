# Sharp moment blindness of a binary Markov count

On one fixed strictly positive rational ten-state chain, two full-support
initial laws have different binary count laws at every horizon n, but
agree on the first n-1 moments of the count. The nth moment differs,
as an exact signed binomial formula shows. Thus a horizon-uniform
moment-degree bound fails after a fixed two-colour coarsening even
though two moments suffice on the fully labelled chain.

The proof constructs a signed transfer mode and exposes it exactly
through a binary edge potential. Independent bit noise and a state
lift make every entry of the final transition matrix positive.
See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). No
claim is made about ordered data, the minimum number of hidden states,
or an algorithmic hardness classification.

Run the two finite checks using Python 3 with no external packages:

```sh
python check_positive_state_lift.py
python check_parametric_mode.py
sha256sum -c SHA256SUMS
```
