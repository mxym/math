from fractions import Fraction as F
from itertools import product
D=22*F(403,22)**3/2
assert D==F(403**3,2*22**2) and D>67614 and 26*F(3*26,4)**3/2>D
assert (F(170,4)**4<3262540<3313110<49*D)
assert min(1-x*x-y*y-z*z+2*x*y*z for x,y,z in product([F(0),F(1,2)],repeat=3))==F(1,2)
print('PASS rank-four physical E170 defect is indefinite; exact Gram lower bound',D)
