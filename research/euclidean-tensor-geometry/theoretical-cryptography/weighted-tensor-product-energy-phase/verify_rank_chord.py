"""Exact small partite-support checks and two-phase transitions."""
from fractions import Fraction as F
from itertools import product
from random import Random

def vec(e,r):
    return [int(j==x) for x in e for j in range(r)]

def rank(rows):
    piv={}
    for row in rows:
        a=list(map(F,row))
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in piv:
                piv[j]=[x/a[j] for x in a]
                break
            mul=a[j]
            a=[x-mul*y for x,y in zip(a,piv[j])]
    return len(piv)

def active(S,r,m):
    return all(len({e[j] for e in S})==r for j in range(m))

def slope_panel(r,m,S):
    d,E=rank(vec(e,r) for e in S),len(S)
    dif=m*(r-1)+1-r
    assert d>=r
    assert (E-r)*dif <= (r**m-r)*(d-r)
    assert E*(m-1)**(m-1) <=r*(m-1+d-r)**(m-1)
    t0=F(dif,r**m-r)
    for t in (t0/2,t0,3*t0/2,F(1)):
        x=t*r**m-(m*(r-1)+1)
        y=t*r-r
        assert t*E-d<=max(x,y)
        assert (x>=y)==(t>=t0)

def main():
    rng=Random(18091)
    panels=((2,2),(3,2),(2,3),(2,4),(3,3),(3,4),(4,3),(2,5))
    total=complete_count=0
    for r,m in panels:
        G=list(product(range(r),repeat=m))
        diag=[tuple(i for _ in range(m)) for i in range(r)]
        assert rank(vec(e,r) for e in G)==m*(r-1)+1
        assert rank(vec(e,r) for e in diag)==r
        if len(G)<=9:
            sets=([e for j,e in enumerate(G) if (m0>>j)&1] for m0 in range(1<<len(G)))
        else:
            sets=(rng.sample(G,rng.randrange(len(G)+1)) for _ in range(180))
        for S in sets:
            if active(S,r,m):
                total+=1
                complete_count+=m<=3 and r<=3 and len(G)<=9
                slope_panel(r,m,S)
    # gamma=-8/5: matching at r=2, complete at r=3 (m=3).
    assert 2**8 > 3**5 and 3**8 < 6**5
    assert (total,complete_count)==EXPECTED_RANK,(total,complete_count)
    print("support panels / active supports / exhaustive active supports:",len(panels),total,complete_count)
    print("m=3, gamma=-8/5 chooses matching at two labels and the grid at three: PASS")

EXPECTED_RANK=(1215,465)
if __name__=="__main__":
    main()
