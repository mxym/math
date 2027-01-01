from fractions import Fraction as Q
from itertools import product

def main():
    m=12
    d=[Q(6+s)-Q(s*s,3) for s in range(4)]
    assert max(d)==Q(20,3) and [s for s in range(4) if d[s]==max(d)]==[1,2]
    assert [int((12-3*b)*max(d)+24*b) for b in range(3)]==[80,84,88]
    assert 6*max(d)==40
    vals=[[(R+t*min(7,12-R)+6*(5-t),R) for R in range(7+t)]for t in range(4)]
    assert [max(v)[0]for v in vals]==[36,36,37,38]
    assert [r for y,r in vals[3]if y>=38]==[5]
    jgood=[j for j in range(-10,11)if abs(j)!=9 and 2*j-4>=5*2+2*2]
    assert jgood==[10]
    assert all(sum(i==3 for i in z)>=2 for z in product(range(4),repeat=3)if sum(z)>=8)
    print("PASS four positive pins: six-vertex star maxima 36/36/37/38; forced 10; 3 common neighbours")
if __name__=="__main__":main()
