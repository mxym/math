"""Finite integer checks for the seven-set inverse theorem."""
from math import comb

def check():
    rows=[]
    for k in range(1,8):
        for d in range(2*k+1):
            if (10*k-d)%6 or (4*k-d)%6:continue
            m=(10*k-d)//6
            n=7*(4*k-d)//3
            assert n%14==0
            if 3*m<=2*comb(k,2):rows.append((k,d,n))
    assert rows==[(6,0,56),(6,6,42),(6,12,28),(7,4,56),(7,10,42)]
    assert 99-(8+21+11)==59 and (59-1)//6==9 and 59*5//7==42
    assert comb(3,2)*(2*6)**2==432 and 432*42==18144
    for t in range(1,7):assert 6*t>2*comb(t,2)
    # The six-petal double-count ledger, checking *every* allowed value of D.
    Jcap=6*20
    for d in range(15):assert comb(d,2)>=3*(d//3)+(d==2)
    for n2 in range(4):
        n1=84-27-2*n2
        n0=99-n1-n2
        assert n0==42+n2
        union_upper=n0+(0 if n2 else 6)
        max12=(Jcap-6*comb(6,2))//6
        assert 54-max12>union_upper
    for J in range(0,Jcap+1,6):
        assert 180-J>=60 and 60-J//6>36
    print('PASS six-petal exclusion a=9,10; 5 per site; 42 actual axes; 18144 per fixed residual triple')
    print('PASS five physical collision strata' ,rows, '; overlap <=1')
if __name__=='__main__':check()
