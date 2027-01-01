"""Arithmetic consequences of the far-ticket exclusion; not a chart verifier."""
from math import comb
if not __debug__:
    raise RuntimeError("use normal Python with assertions")
def numerators(F):
    d=1 if F==26 else 3
    for h in range(1+(28 if F==25 else F*d//2)):
        for n in range(F+1):
            if h<=d*(F-n):
                yield (1976524+292*(comb(F,2)-h+3*F-n)-18600*F,F,h,n)
def floor_stack(cap):
    return min(x for f in range(cap+1) for x in numerators(f))
for cap,value,minimum in ((26,1603008,669),(25,1608468,671),(24,1617724,675)):
    b,f,_,_=floor_stack(cap)
    assert (f,b)==(cap,value) and minimum==(b+2398)//2399
    assert b+964<=2399*minimum<b+2*964
    print('F <=',cap,'base numerator',b,'lower bound',minimum,'slack',2399*minimum-b)
print("PASS independent-set prices")
