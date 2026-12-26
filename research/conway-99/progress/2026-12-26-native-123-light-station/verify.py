from fractions import Fraction as F
assert 4*(66+66)-F(3,2)*(20-4)==504
assert min(4*(68+68)-5,4*(68+68)-F(3,2)*20)==514
assert 6930-16*402<504
assert 6930-16*417<4*68
assert all(4*(140-2*r-4)-F(3,2)*(20-r)>=384 for r in range(21))
assert 6930-16*410<384
print('PASS 016 marking degrees 2/4: thresholds 402,410,417.')
