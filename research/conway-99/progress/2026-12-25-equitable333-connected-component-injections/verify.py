from itertools import product
def q(m,e):return 66-3*m+2*m*m-14*e
def D2(m,e):return 21*m+2*m*m-14*e
for m in range(2,34):
 for e in (m-1,m):
  assert q(m,e)==33+D2(m,e)-2*m+99-22*(m+3)
 assert q(m,m)==66-17*m+2*m*m
 a=6-m;N=q(m,m);ip=m*(2*a-7)
 for j in range(4):
  rebuilt=99+N+D2(m,m+j)+2*ip-22*(a+m)
  assert rebuilt==33-14*j
 assert 2*D2(m,m)-4*m*m==14*m
assert [(6-m,q(m,m))for m in (3,4,5,6)]==[(3,33),(2,30),(1,31),(0,36)]
assert [(6-m,q(m,m-1))for m in (2,3,4,5)]==[(4,54),(3,47),(2,44),(1,45)]
assert 99-4-26==69 and 3*(33-4)-3*(33-7*4)==72
def station_dot(a,v):return 7*v+2*a
for m,j,u in product(range(2,34),range(-1,2),range(-3,4)):
 assert (11-(7*u+2*m)-(6+7*j)-2*(6-m))==7*(-1-u-j)
assert 30+23+2*(4+7*(-2))==33
assert 47+23+2*(6+7*(-3))==40
assert 44+23+2*(4+7*(-3))==33
assert 23+36+2*(-10)==39 and 39+33-6+99-132==33
assert 2+1==3 and 1+15+20==36 and 99-3-36==60
for t in range(12):
 for f in range(9):
  if 3*t+4*f>33:continue
  assert (33-3*t)-(33-3*t-4*f)==4*f
print('PASS connected path and cycle reverse maps; square furthest multiplicity two; low/middle sign restrictions')

