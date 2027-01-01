from fractions import Fraction as Q
from itertools import combinations
def main():
    c=(3,3,3,2,-2,-2,-2);b=0
    for i in range(3):
        b+=2*c[4+i]*sum(c[j]for j in range(4)if j!=i)
    cs=sum(x*x for x in c)
    assert cs==43 and b==-96 and sum(c)==5 and 21*cs-7*b+2*sum(c)**2==1625
    assert 11*18+2*(55*8+2*5)==1098 and 1098+1625-14*187==105
    assert 105-55-3*6-3*6-2==12
    assert max(6+s-Q(s,6)-Q(s*s,3)for s in range(4))==Q(13,2)
    assert [max(R+t*min(7,11-R)+6*(5-t)for R in range(7+t))for t in range(4)]==[36,35,36,37]
    assert [R for R in range(10)if R+3*min(7,11-R)+12==37]==[4]
    assert (15-1-1)>(11-1)//2
    assert 15-3>2*(7-2*3)+(11-3)//2
    assert [w for w in range(7-2+1)if 15-1<=2*w+(11-1)//2]==[5]
    assert all(sum(x in e for e in combinations(range(3),2))==2 for x in range(3))
    print("PASS: 11-line two/triple exclusions; 105/50/12 < 14, 1 missed / 5 zero-negatives / 3 tens impossible")
if __name__=="__main__":main()
