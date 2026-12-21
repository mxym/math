from itertools import product
def squared(m,j,k,l,e):
 G=((8*m*m+14*m,16*m,15*m,-22*m),(16*m,116-14*e,44,-44),(15*m,44,30,-22),(-22*m,-44,-22,99));v=(1,j,k,l)
 return sum(v[a]*G[a][b]*v[b] for a,b in product(range(4),repeat=2)),2*m+4*j+2*k-9*l
for e in range(7):
 for m,j,k,l,charge,t in [(6,1,-4,1,-1,11),(4,1,-3,1,-3,41),(2,1,-2,0,4,64),(5,1,-3,1,-1,25)]:
  assert squared(m,j,k,l,e)==(t-14*e,charge)
print('four exact station sums and their charges: PASS')
