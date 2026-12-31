from itertools import product
from math import comb

def shifted(n,q,x,sg):return n+23+2*sg*(7*x+2*q)
def dual(n,q,s,t,j,e):return n+21*j+2*j*j-14*e+t*2*(7*s+2*q*j)
def defv(v):return v*v+v
def check():
 assert shifted(24,0,2,-1)==19 and shifted(38,0,3,-1)==19
 assert shifted(35,3,-2,1)==42 and shifted(32,2,2,-1)==19
 assert [shifted(32,2,x,1)for x in (-2,-3)]==[35,21] and shifted(35,3,1,-1)==32
 assert [shifted(33,1,x,-1)for x in (2,3)]==[24,10] and shifted(33,1,-3,1)==18
 assert [dual(33,1,-4,+1,2,e)for e in (1,0)]==[21,35]
 assert shifted(38,0,2,-1)==33 and shifted(33,1,1,-1)==38
 assert [dual(38,0,4,-1,2,e)for e in (0,1)]==[32,18] and [dual(32,2,2,-1,2,e)for e in (0,1)]==[38,24]
 # Allowed types after the proven restrictions: mark counts give the shell coefficients.
 for G,H,F in product(range(4),repeat=3):
  # G = unit232, H=335, F=unit133
  G232=G+H;G133=F+5*G+4*H
  assert 11*F+10*(5*G+4*H)==11*G133-5*G232+H
  assert G*comb(5,2)+H*comb(4,2)==10*G232-4*H
 trials=0
 for z in product(range(3),repeat=6):
  a,b,c,d,e,h=z
  N=[[a,b,c],[b,d,e],[c,e,h]]
  parts=[(i,j,N[i][j])for i,j in product(range(3),repeat=2)]
  m0,m1,m2,m11,m21=[sum(f(i,j)*k for i,j,k in parts) for f in (lambda i,j:1,lambda i,j:i,lambda i,j:comb(i,2),lambda i,j:i*j,lambda i,j:comb(i,2)*j)]
  assert z==(m0-2*m1+2*m2+m11-2*m21+h,m1-2*m2-m11+3*m21-2*h,m2-m21+h,m11-4*m21+4*h,m21-2*h,h)
  trials+=1
 assert 21*4+2*16-14*4==60 and (60-64)//2==-2
 assert (99-4-40-4,4*10,4)==(51,40,4) and 4*4+2*3+4*4==38
 print('PASS charged translates, 64 source census tests,',trials,'symmetric moment inversions, and the physical double-square count.')
if __name__=='__main__':check()
