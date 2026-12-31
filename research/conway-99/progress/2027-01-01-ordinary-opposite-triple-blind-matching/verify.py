from itertools import product
rows=list(product(range(3),repeat=3))
def weights(l):return sum(k+int(k==2) for k in l)
r0=[l for l in rows if sum(l)>=2 and weights(l)==4]
r1=[l for l in rows if sum(l)>=2 and weights(l)==1]
assert len(rows)==27 and len(r0)==6 and all(sorted(l)==[0,1,2] for l in r0)
assert not r1
assert min(sum(l.count(2)for l in choice) for choice in product(r0,repeat=3))==3>2
assert [(9-5*e)//2 for e in (0,1)]==[4,2] and 9-5*2<0
print('PASS: 27 rows; adjacent special row 0; nonadjacent 6 row orders, all 216 triples cost 3>2; floor caps 4,2.')
