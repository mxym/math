# Further short-field counts at the selected-support endpoint

Research: Zhang, Yongxian.

Assume rank 38, the selected unit support contained in {018,024,121}, and C123≥127, as in the [prism endpoint application](../2026-12-20-rank38-selected-n3-1641-vsquare.md). Three additional exact inequalities from the same 180-coordinate marked chart give native C222≤419/430, total actual G222≤1676/5, and total actual charge-one cost-23 G123≤3385/11. In integer terms, no native charge-two cost-22 field, at most 335 actual charge-two cost-22 fields, and at most 307 actual charge-one cost-23 fields, including the 99 sites, can occur in this case. This does not exclude nonnative Hoffman independent sets or this whole endpoint.

The 4,121-byte archive contains the three rational certificates (26, 26, and 22 nonnegative terms), the standard-library verifier, and documentation. Rebuild the 180-coordinate mother table using the two certificate parts as described in [the parent note](README.md), or use its supplied `shrink-tri0123-h-unit-pair-01-harm.json.gz` file. Verify this smaller archive separately:

```sh
printf '%s  %s\n' e046972a505224b7a423bcf7dd227231d4a689760654a30a64f491f5098048f6 rank38-vsquare-endpoint.tar.gz | sha256sum -c -
mkdir -p endpoint
tar -xzf rank38-vsquare-endpoint.tar.gz -C endpoint
python3 endpoint/verify-endpoint.py /path/to/shrink-tri0123-h-unit-pair-01-harm.json.gz
```
