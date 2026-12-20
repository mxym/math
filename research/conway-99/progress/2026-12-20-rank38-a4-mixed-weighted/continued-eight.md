# Further complete five-per-sign replays

Zhang, Yongxian.

These eight additional mixed directions use exactly the programs and published weighted-z.json in the parent package, with k=5. Weights are numbers of labelled mixed directions represented; they are not numbers of graphs.

|small/f|weight|legal positive / negative sets before unary|compatible pairs after unary|low-rank pairs after physical capacities|full branch survivors|low branch physical survivors|
|---|---:|---:|---:|---:|---:|---:|
|B13/23|8|1222872 / 1222872|34717114|7708|0|0|
|B13/180|8|850370 / 850370|9683590|3819|0|0|
|B13/479|8|1393089 / 1393089|69242076|14149|0|0|
|B27/52|8|687770 / 687770|1668419|356|0|0|
|B27/84|16|1000504 / 110535|1568053|435|0|0|
|B27/434|8|659730 / 659730|7713008|1542|0|0|
|B27/565|8|566695 / 566695|4895016|603|0|0|
|B27/647|2|303320 / 303320|1409226584|6567168|0|0|


Replay with the README command sequence, substituting each row and k=5. Budget zero means exhaustive. The B27/1248 case, though the input z is already in the shared JSON, is not claimed by these receipts.


13-23
```
source 8316 sign=1 k=5 signedold=2 budget=10000 solutions=1222872 nodes 1 61 2463 48725 373574 1222872
source 8316 sign=-1 k=5 signedold=2 budget=10000 solutions=1222872 nodes 1 61 2453 47648 373449 1222872
END groups=32600 unary=455889/455889 raw=34717114 pos5=394990 deficient=7708 fullgraphs=604577 masksets=12 qcap=12 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

13-180
```
source 8380 sign=1 k=5 signedold=4 budget=10000 solutions=850370 nodes 1 64 2872 52404 384522 850370
source 8380 sign=-1 k=5 signedold=2 budget=10000 solutions=850370 nodes 1 64 2860 51919 375465 850370
END groups=22308 unary=268017/268017 raw=9683590 pos5=220861 deficient=3819 fullgraphs=305272 masksets=0 qcap=0 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

13-479
```
source 8104 sign=1 k=5 signedold=2 budget=10000 solutions=1393089 nodes 1 69 3456 68987 549756 1393089
source 8104 sign=-1 k=5 signedold=3 budget=10000 solutions=1393089 nodes 1 69 3456 69014 550186 1393089
END groups=30624 unary=492545/492545 raw=69242076 pos5=431887 deficient=14149 fullgraphs=595590 masksets=7 qcap=7 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

27-52
```
source 8446 sign=1 k=5 signedold=5 budget=10000 solutions=687770 nodes 1 46 1326 26696 135388 687770
source 8446 sign=-1 k=5 signedold=4 budget=10000 solutions=687770 nodes 1 46 1326 26262 145438 687770
END groups=18486 unary=129998/129998 raw=1668419 pos5=58248 deficient=356 fullgraphs=64037 masksets=2 qcap=2 degrees=0 signed=0 survivors=0 lowmod=10 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

27-84
```
source 8172 sign=1 k=5 signedold=4 budget=10000 solutions=1000504 nodes 1 39 1126 27572 268592 1000504
source 8172 sign=-1 k=5 signedold=2 budget=10000 solutions=110535 nodes 1 97 5528 86148 280210 110535
END groups=11955 unary=362888/38382 raw=1568053 pos5=88156 deficient=435 fullgraphs=134039 masksets=1 qcap=1 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

27-434
```
source 8140 sign=1 k=5 signedold=2 budget=10000 solutions=659730 nodes 1 55 1986 38398 190027 659730
source 8140 sign=-1 k=5 signedold=2 budget=10000 solutions=659730 nodes 1 55 1986 38185 187731 659730
END groups=22984 unary=224945/224945 raw=7713008 pos5=200492 deficient=1542 fullgraphs=269115 masksets=0 qcap=0 degrees=0 signed=0 survivors=0 lowmod=0 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

27-565
```
source 7920 sign=1 k=5 signedold=4 budget=10000 solutions=566695 nodes 1 84 4028 51081 295815 566695
source 7920 sign=-1 k=5 signedold=4 budget=10000 solutions=566695 nodes 1 84 3936 45667 269806 566695
END groups=13400 unary=125323/125323 raw=4895016 pos5=100440 deficient=603 fullgraphs=107338 masksets=9 qcap=9 degrees=0 signed=0 survivors=0 lowmod=1 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```

27-647
```
source 7960 sign=1 k=5 signedold=2 budget=10000 solutions=303320 nodes 1 117 7892 329577 1237513 303320
source 7960 sign=-1 k=5 signedold=7 budget=10000 solutions=303320 nodes 1 117 7892 329712 1239148 303320
END groups=20 unary=100884/100884 raw=1409226584 pos5=100884 deficient=6567168 fullgraphs=205820 masksets=588 qcap=588 degrees=0 signed=0 survivors=0 lowmod=312 lowbinary=0 lowphys=0 lowrank=0 zeros=0/0/0 stop=0
```
