from math import ceil
def phi(u,k):
    q,r=divmod(u,k)
    return (k-r)*q*q+r*(q+1)**2
assert 99-2-2-2*12==71
assert 9-1-4==4 and 7-1-4==2
caps={3:2,2:2,0:4,-2:4,-4:6}
weights={j:2*(4-j)-v for j,v in caps.items()}
assert weights=={3:0,2:2,0:4,-2:8,-4:10}
assert all(16-2*o==2*(shore-1-4)for shore,o in ((9,4),(7,6)))
assert 36-2*3-6==24 and 36-2*2-6==26 and 36+2*3**2-18*3<2*3
# x(x-1)>=0 on integer x proves each affine minorant for all m.
assert 8*5+8*17-56==120 and 71*2*3+2*12*8*9==2154
for m in range(2079):
    psi=phi(8*m,71)+2*phi(4*m,12)-56*m
    assert psi>=120*m-2154 and -(-psi//4)>=30*m-538 and -(-psi//24)>=5*m-89
assert 30*5546-231*538==42102 and 5*5546-231*89==7171
assert 4*(6*6)==144 and 4*(21*2*3)==504
assert ceil((42102-504)/6)==6933 and 11%7==4
assert all(z*z%7!=6 for z in range(7))
# Doubled count for j4 correction, and inverting a marked positive double
assert 28+2*23+4-2*28==22 and 23+28-2*14==23
assert 23+23+2*(-14+2)==22 and 23+23-2*(21+2)==0 and 23+23-2*(14+2)==14
print('blind/wing convex ledger: 2079 integer checks; local(30,-538)/(5,-89); 42102, 6933, 7171; genuine123/Fano budgets 144/504 PASS')
