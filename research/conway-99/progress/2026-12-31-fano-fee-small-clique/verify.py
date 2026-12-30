from itertools import product,combinations_with_replacement
cases=[]
n=27
for T in (31,32):
 for a in range(T+1):
  for d in range((T-a)//2+1):
   for c in range(n*(n-1)//2-a-d+1):
    L=a+c+d
    if L<60:continue
    R=486+54*a+72*d-36*L
    if R>=0:cases.append((T,L,a,c,d,T-a-2*d,R))
assert cases==[(31,60,31,29,0,0,0),(32,60,30,29,1,0,18),(32,60,31,29,0,1,0),(32,60,32,28,0,0,54),(32,61,32,29,0,0,18)]
assert 14*n%9==0 and 7*18//9==14
assert all(c+d-nu>n//2 for T,L,a,c,d,nu,R in cases if L==60)
vals=[(27+2*x*y*z-3*(x*x+y*y+z*z))%7 for x,y,z in combinations_with_replacement((4,5),3)]
assert vals==[4,2,1,3]
print('PASS five integer cells, four nonsingular three-station determinants',vals,'and at least 28 uncharged heavy pairs on the extremal cells')
