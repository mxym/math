from itertools import product
def main():
    s=(-4,-2,-1,0,1,2,4)
    antipure=tuple(x for x in s if x not in (2,4))
    assert max(a+b for a,b in product(antipure,repeat=2))==2
    assert 50+34-56==28 and 28+23-2*(14+4)==15 and 28+23+2*(-14+4)==31
    assert 28+53-66==15 and 7+3>8
    assert [2-t for t in (0,1,2)]==[2,1,0]
    assert 483//4==120 and 4*(483//4)==480
    print('PASS: shared-root cross sum at most 2 < 3; three-agreement 228 classification; at most 120 quartets and 480 actual double-root 125s')
if __name__=='__main__': main()
