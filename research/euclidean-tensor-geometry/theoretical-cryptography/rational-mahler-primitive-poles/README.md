# Primitive-pole modules for rational additive dilation

Rational forcing terms can have poles, and Frobenius can give them arbitrarily high orders. This dossier shows that only finitely many pole locations and finitely many orders with the characteristic-prime factors removed are needed. On these finite modules it determines every operator relation, hence the complete algebraic relation ideal and a rational or finite separable field presentation.

[PROOF.md](PROOF.md) gives the scope and bit bounds, including binary radix and prime and compact rational witnesses. [UPSTREAM.md](UPSTREAM.md) separates these claims from established rational Mahler summability and the earlier polynomial-only method.

Run the exact replays on Python 3.8+:

```sh
python3 -B check_pole_coordinates.py
python3 -B check_primitive_relations.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) records exact output. The checks do not assert anything about specializations or general higher-order Mahler equations.
