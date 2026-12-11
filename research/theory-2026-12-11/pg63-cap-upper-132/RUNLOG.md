# Bound 132 fixed-component run log

Every entry below is from its final source bytes as listed in the manifest. Each completed with exit code 0. The launcher is a hash-checking serial wrapper; this archived log is the separate genuine run of each component and not a claim of launching all in one process.

## N133-d4-verify.py

```text
CASE k4 D maps 160 orbits 50
PROG D 20 nodes 409226 c Counter({'original': 20, 'other': 4})
PROG D 40 nodes 588417 c Counter({'original': 40, 'other': 5})
k4DONE D nodes 739535 counts Counter({'original': 50, 'other': 5}) rank stats Counter({1: 4770, 2: 75}) raw examples []
CASE k4 G maps 24 orbits 236
PROG G 20 nodes 36186 c Counter({'original': 20})
PROG G 40 nodes 41986 c Counter({'original': 40})
PROG G 60 nodes 46003 c Counter({'original': 60})
PROG G 80 nodes 77315 c Counter({'original': 80})
PROG G 100 nodes 80359 c Counter({'original': 100})
PROG G 120 nodes 83975 c Counter({'original': 120})
PROG G 140 nodes 123312 c Counter({'original': 140})
PROG G 160 nodes 127139 c Counter({'original': 160})
PROG G 180 nodes 131233 c Counter({'original': 180})
PROG G 200 nodes 167066 c Counter({'original': 200})
PROG G 220 nodes 171639 c Counter({'original': 220})
k4DONE G nodes 223613 counts Counter({'original': 236}) rank stats Counter({1: 4800, 2: 45}) raw examples []

real	0m12.718s
user	0m12.667s
sys	0m0.029s
```

## N133-d1-alien-verify.py

```text
D 1 20 {2: 20} nodes 1577880 max 34
DONE D 1 counts {2: 20} nodes 1577880 max holes 34

real	0m12.101s
user	0m12.076s
sys	0m0.013s
```

## N133-high-local-verify.py

```text
GAMMA EXTRA 3 7 [((5, 2), 1980), ((5, 3), 360), ((6, 2), 1080), ((6, 3), 720), ((7, 2), 2640), ((7, 4), 360)] 13561
GAMMA EXTRA 4 6 [((4, 2), 2205), ((4, 3), 720), ((5, 2), 6930), ((5, 3), 1080), ((6, 2), 26640), ((6, 3), 6120), ((7, 2), 10440), ((7, 3), 4680), ((7, 4), 90)] 5054
D3s7 EXACT survivors 0 near cap 16 {'tight S intersect': 13} sample []
DONE D 3 counts {0: 1140} nodes 363102 max holes 0
G 3 20 {0: 356} nodes 7133 max 0
G 3 40 {0: 736} nodes 14627 max 0
G 3 60 {0: 1112} nodes 22513 max 0
DONE G 3 counts {0: 1140} nodes 23476 max holes 0

real	4m18.883s
user	4m18.457s
sys	0m0.287s
```

## N133-spectrum-verify.py

```text
MAX spectral h 53 8726 maximizers [((72, 102, 66, 12, 8, 36, 12, 0), 2520)]
MAX spectral h 52 8532 maximizers [((38, 100, 84, 28, 2, 13, 16, 18, 8, 1), 10080)]
ALL HIGH SPECTRAL {56: (6776, 9086), 55: (7254, 9009), 54: (8342, 8927), 53: (8726, 8840), 52: (8532, 8748)}

real	0m17.436s
user	0m17.414s
sys	0m0.013s
```

## N133-middle-verify.py

```text
MATCH24 {24: 321, 36: 1, 25: 110, 26: 27, 27: 16, 29: 3, 28: 8}
N133 middle profiles {49: [], 50: [(46, 47, 50, 50), (47, 47, 49, 50)], 51: [(44, 47, 51, 51), (45, 46, 51, 51), (45, 47, 50, 51), (46, 46, 50, 51), (46, 47, 49, 51), (47, 47, 48, 51)], 52: [(44, 47, 50, 52), (45, 46, 50, 52), (45, 47, 49, 52), (46, 46, 49, 52), (46, 47, 48, 52), (47, 47, 47, 52)]}
NEGATIVE CAP CERTIFICATE 4 6 24 orbits/calls (444, 124722) literal first deletions 58905 survivors 0
NEGATIVE CAP CERTIFICATE 4 8 25 orbits/calls (444, 1234153) literal first deletions 58905 survivors 0
NEGATIVE CAP CERTIFICATE 5 5 24 orbits/calls (2544, 340410) literal first deletions 376992 survivors 0
NEGATIVE CAP CERTIFICATE 5 7 25 orbits/calls (2544, 3289996) literal first deletions 376992 survivors 0
NEGATIVE CAP CERTIFICATE 5 8 27 orbits/calls (2544, 9315653) literal first deletions 376992 survivors 0
NEGATIVE CAP CERTIFICATE 6 6 26 orbits/calls (12653, 6582218) literal first deletions 1947792 survivors 0
NEGATIVE CAP CERTIFICATE 6 7 27 orbits/calls (12653, 21692654) literal first deletions 1947792 survivors 0

real	3m18.090s
user	3m16.398s
sys	0m1.461s
```

## N133-max48-verify.py

```text
N133 48no20 D 0 clauses 198 198 sizes Counter({12: 135, 15: 54, 18: 9}) calls 490952 solutions 12 sample [4295434273, 30098391553, 2162168072, 3783262232, 4396187666, 2148541586, 4295497348, 2299544068]
N133 48no20 G 0 clauses 198 198 sizes Counter({12: 135, 15: 54, 18: 9}) calls 489266 solutions 0 sample []
PAIR HIST {('AA', 29, 38): 3, ('HA', 13, 14): 16, ('HA', 15, 20): 8, ('HH', 12, 40): 8, ('HH', 12, 43): 4, ('HH', 14, 40): 4, ('HH', 14, 41): 4, ('HH', 15, 40): 4, ('HH', 16, 40): 8, ('HH', 17, 40): 16, ('HH', 20, 40): 8, ('HH', 20, 41): 4, ('HH', 22, 40): 6, ('HH', 23, 40): 8, ('HH', 27, 40): 4}
PAIR MAX raw classes 29 cases with both ≥28 3 exact admissible 0 tot 105
near misses [(12, 12, (29, 38), False, False), (13, 12, (38, 29), False, False), (13, 13, (29, 38), False, False)]

real	0m2.183s
user	0m2.146s
sys	0m0.035s
```

## N133-max47-verify.py

```text
Exact #090 N=133 max h<=47 flag separator: 5334 (82304077475, 18, (46, 47, 47, 47)) 2741537586889631
```

