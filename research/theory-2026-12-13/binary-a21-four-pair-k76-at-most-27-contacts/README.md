# Binary length 21: at most 27 contacts in the four-pair, energy-76 case

**Author:** Zhang, Yongxian

For a hypothetical 44-word even binary code of length 21 and minimum distance ten, assume exactly four unordered distance-20 pairs and column energy 76. After removing their eight endpoints, at most 27 unordered pairs of the remaining words are at distance twelve. This improves the previous conditional 30-contact bound. It does not exclude 44 words or change the overall range of 42–44.

The attached original archive contains the theorem, the rank argument and the exhaustive integer screen. To reproduce the screen:

```sh
unzip original.zip -d repro
cd repro
sha256sum -c SHA256SUMS
sh replay.sh
```

An independent run matched the archived output byte for byte. The screen rejects thirteen of the fourteen remaining count patterns; the proof excludes the last one over the binary Gram form. The separate `independent-replay.log` records the run. Original archive SHA-256: `ddb837a7a29ef2d938b2737515b74f153692cd55e7356557a9afc81c02f23425`.
