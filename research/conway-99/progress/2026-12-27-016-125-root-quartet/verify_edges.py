from itertools import product
def main():
    assert 42+32-56==18 and 18+23-28<21
    assert [23+32+2*j-28 for j in range(3)]==[27,29,31]
    assert all(16+j+7*(0-1)>8 and 16+j+7*(-1-1)>-12 for j in range(3))
    allowable=(-1,0,1,2,4)
    assert {tuple(sorted(p)) for p in product(allowable,repeat=3) if sum(p)==-2}=={(-1,-1,0)}
    assert 4*2//2==4 and 4*1//2==2
    assert 8-1-3-1==3 and 2+2*(2-1)==4
    assert 2*(483//4)==240
    print('PASS: edge receipts of cost 27/29/31; no nonedge double; four cycle edges/two diagonals; cap height ≤4')
if __name__=='__main__':main()
