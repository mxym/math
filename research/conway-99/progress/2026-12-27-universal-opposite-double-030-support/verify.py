from functools import lru_cache
from itertools import product
from math import comb
C=lambda m:m*(m-1)//2
@lru_cache(None)
def max_hsum(s,J):
    """Largest sum of s nonnegative integers when sum binom(m,2)<=J."""
    if not s:return 0
    m,end=0,0
    while C(m)<=J:
        end=max(end,m+max_hsum(s-1,J-C(m)));m+=1
    return end

def residual(j):
    out=set(); R=21-5*j # dropping the nonnegative internal wedge count only weakens the test
    for dp,dq,k in product(range(2),range(2),range(11)):
        u=k+dp+dq
        if not 7<=u<=11:continue
        for e in range(u*(u-7)//9+1):
            for a,b in product(range(e+1 if dp else 1),repeat=2):
                J=u*(u-7)-9*e-C(a)-C(b)
                if J<0:continue
                for mp in (range(u+1) if not dp else [0]):
                    if C(mp)>J:continue
                    if dp:
                        xmax=8+a+b-2*dq
                        top=8+2*a+2*b+2*max_hsum(10,J)
                    else:
                        xmax=2*mp-2*dq
                        top=2*mp+2*max_hsum(11,J-C(mp))
                    for x in range(min(2*k,xmax)+1):
                        if 6*k-x+6*dq<=2*R and 8*k-x+14*dq<=top:
                            out.add((u,dp,dq,k,e,a,b,mp,x,top))
    return out

if __name__=='__main__':
    for eps,j,w in product(range(2),range(6),range(10)):
        t_q=8-eps; SN=44+eps+2*j
        # Total cost on the 11 ordinary N sites and 75 unmarked sites.
        allpairs=132-j-w
        ordinary=allpairs-4*SN-(168-2*j-SN)+10*12+75-C(t_q-4)
        assert ordinary==21-5*j-w
    for delta in (1,2):
        assert 6+10*delta+4*7>42
    q=residual(0)
    assert q=={(9,1,0,8,0,0,0,0,8,56)}
    print('j=0 sole relaxation survivor:',q)
    for j in range(1,5):
        assert not residual(j)
        print('j=',j,'no survivor')
    assert max_hsum(10,18)==24
    # Fixed sum 24 on ten sites costs at least 6*C(2)+4*C(3)=18.
    assert 6*C(2)+4*C(3)==18 and 6*2+4*3==24
    assert 2*(9-1)>4*(4-1)
    assert 2*8*(8-4)==64
    print('PASS: both pole signatures, all integer contacts, sole 018 equality contradiction, and 64 oriented nonadjacent trades per physical 016.')
