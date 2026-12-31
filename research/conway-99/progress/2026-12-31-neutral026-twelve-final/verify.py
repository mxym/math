"""Final two-edge calculation for thirteen hypothetical splits. No dependencies."""
from itertools import product
from math import comb

def price(size,weight):
    return min(size*x*x-weight*x for x in range(-13,14,2))

def check():
    for r,j in product(range(3),range(8)):
        gap=r+comb(r,2)+comb(j,2)-r*j
        assert gap>=0 and (gap==0)==(j in (r,r+1))
    # Enumerate the path's thirteen opposite-shore footprints as a histogram.
    hits=set()
    for xy,xz,yz,xyz in product(range(2),repeat=4):
        if max(xy,xz,yz)+xyz>1:continue
        x=5-xy-xz-xyz
        y=6-xy-yz-xyz
        z=5-xz-yz-xyz
        empty=13-x-y-z-xy-xz-yz-xyz
        if min(empty,x,y,z)>=0:
            hits.add((empty,x,y,z,xy,xz,yz,xyz))
    assert hits=={(0,3,4,3,1,1,1,0)}
    path=6*price(3,16)+4*price(3,-26)+2*price(3,-5)+price(3,37)
    path+=40*price(1,16)+90*price(1,-5)
    assert path==-3522
    assert price(1,16)==-63 and price(1,-5)==-6
    # For strips and checkerboards count all subsets of designated edges.
    for size in (2,4):
        for selected in product((0,1),repeat=size):
            e=sum(selected)
            if e>2:continue
            sign=(1,-1) if size==2 else (1,-1,-1,1)
            coeff=sum(s*(21*b-5)for s,b in zip(sign,selected))
            assert price(size,coeff)>=size-57*e
    # A direct occupancy cross-check, not using the affine simplification.
    def strips(e):
        return min((18-e+i)*price(2,0)+(e-2*i)*price(2,21)+i*price(2,0)
                   for i in range(max(0,e-18),e//2+1))
    matching=min(sum(price(4,21*i)for i in sq)+2*strips(20-sum(sq))
                 +(16+sum(sq))*price(1,16)+(65-sum(sq))*price(1,-5)
                 for sq in product(range(3),repeat=4))
    assert matching==-3590
    assert 3*169*13+21*13*12+26*13-26+32*88==12995
    for K in range(27):
        J=125+K-int(K<7)
        assert 3*(21*(624-2*J)+65+matching)>12995-128*K
    print('PASS: path',path,'matching',matching,'all 27 overlap counts impossible')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    check()
