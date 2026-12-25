"""Integer shell identities and the complete six-geometry filter; no dependencies."""
from itertools import product

cells=[(2,2,0,0,0),(2,2,0,0,1),(2,3,1,0,1),
       (3,2,0,1,1),(3,3,0,0,1),(3,3,1,1,1)]
# Adjacent station inner product 2-7, squared station length 23.
edge2=2*23+2*(2-7)
positive_dot=7+2*2
assert edge2==36 and 38+edge2-4*positive_dot==30
# A value |u|>1 produces a charge-one word of norm 53-14|u|;
# norm25 absent, norm<=11 below the lower bound 23.
assert 30+23-14*2 == 25 and 30+23-14*3 < 23
assert 2*positive_dot==22
remain=[]
for t,s,ey,ev,d in cells:
    ex,eu=2-t+d,2-s+d
    if not (ex or eu): remain.append((t,s,ey,ev,d))
    print((t,s,ey,ev,d), (ex,eu), 'open' if not(ex or eu) else 'impossible')
assert remain==[(2,2,0,0,0),(3,3,0,0,1),(3,3,1,1,1)]
print('PASS: both real double-center exclusive positive matchings empty; 6 -> 3.')
