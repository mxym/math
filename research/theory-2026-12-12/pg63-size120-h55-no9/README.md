# The maximum-width-55 branch for a 120-point cap in PG(6,3)

Author: Zhang, Yongxian.

Assume a 120-point cap in PG(6,3) has no nine-point solid and has greatest hyperplane width 55. Under the established local Hill extension and common parent classifications listed in the archive, this branch is impossible. This neither rules out nine-point solids nor gives a global upper bound of 119.

The proof splits according to genuine Δ20 sections in a greatest hyperplane. An included direct matching calculation checks all 34,992 signed parent placements and shows that two additional large banks would have to omit at least 27 points between them, where only 26 omissions are available. Thus this width-55 branch does not require the separate three-bank loss-30 lemma. The ordinary Δ case checks every required deletion width. If all genuine Δ sections are balanced in the stated sense, a signed Fourier calculation forces a genuine Γ section; the 190 actual candidates at the required new threshold then fail the physical capacity bound.

The independent review replayed the full Γ threshold search and the two s=11 native scopes, checked the local chart assumptions and the Fourier step, and reran the short physical checks. The integrated short replay was also run with the complete replacement matching calculation. It is not a second native replay of all Δ scopes.

## Reproduce

Download [h55-no9-repro.tar.gz](h55-no9-repro.tar.gz). Archive SHA-256: `7cd0e20ef74437ae2571714479f00cb17b91a161feafa85fe6d500b13b26dc89`. From the extracted directory:

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

The archive explains each exact scope, cites its local prerequisites and supplies the fixed sources and terminal receipts.
