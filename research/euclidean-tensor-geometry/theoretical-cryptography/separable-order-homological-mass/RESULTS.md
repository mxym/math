# Exact replay

The first checker covers full modular cyclic similarity classes, a nonseparable dual-number target, all S3 presentation maps in two small rings, and six Eichler order panels, with independent small idempotent enumeration and the thick reduction law. The second checks 26 normalized-cochain Smith profiles and 105 improving tensor repairs across three multiplication tables, including the exact normalized associativity identity at each tested step.

## `verify_modular_classes.py`

```text
C2 L=3: classes 17, elements 176, scalar HH2 sizes [1, 1, 2, 3, 3, 6]
C2 L=4: classes 17, elements 608, scalar HH2 sizes [1, 1, 2, 3, 3, 6]
C2 L=5: classes 17, elements 2336, scalar HH2 sizes [1, 1, 2, 3, 3, 6]
C2 to dual numbers L=2: classes and elements 4
C2 to dual numbers L=3: classes and elements 8
C2 to dual numbers L=4: classes and elements 8
C2 to dual numbers L=5: classes and elements 8
S3 L=3: presentations 560, standard 384
S3 L=4: presentations 3680, standard 3072
Eichler p=2 c=1 L=3: elements 768, classes [1, 1]
Eichler p=2 c=2 L=4: elements 9216, classes [1, 2, 1]
Eichler p=2 c=2 L=6: elements 589824, classes [1, 2, 1]
Eichler p=3 c=2 L=6: elements 1033121304, classes [1, 3, 1]
Eichler p=2 c=3 L=9: elements 402653184, classes [1, 2, 2, 1]
Eichler p=2 c=4 L=13: elements 2061584302080, classes [1, 2, 4, 2, 1]
```

## `verify_tensor_repair.py`

```text
Exact cochain Smith cases / summed HH1 / summed HH2 / largest rank sum: 26 12 24 103
Tensor repairs (cases / correction rounds / intermediate nonzero): (35, 163, 128) (35, 105, 70) (35, 164, 129)
```
