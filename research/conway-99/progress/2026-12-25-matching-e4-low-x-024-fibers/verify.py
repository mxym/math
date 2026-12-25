from itertools import product
assert 5*3-2*7==1
assert 9*26-6*8+24==210
for j in range(1,9):
 assert 9*(26-7*j)-6*8+24==21*(10-3*j)
 assert ((10-3*j)>=-10)==(j<=6)
for m in range(2,60):
 C=m*(m-1)//2
 for v in product(range(2),repeat=5):
    p1,p2,p3,p5,p6=v;p4=C-sum(v)
    if p4<0:continue
    xs=(p1,p2,p3,p4,p5,p6)
    q=10*m+2*sum((10-3*j)*n for j,n in enumerate(xs,1))
    assert q==2*(9*p1+6*p2+3*p3-m*(m-6)-3*p5-6*p6)
print("PASS: native Bezout, actual Gram, integer distance range and full signed pair price.")
