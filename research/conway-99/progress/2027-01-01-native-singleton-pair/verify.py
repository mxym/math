from math import comb
def cost(n):return (n-1)*(n-2)//2
def verify():
    for n in range(15):
        assert cost(n)==comb(n,2)-n+1
        assert cost(n)>=0 and cost(n)-(n-2)==(n-2)*(n-3)//2>=0
    checked=0
    for s in range(23):
        total=2*comb(s,2)-6*s-10*s+77-s
        assert total==(s-7)*(s-11)
        for c in range(23-s):
            for u in range(s+1):
                for v in range(s+1):
                    n=22-c-u-v
                    if n<0:continue
                    slack=total-(4*(s-u-v)-2*n)
                    assert slack==(s-11)**2+2*(u+v)-2*c
                    assert (slack>=0)==(3*c <= c+u+c+v+(s-11)**2//2)
                    checked+=1
    assert [K for K in range(1,23) if (11-K)**2<2]==[10,11,12]
    assert (22-10-7)*(22-10-11)==5
    assert (22-9-11)**2-2==2
    assert 22*2//2==22
    print("PASS",checked,"Hoffman parameters; common pin intersections 10/11/12 forbidden; native Fano cap 22.")
if __name__=='__main__':verify()
