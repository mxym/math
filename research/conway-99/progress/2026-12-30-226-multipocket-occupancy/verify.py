from itertools import product
def ch(a):return a*(a-1)//2
# All formal local vertex rows up through maximum physical degree, and up to eleven distinct endpoints.
for h,r,w,z in product(range(15),range(12),range(2),range(2)):
 assert ch(r+h-1-w-z)==ch(h-1)+(2-h)*(w+z)+w*z+r*(h-1-w-z)+ch(r)
def ub(s,k,m):return s*s-23*s+153+k-ch(k-1)+m*(s+2*k-29)+(15-s)*ch(m)
tests={9:[(1,2,-2),(2,3,-1)],10:[(0,2,-11),(1,2,-5),(2,3,-5),(2,2,0)],11:[(0,2,-12),(1,2,-6),(2,2,-1),(3,3,-1)]}
for s,ts in tests.items():
 for k,m,v in ts: assert ub(s,k,m)==v
 for d in range(11,22):
  # direct Gram for [b1,b2,K_B,d_x], including nonzero charge of K_B
  M=[[26,26-d,-15,11],[26-d,26,-15,11],[-15,-15,99+2*s*s-25*s,2*(s-9)],[11,11,2*(s-9),23]]
  a=[1,1,1,-1];cost=sum(a[i]*a[j]*M[i][j] for i,j in product(range(4),repeat=2))
  assert cost==158+2*s*s-29*s-2*d and (cost>=11*(s-6))==(d<=(s-10)**2+12)
 assert 2*s-s-7==s-7>0
assert 54*8+18*14==684 and 3*3+15*6==99
for t in range(5):
 n=(9-t,40+3*t,30-3*t,t);assert sum(a*b for a,b in zip(n,(10,9,16,4)))==930-27*t
 assert sum(a*b for a,b in zip(n,(0,9,16,4)))==840-17*t
caps=[]
for n5,n4,n3 in product(range(2),range(8),range(15)):
 n2=44-10*n5-6*n4-3*n3;n1=110-2*n2-3*n3-4*n4-5*n5
 n=(77-n1-n2-n3-n4-n5,n1,n2,n3,n4,n5)
 if min(n)<0:continue
 assert sum(n)==77 and sum(i*u for i,u in enumerate(n))==110 and sum(ch(i)*u for i,u in enumerate(n))==44
 caps.append((sum(a*b for a,b in zip(n,(11,10,9,16,21,18))),n))
assert max(caps)==(825,(0,55,11,11,0,0))
print('720 local binomial rows; 10 endpoint bounds; 33 direct Gram costs;',len(caps),'022 censuses; 684/99, 930/840 and 825+1 PASS')
