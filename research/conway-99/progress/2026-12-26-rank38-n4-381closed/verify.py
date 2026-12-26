#!/usr/bin/env python3
from fractions import Fraction as F
# The five exact slopes are the displayed coefficients of the predecessor duals.
U0=F(121337,11334)+2*F(56749,5667)-2*F(141659,15112)
assert 11<=U0<12
def price(L,L0):return 381000000+130200*L+744792*L0
assert price(18,11)>390861061
U1=F(47893,11334)+2*F(56749,5667)-2*F(141659,15112)+4*F(854,5667)
assert 6<=U1<7
assert price(13,11)>390861061
g=F(320328,637)+2*F(7200,91)-F(17424,91)+2*F(634,13)
assert g>264*4+20*6-(2*264+2*88)
print('PASS',U0,U1,'L<=12; two independent and two edged positive shores; impossible gap',g,'>',472)
