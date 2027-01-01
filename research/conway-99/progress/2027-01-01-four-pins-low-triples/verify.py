"""Exact arithmetic and low-star audit for four pins with b at most one."""
from itertools import product
if not __debug__:
    raise RuntimeError("use normal Python with assertions")
# r = frequency of the centre; nei = frequencies at its X-neighbours.
# All are confined to the m-r lines not using the centre. If all three
# neighbours are used simultaneously on >=3 lines, the same fifth pin
# is positive on all of them, impossible.
low_star=set()
for r,d in product(range(4),range(4)):
    for nei in product(range(11-r),repeat=d):
        if d==3 and sum(nei)-2*(10-r)>2:
            continue
        maximum=sum(v>6 for v in nei)
        for marks in range(maximum+1):
            unpaid=6-r-marks
            assert unpaid>=1
            if unpaid==1:
                if r==3 and d==3:
                    # The third neighbour would have frequency <=2, costing
                    # at least two unpaid units by this same one-star test.
                    assert min(nei)<=2
                    continue
                low_star.add((r,d,marks))
assert low_star=={(3,2,2)}
# X graph bounds and incidences.
assert 6*6<4*10
assert 72-70==2 and 3*2//2==3
for e in range(5):
    first=72-4*e-32
    repeated=2*70-(72+2*e)
    second=2*repeated-3*25
    assert 60+first+second>2*66-e
# Eleven-line independent load bound: every mark contributing positive
# surplus is from a load-seven (one-mark) vertex to a load-four vertex.
for r in range(5):
    for m in range(4):
        if m>6-r:
            assert (r,m)==(4,3) and 11-r==7
feasible=[(t,l) for t in range(3) for l in range(12)
          if 55+2*l<=t*l+6*(9-t)+(9-t)//4+t]
assert feasible==[(0,0)]
assert 2*4+2<11 and 2*9-4==14
assert min(v.count(3) for v in product(range(4),repeat=4) if sum(v)>=11)==3
print("PASS low stars, ten-line codegrees, eleven-line triple loads")
