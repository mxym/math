from itertools import product
from collections import defaultdict
from math import comb
def least(n,s):
    k,r=divmod(s,n)
    return n*k*k+r*(2*k+1)
def main():
    T=defaultdict(list)
    for e,q in product(range(17),range(4)):
        K=e-1-q
        if not 4<=K<=10:continue
        assert 6*(10-K)+2*(K-4)==56-4*e+4*q
        if 68-4*e+4*q>288-14*e-3*(least(6,24-e)+least(4,16-e)):continue
        T[e].append(q)
    assert T=={11:[0],12:[1,2,3],13:[2,3],14:[3]}
    assert 8-2+3==9 and all(6*k>2*comb(k,2) for k in range(1,7))
    print('PASS oriented 020 triangle: common-negative-pair inverse; exact 30-site ledgers',dict(T))
if __name__=='__main__':main()
