from itertools import product
from math import comb
# Exterior-neighbor classes. A counted exterior can see several labels, but
# every visible neighbor consumes >=1 incidence; each of the two other wings
# consumes its own remaining common-neighbor quota <=1.
prof=[]
for seen,left,right in product(range(14),range(2),range(2)):
    t=13-seen-left-right
    if 0<=t and seen<=1+2+4*2-2:
        prof.append((seen,left,right,t))
assert min(x[3] for x in prof)==2
rows=[]
for s,r,d in product(range(11,19),range(1,11),range(9)):
    if s!=18-r-d or any(s>22-6*j+j*j for j in range(1,r+1)):continue
    if d and r-1<2:continue
    rows.append((s,r,d))
assert [q for q in rows if q[0]>=14]==[(17,1,0)]
# On each nonactive square surviving occupied fields can now form only three
# kinds of quartets. Sum of their counts is the actual binomial.
for a,b in product(range(9),range(3)):
    f4=comb(a,4); f31=comb(a,3)*b; f22=comb(a,2)*comb(b,2)
    assert f4+f31+f22==comb(a+b,4)>=a+b-3
    assert f4>=a-3 and f4>=a+3*b-9
print('free tip incidences 11-2=9, certified exterior profiles',len(prof),'minimum T',min(q[3] for q in prof))
print('same-pair inventory',rows,'; 27 local quartet counts PASS')
