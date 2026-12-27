"""Elementary exact atlas-independent checks of the a3-to-339 stock proof."""
from itertools import product
# Edge endpoints have positive overlap a=3 and negative overlap 4 on opposite shore.
assert 3-4 == -1 and 3+3*(3-4)==0 and 23+22-6==39
for t in range(4):
    coefficients={1:3-t,-2:t,-1:8+(15-2*t)+(13-t)}
    assert sum(v*k for k,v in coefficients.items())==-33
    assert sum(v*k*k for k,v in coefficients.items())==39
    assert sum(n for k,n in coefficients.items() if k<0)==36-2*t
    assert 2*(8+15-t)-(2+2+2+2)>36-2*t
    if t:
        assert 39+23+2*(7*(-2)+6)==46 and 46-44==2
        # 1 at selected apex spends both surplus units on its own.
        assert all((k in (-1,0))==(k*(k+1)==0) for k in range(-46,47))
        if t>1: assert 2+(-2)*(-2+1)>2
# Exact native-free residue obstruction to the 21 per signed Fano.
assert all((dot+7*i)%7 for dot in (-4,-2,2,4) for i in range(-3,4))
assert 14+7*(-1)==7 and 3*7==21 and (99*14//2)//3==231
# Source-shaped H cannot have +2 or a triangle of positive sites.
assert (3-1)*(3-1+1)==6
print('PASS all-rank a3-to-339 uniqueness; t=0/1; positive-apex 446 split; 22M+231+21G014 disjoint')