# PG(6,3) caps: upper bound 118

A cap in PG(6,3) has at most **118** points. We exclude every 119-point cap by dividing into the cases with and without a solid containing at least nine cap points. The package includes an explicit, previously known 112-point cap and checks all 6,216 pairs. Thus the interval is **112–118**; no exact maximum is asserted.

See the [assembled proof](PROOF.md) and the proof and source in each enclosed component. The independent review checked the reflagging and common-cut geometry, the complete width and quota cases, and the new three-ray argument for four width-44 sections. The included records preserve the original terminal results of long searches; the ordinary replay does not repeat every such search.

## Replay

Download [the integrated proof and replay archive](pg63-cap-upper-118.tar.gz) and check its SHA-256: `90fc857dd26eca8c54d2321c9646f5d7acbfa2b3f3c9813579e99567b2165acb`. Extract into an empty directory. On x86-64 Linux with assertions-enabled CPython 3.10+, GNU C++17 and executable memfd support, run:

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

This runs the two separate proof audits in fresh directories. The archives contain 28 constituent components and 331 component objects. The root proof explains the additional geometry and native reruns, including which earlier single-bank classifications are cited at fixed hashes.
