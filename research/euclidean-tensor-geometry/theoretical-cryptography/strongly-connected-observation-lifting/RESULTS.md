# Exact arithmetic checks

Run `python3 -B verify_graph_lifts.py` and `python3 -B verify_packet_converse.py` with the Python standard library.

```
48 actual paths and exact roundings; moves 905/160/1171/142 PASS
6 exact phase-lift cycle tests; 84 two-time packet separations PASS
```

The first checks actual allowed paths, section transport, absolute zero relations, real-kernel span and exact rounding. Its examples include parity-colliding columns on a two-loop graph, and packets with two simultaneous rational coordinates in a model whose moving span is strictly smaller than the full observation span. Counts are local, inter-block, same-type, and type-total relations.

The second uses separately implemented exact elimination and cyclic graph tests, then projects off the backbone and verifies both claims about the last packet: freedom at one delay, and fixed quotient values whenever a single array satisfies two different delays. It tests expanding, nonintegral and nonsemisimple dependence. These are finite checks of the argument, not an estimate of the radius of a general path family.
