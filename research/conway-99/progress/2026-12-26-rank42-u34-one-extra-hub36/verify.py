# Fixed-graph integer arithmetic for the projection identities.
for b in range(1,12):
 n=9*b-1
 for e in range(n*(n-1)//2+1):
  assert 21*n-14*e+2*n*n-22*b*n+99*b*b==63*b*b+175*b-19-14*e
 assert 11*n-99*b==-11 and 2*n-18*b==-2
assert 63*16+175*4-19-14*119==23
assert sum([6]*7+[7]*28)==238
assert sum([7]+[3]*7+[4]*56)==35*14-238
assert (sum([6**2]*7+[7**2]*28),sum([7**2]+[3**2]*7+[4**2]*56))==(1624,1008)
assert 36*7//2==119+7 and 36*(14-7)==63*4
for a in range(4):
 assert a*2+(7-2*a)==7
print('PASS charge-one/23 endpoint, 36+63 equitable completion and exterior fixed point arithmetic')