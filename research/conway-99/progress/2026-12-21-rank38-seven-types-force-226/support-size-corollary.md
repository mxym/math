# If 226 is absent, at least eight selected types are necessary

Zhang, Yongxian

Assume rank 38 and no actual 018 or 026, with no restriction on the support size. The earlier graph-wide implications force 016, 127 and 337. If 226 is absent, consider the six other auxiliary labels `020,024,121,125,228,230`.

The [earlier seven-support certificate package](../2026-12-21-rank38-seven-supports/README.md) forbids the simultaneous absence of 226 and each of these twelve pairs, with no premise that any of the other auxiliary types is present:

- 020 with any of 024, 121, 125, 228, 230;
- 024 with any of 121, 125, 228, 230;
- 121 with any of 125, 228, 230.

The three new lower bounds in [this directory](README.md) cover the other pairs, namely 125/228, 125/230 and 228/230. Together these are all 15 pairs. Thus if 226 is absent at most one of the six auxiliary labels is absent, and the three forced labels plus at least five auxiliary labels give at least eight actual selected types. This does not forbid the absence of 226 at support size eight or larger.


## Complete downward consequence

The eight triples not excluded are
```
020 024 228   020 125 228   024 121 228   024 121 230
024 228 230   121 125 228   121 228 230   125 228 230
```
Every triple of absent auxiliary labels in a hypothetical graph must occur on this list, because all our ruled-out triples are contradictions under the three absences alone. Checking the four-subsets of the seven auxiliary labels `020 024 121 125 226 228 230` gives only one with all its triples on the list, `024 121 228 230`. No five-subset can have that property. Hence the no018/no026 branch has at least six selected types, and the only remaining exactly-six support is `016 020 125 127 226 337`. This counts possible palettes, not actual graphs, and does not assert that the six-type support is realizable.
