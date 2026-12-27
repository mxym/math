"""Zhang, Yongxian. Replay the finite arithmetic in the universal unmarked 030 proof."""
from math import comb
from itertools import product
tri=lambda u:u*(u-1)//2
CN=lambda t:tri(t-4)
CO=lambda t:tri(t-1)
for t in range(15):
    assert CN(t)==comb(t,2)-4*t+10 and CO(t)==comb(t,2)-t+1
    assert min(CN(t),CO(t))>=0 and CN(t)+CO(t)==2+(t-3)**2
for r in range(20):
    for j in range(20):
        N=56+2*r; O=182-2*r-N; pairs=156-r-j
        assert O==126-4*r and pairs-4*N+140-O+72==18-5*r-j
        if 18-5*r-j>=0: assert r<=3
        for m in range(15):
            if 4*(14-m)<=2*(18-5*r-j) and r>=2: assert m>=10
assert all(6*k>k*(k-1)for k in range(1,7))
for m,chg in product(range(15),[0,1]):
    if 4*(14-m)<=26 and 14-m+chg>=7: assert m==8 and chg==1
assert min((36-a for a in range(3)),default=36)==34 and 34>11*2+2*4
assert all(CN(t)>3 for t in [0,1,8,9,10,11,12,13])
assert all(CO(t)>3 for t in range(5,15))
print('PASS exact whole-host 18-5r-j; r<=3; m>=10 at r>=2; sole one-edge residue costs at least 34 incidences against 30.')
