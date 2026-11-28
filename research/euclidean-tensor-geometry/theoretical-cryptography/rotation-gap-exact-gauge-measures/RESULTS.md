# Regression checks

The three tests use only the Python 3 standard library, integer arithmetic, and exact rational comparisons. Run the original files with Python 3 from this directory.

~~~text
$ python3 check_separator_metric.py
jump endpoints: 38 | pairs: 202 | ultrametric triples: 589
angular cylinders: 244 | arbitrary subset replacements: 7634

$ python3 check_dispersion.py
three-gap blocks: 32 | directly sorted depths: 6787
translated test panels: 75 | disjoint containing-gap tests: 474
two-depth hull panels (q, n, Q, coarse, fine): [(17, 109, 702, 17, 92), (17, 188, 2096, 17, 171), (17, 300, 5309, 17, 283), (17, 486, 13894, 17, 469), (17, 864, 43933, 17, 847)]

$ python3 check_packing_depth.py
ball-cylinder inclusions / antichains / separated ball pairs: 5337 192 5162
minimum gaps at direct depths / forward translations / clustered gaps: 676 1995 2189
~~~

The first script constructs finite weighted staircases, distinguishing both sides of every jump. It exhausts arbitrary nonsingleton subsets of their ranges, not only intervals. The second checks circular gap multiplicities by direct sorting against the three-gap block formula at every indicated depth, including a disappearing longest length at the final depth, and directly checks the disjoint translation and two-depth hull geometries. The third tests true interval separation for varying-depth antichains, the ball-to-cylinder inclusion on finite staircases, the exact convergent blocks for shortest gaps, and the disjoint forward-translation and clustering geometry for small gaps. The rational rotations are finite proxies with no repeated cuts at the checked depths. The computations do not certify any infinite Hausdorff measure or replace the proof.
