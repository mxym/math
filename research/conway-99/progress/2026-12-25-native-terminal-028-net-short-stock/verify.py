from itertools import product
rows=((19835,23191),(13507,16875),(5925,7614))
cap=(466,452)
assert tuple(tuple(b-2*u for b,u in zip(row,cap))for row in rows)==((18903,22287),(12575,15971),(4993,6710))
for j,count in product((0,1,2,'untouched'),range(3)):
 if j=='untouched' and count or j!='untouched' and not count or j==2 and count>1:continue
 assert count==2-2*(j=='untouched')-(j==2)-(j in(0,1)and count==1)
print('PASS single physical native stock: 932/904 and remaining actual rows 18903/22287, 12575/15971, 4993/6710')
