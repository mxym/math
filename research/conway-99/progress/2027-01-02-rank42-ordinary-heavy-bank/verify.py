from itertools import combinations
from math import comb
def det(a):
    if not a: return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))
assert 99*14//58==23
def balance(t):
    q,r=divmod(t,99)
    return (99-r)*q*q+r*(q+1)**2
assert balance(16*23)==1388>14*23+2*23**2==1380
assert balance(16*22)==14*22+2*22**2==1276
states={(u,v) for u in range(23) for v in range(23)
        if not u*v or (max(u,v)<=5 and (u-1)*(v-1)<=4 and sorted((u,v))!=[2,5])}
assert max(u+v for u,v in states if u*v)==6
assert max(u*v for u,v in states)==9
assert all(3*(u+v)-2*u*v>=abs(u-v) and (not v or u>=(3*u-10)*v) for u,v in states)
assert {(u,v) for u,v in states if 3*(u+v)-2*u*v==abs(u-v)}=={(0,0),(3,3),(4,2),(2,4)}
tot=[(x,y) for x in range(1,21) for y in range(1,x+1) if (x<20 or y<=2) and x*y<=4*x+8*y and 4*x>=y*(3*x-40)]
assert max(x+y for x,y in tot)==24
tails=[(x,y) for x,y in tot if x+y==24]
assert tails==[(12,12),(16,8)]
assert 3*35*99+11*35**2<242*99
assert 784*35+35*34+126*120==43750
assert 21*43750<980**2<=22*43750
C=[[1,0,2,2],[0,1,2,-2],[2,2,1,0],[2,-2,0,1]]
for x,y in tails:
    ntest=sing=0
    for a in range(x+1):
        for c in range(y+1):
            v=[a,x-a,c,y-c]
            m=[[7*(i==j)+C[i][j]*v[j] for j in range(4)] for i in range(4)]
            assert any(det([[m[i][j] for j in J] for i in I])!=0 for I in combinations(range(4),3) for J in combinations(range(4),3))
            ntest+=1;sing+=not det(m)
    print((x,y), 'splits',ntest,'nullity-one',sing)
    assert sing=={12:8,16:0}[x]
print("PASS: coherent 22; mixed-site 6; coedge 6; heavy implies D<=23")
