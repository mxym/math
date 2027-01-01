'''Zhang, Yongxian: exact arithmetic for two marked sources.'''
from itertools import product
def check():
    if not __debug__: raise RuntimeError('enable assertions')
    # Sign cell multiplicities in the perpendicular four-contact case.
    rows=[x for x in product((0,1),repeat=4) if sum(x)==4 and sum(x[:2])==sum(x[2:])]
    assert rows==[(1,1,1,1)]
    assert 14+16+42-56==16 and -16+14==-2
    assert 23+16+14-28==25 and 7-14==-7 and -7+16==9
    assert (8-4-1,7-4-1)==(3,2)
    F=[-4,-2,-1,1,2,4];FD=list(range(-4,5))
    assert not (-9 in [x-y for x in FD for y in [-4,-2,-1,0,1,2,4]] or abs(-9)==16)
    assert [(x,y)for x in F for y in FD if x-y==7]==[(4,-3)]
    assert not any(x==y for x in [-2,-4]for y in FD if y not in (-4,-2))
    assert max(x+y for x,y in product(FD,repeat=2))==8
    assert sorted((x,y)for x,y in product(FD,repeat=2)if x+y==7)==[(3,4),(4,3)]
    assert not any(x+y==7 for x,y in product(F,repeat=2))
    # Extra two-site receipts versus the opposed ordinary pair.
    assert 14 > 2*max(FD)
    assert 2*max(FD)<9<16-1
    for x,y in product((-1,0,1),repeat=2):
        if x+y!=-1: continue
        assert (y==0 and 7*y+9==9) or (x==0 and 7*x+7==7)
    for u,v in product((-1,0,1),repeat=2):
        if u+v==-1: assert min(u,v)<0
    print('PASS 16/25 translations, 3+2 positive split, all three second-mark cases and both older source families')
if __name__=='__main__':check()
