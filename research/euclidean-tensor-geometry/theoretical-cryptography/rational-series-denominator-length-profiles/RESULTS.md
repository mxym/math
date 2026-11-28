# Independent exact-arithmetic checks

Python standard library only, fixed artificial inputs, no external data.

```text
composite-ring product-span vs raw words 1680
binary-index exact normalized correction queries 280
```

The first checker implements the finite-module product operator by integer gcd elimination, never dividing by a presumed invertible ring element. It tests composite moduli and noncommuting generators against raw word matrix enumeration, then checks the exact long-period toy sparse correction at indices of up to roughly 145 bits.

```text
independent rational lcm components 50; residue states 223
period-table binary-index checks 15
```

The second checker independently collects raw rational outputs and lcms over short padded words and checks them against the modulus formula using **actual row-state sets**, not product-span modules. It includes a partly rational clock local at an unfactored composite block, noncommuting nilpotents, an all-zero initial level, and a bounded nonzero good-denominator clipping example. It separately checks far indices in finite residue state cycles.

These replays are finite controls for the exact normalizations and queries, not an implementation of the general localization algorithm or evidence replacing the proofs for arbitrary matrix inputs.
