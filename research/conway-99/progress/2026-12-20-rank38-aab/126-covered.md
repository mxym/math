# Ten additional A+A+B identification charts excluded (126 of the previous 300)

Zhang, Yongxian. Conditional rank-38 SRG(99,14,1,2), same two A wing components and B wing as the preceding 116-chart checkpoint. The ten newly excluded *original* chart IDs are 79, 118, 122, 152, 161, 183, 217, 250, 284, 292. This does not eliminate the A+A+B shell as a whole, all disconnected shells, or rank 38. The 300 charts concern direction identifications, not 300 graphs.

Use the source and exact finite-field and real data generators of the 116-chart package. Arguments below are (original representative, physical near site, whether to transpose A-block labels). For (118,9,0) the exact real-gated solver exhausted 9,032,986 search nodes with no complete local ten-star, using the same code and settings as the earlier real runs. For four further representatives the uncut finite solver produced respectively 2, 4, 1 and 1 stars at (79,1,0), (122,1,1), (217,9,0), (284,9,1). The second implementation reconstructed each 46-site principal Gram directly, and extending it admitted no more than 3, 6, 3 and 4 distinct additional far labels at these four roots respectively. Fifty are necessary. The results count undecorated far words, not assignments of neighbors nor completions. No timeout or unsuccessful optimizer exit is counted.

Original-chart orbits: 79→{79,183}; 118→{118,152}; 122→{122,161}; 217→{217,250}; 284→{284,292}.

Replay the same `make-star.js → enumerate-star → extend.js` and `aab-real-make-star.js → aab-real-gated-star` pipelines as before, without a node limit. The raw lines below give original far-word IDs, local matching and direct rank, determinant and extension bound.

```text
LEAF 79 1 0 484,450,921,578,728,561,638,813,880,1014 4,5,-1,-1,0,1,9,8,7,6 38 2 3 0 0 522
LEAF 79 1 0 488,470,921,634,986,520,668,760,774,847 6,7,-1,-1,8,9,0,1,4,5 38 1 3 0 0 525
RECEIPT 79 1 0 2 0 0 3 522
LEAF 122 1 1 534,514,651,965,863,555,738,739,898,1005 8,6,-1,-1,7,9,1,4,0,5 38 1 4 0 0 523
LEAF 122 1 1 534,516,620,978,849,555,737,764,891,1028 5,4,-1,-1,1,0,8,9,6,7 38 1 3 0 0 524
LEAF 122 1 1 538,503,628,615,710,790,844,923,928,1003 7,5,-1,9,6,1,4,0,-1,3 38 4 4 1 1 515
LEAF 122 1 1 543,520,676,956,584,757,693,863,875,1019 9,5,-1,-1,7,1,8,4,6,0 38 2 6 1 1 521
RECEIPT 122 1 1 4 0 1 6 515
LEAF 217 9 0 3111,3122,2361,1346,1810,882,296,2038,2697,2934 7,6,-1,-1,8,9,1,0,4,5 38 1 3 1 1 516
RECEIPT 217 9 0 1 0 1 3 516
LEAF 284 9 1 3151,3125,1380,2390,896,2690,328,1822,2030,2915 6,7,-1,-1,9,8,0,1,5,4 38 1 4 0 0 521
RECEIPT 284 9 1 1 0 0 4 521
RESULT -1 -1 66 65 9032986 0 0 1 24 771 30399 827020 7213519 952373 8876 3 0 0
RECEIPT 118 9 0 0 0 0 0 1000
```