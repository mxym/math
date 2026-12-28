from itertools import product
S=(-4,-2,-1,0,1,2,4)
def z2(m,products): return 42-12*m+2*sum(products)
assert [j for j in S if z2(3,[1,1,j])>=14 and z2(3,[1,1,j])!=18]==[2]
assert z2(4,[1,1,1,2,2,2])==12
assert [j for j in S if z2(4,[1,1,1,2,2,j])>=14 and z2(4,[1,1,1,2,2,j])!=18]==[4]
assert z2(4,[1,1,1,2,2,4])==16 and 16+1+1+2-14==6
for t in range(10):
    cand=[b+2*c for a,b,c in product(range(t+1),repeat=3) if a+2*b+3*c==t]
    assert max(cand)==(2*t)//3
print('PASS: path-2 -> Fano; star impossible; path-3 impossible; 3B<=160D')
