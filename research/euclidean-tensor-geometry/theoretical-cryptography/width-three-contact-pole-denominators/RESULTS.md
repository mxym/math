# Exact finite replays

These tests supplement the mathematical proof, not the pole calculation itself.

## verify_guarded_tests.py

```text
literal shift / independence / double test 2 1 71 60 70 53
literal shift / independence / double test 2 2 135 111 122 83
literal shift / independence / double test 3 1 104 91 103 79
literal shift / independence / double test 3 2 145 120 130 80
literal shift / independence / double test 5 1 97 87 95 74
literal shift / independence / double test 5 2 72 59 63 43
```

## verify_exposed_chains.py

```text
realized chain and exposed face 1 (2, (20, 17, 27), '12') (2, 2)
realized chain and exposed face 2 (4, (38, 34, 53), '49/2') (4, 3)
realized chain and exposed face 3 (8, (56, 51, 79), '147/4') (8, 5)
realized chain and exposed face 4 (16, (74, 68, 105), '393/8') (16, 9)
realized chain and exposed face 5 (32, (92, 85, 131), '983/16') (32, 17)
realized chain and exposed face 6 (64, (110, 102, 157), '2361/32') (64, 33)
realized chain and exposed face 7 (128, (128, 119, 183), '5511/64') (128, 65)
realized chain and exposed face 8 (256, (146, 136, 209), '12601/128') (256, 129)
literal cubic feedback 2 (3, (19, 17, 26), '37/3')
literal cubic feedback 3 (3, (19, 17, 26), '37/3')
literal cubic feedback 11 (3, (19, 17, 26), '37/3')
algebraic specialization panels 208 208
```
