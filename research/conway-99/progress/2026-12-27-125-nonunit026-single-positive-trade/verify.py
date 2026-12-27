from itertools import product
# Self-contained arithmetic complement to the graph proof in the README.
assert [(r,13-r,(13-r)-8,102-29*(13-r)+2*(13-r)**2+14-4*r) for r in (1,2)] == [(1,12,4,52),(2,11,3,31)]
assert [e for e in range(20) if 52-14*e>=44]==[0]
assert not any(31-14*e>=33 for e in range(20))
assert 23+26-2*7*2==21
assert 12-8==4 and 4+1==5 and (21+11)//2==16
assert not any(5*6==16*2+2*e for e in range(121))
assert 122-28*6+2*6**2==26
print('PASS nonunit-026 single-positive trade: charge-3 floor, charge-4 independent shores, impossible edgeless 121; six common absent on the fourth shared-tight-key branch.')
