# Completed weighted-shell replays

Each printed raw count is an ordered positive-set/negative-set pair count **after** the two single-shore filters, not a graph count. Low-rank pairs are covered by the direct current-kernel solver. Charts other than the named completed rows are not claimed excluded by this note.

### B27-864 (labelled weight 8)

```
source 8446 sign=1 k=4 signedold=2 budget=10000 solutions=5798 nodes 1 50 1426 6099 5798
source 8446 sign=-1 k=4 signedold=4 budget=10000 solutions=5798 nodes 1 50 1433 6135 5798
END groups=332 unary=5139/5139 raw=154846 pos5=4809 deficient=3879 fullgraphs=7042 masksets=655 qcap=655 degrees=1 signed=0 survivors=0 lowmod=51 lowbinary=1 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

### B13-675 (labelled weight 8)

```
source 8058 sign=1 k=5 signedold=1 budget=10000 solutions=214422 nodes 1 71 3252 35828 156111 214422
source 8058 sign=-1 k=5 signedold=2 budget=10000 solutions=214422 nodes 1 71 3252 35614 154111 214422
END groups=12086 unary=68554/68554 raw=1248312 pos5=40209 deficient=249 fullgraphs=51577 masksets=0 qcap=0 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

### B27-1247 (labelled weight 4)

```
source 8240 sign=1 k=5 signedold=5 budget=10000 solutions=18394 nodes 1 53 1610 23201 74208 18394
source 8240 sign=-1 k=5 signedold=2 budget=10000 solutions=18394 nodes 1 53 1598 23228 74015 18394
END groups=16 unary=3318/3318 raw=2149152 pos5=3310 deficient=8012 fullgraphs=4992 masksets=66 qcap=66 degrees=0 signed=0 survivors=0 lowmod=64 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

### Independent direct edge enumeration for B27/f864

```
OLD-BLOCK oldsite=17 farword=7293 known-common=3 adjacent=0
OLD-BLOCK oldsite=19 farword=6477 known-common=3 adjacent=0
DIRECT pos=5798 neg=5798 raw=199510 capacity=199438 mod7=1298 leaves=1552 binary=2 real=0 NEUTRAL 0 0 0
```

Old-site IDs are on 0..35, excluding the original three triangle vertices; far-word IDs are zero-based in the generated word bank. In both binary solutions the displayed nonedge would have at least three common neighbours. No neutral site had to be appended.
