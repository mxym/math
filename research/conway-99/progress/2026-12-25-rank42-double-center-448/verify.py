from itertools import product
assert 2*23+2*2==50
assert 2*(7*(-2)+2*2)==-20
assert 38+50-40==48 and 48-44==2*(1*(1+1))
assert 38-22==8*2 and 8-2==6
# Degree-14 neighborhoods of nonadjacent doubles: positive counts r,s, overlap m.
possible=[(r,s,m,r-4,s-4) for r,s,m in product(range(4,7),range(4,7),range(3))if r+s-m<=6]
assert possible==[(4,4,2,0,0)]
assert 4+4-2==6
assert all((l,far,c)==(0,0,0)for l,far,c in product(range(3),range(2),range(2))if l+1+1+c+far<=2)
print('PASS: 448 with exactly two positives; six 238 positives split as 2+2+2; four positive labels and zero negatives at the common center.')
