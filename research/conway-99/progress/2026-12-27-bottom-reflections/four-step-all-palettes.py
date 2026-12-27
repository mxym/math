"""Four-step endpoint test, independent of rank and the presence of true 230."""
from itertools import product

survivors=[]
for h in range(3):
    # Pivot sequence a,b,c,d. At an endpoint x of a, its two flanking
    # fields are positive, v_b(x)=0 and v_c(x)=-1 by the three-step square.
    w=[1,1]
    for val in (0,-1,-h):
        w.append(val-w[-1])
    if any(abs(z)>1 for z in w):continue
    if any(a*b<0 for a,b in zip(w,w[3:])):continue
    survivors.append((h,tuple(w)))
assert survivors==[(0,(1,1,-1,0,0))]
print('PASS: the only possible terminal crossing degree is zero at each first-rung endpoint.')
