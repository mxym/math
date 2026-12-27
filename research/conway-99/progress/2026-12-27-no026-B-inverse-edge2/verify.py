from itertools import product
# Signed Hoffman scalar transfer, all admissible orientations.
for eta in (-1,1):
 def hprod(s,v): return -3-(7*s-eta*7*v)//2
 assert hprod(-4,0)==11 and -7+4==-3
 assert hprod(-3,eta)==11 and -7+3==-4
for heavy in (False,True):
 bb=0 if heavy else 2; blind_each=0 if heavy else 1; common=2 if heavy else 1
 assert (9+9-bb)+4-2*blind_each>17
 assert 13+11-(bb+2*blind_each+blind_each+common)>17
 assert bb+2*blind_each+common<=5
assert 3*11-3*5>17
print('PASS genuine B/edge-2 inverse, light/heavy negative-site budgets')
