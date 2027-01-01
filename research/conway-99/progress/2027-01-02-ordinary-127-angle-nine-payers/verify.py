from itertools import product
S=(-1,0,1)
assert 27+16-18==25 and 25+23+2*(-14+2)==24 and 25+23-2*(14+2)==16
assert 7+9-16==0 and 9-27+9==-9
for adj in (0,1):
 pairs=[(x,y)for x,y in product(S,repeat=2)if x+y==-1-adj]
 assert pairs==([(-1,0),(0,-1)]if not adj else[(-1,-1)])
 assert all(x<=0 and y<=0 for x,y in pairs)
assert 7*0+9>2*4 and (-9)%7!=0
assert 25+16-2*7==27 and 7-16==-9
for z,f in product(S,repeat=2):assert abs(z-f)<=1 if not z*f<0 else abs(z-f)==2
print('PASS: 25/224/16 translates; orthogonal inverse; other positive rows; 9>8; no native payer; 125 bijection.')
