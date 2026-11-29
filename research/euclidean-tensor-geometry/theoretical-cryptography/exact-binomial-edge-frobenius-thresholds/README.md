# Exact Frobenius thresholds of cycle-and-branch binomial edge ideals

For an explicit planar subcubic graph family, we compute every finite Frobenius threshold statistic and hence the ambient F-pure threshold. For each fixed family member with parameter at least three, the characteristic-zero threshold agrees in some infinite prime classes and differs in other infinite prime classes. The proof isolates the first-digit cancellation in a directed cycle and constructs a matching no-carry witness at every depth.

A second exact calculation proves the every-characteristic numerical suggestion in Adam LaClair's Example 6.3. It also determines the finite statistic in characteristic two, where the printed half-power choice does not apply.

These are ambient ideal invariants, not quotient F-purity or diagonal F-thresholds. The result does not claim a threshold formula for arbitrary graphs.

## Replay

- `python3 verify_cycles.py`: raw monomial expansion compared with the cyclic Newton identity and the first-digit obstruction.
- `python3 verify_graph_flows.py`: full graph witnesses via incidence constraints; exact finite upper relaxations; the printed graph.
- Compare the output with `RESULTS.txt`; check file identity with `sha256sum -c SHA256SUMS`.
