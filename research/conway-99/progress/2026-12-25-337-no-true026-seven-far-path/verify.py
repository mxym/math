from itertools import combinations, permutations, product
sq=lambda r,e:105-13*r+2*r*r-14*e
assert [sq(r,r) for r in range(4,8)]==[29,20,15,14]
assert sq(7,6)==28
pairs=list(combinations(range(4),2));good=0
for miss in pairs:
    for seq in permutations([edge for edge in pairs if edge!=miss]):
        d=[sum(i in s for s in seq) for i in range(4)]
        for x,y in product(range(4),repeat=2):
            if not all(d[i]+(x==i)+(y==i)==3 for i in range(4)):continue
            assert x!=y and set((x,y))==set(miss);good+=1
assert good==1440
for c,k in product(range(2),range(3)):
    if 1+c+2*k<=2: assert k==0
assert 1+4<6
print('PASS: all 1,440 saturated labelled endpoint/interior assignments, degree tariff and 5<6')
