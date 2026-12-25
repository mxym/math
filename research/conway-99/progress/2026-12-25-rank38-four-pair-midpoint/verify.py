from itertools import product
q=7
sq={k*k%q for k in range(1,q)}
assert (1+2*4)%7 in sq and (1+2*5)%7 in sq
assert 20*30%q not in sq and 22%q==1 and 28%q==0
assert [(a,b)for a,b in product(range(q),repeat=2) if not (a*a+b*b)%7]==[(0,0)]
assert [n for n in (-10,10,6,-6)if n%7==1]==[-6]
assert 9*(56-6*9)<50 and 8*(56-6*8)//4==16
print('PASS: four-midpoint anisotropic plane, no 20/30, norm-28 side native, one class, eight signs max.')
