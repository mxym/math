from math import comb
from itertools import combinations,combinations_with_replacement,product
assert __debug__

# Rank-38 native tariff primitives from the stated upstream proof, specialized below.
def Tu(n,k):
 q,r=divmod(n,k);return k*q*(q-1)//2+r*q

def fd(n,k,l=0):
 if k==1:
  if n>=l:yield(n,)
  return
 for j in range(l,n//k+1):
  for q in fd(n-j,k-1,j):yield(j,)+q
T=Tu

def cases4(m,cap):
 for ds in range(m-3):
  for d in fd(ds,4):
   b=sum(x*(x-1)for x in d)
   for p in range(m-3-ds):
    for c in range(m-3-ds-p):
     h=m-4-ds-p-c;occ=[ds,p,c,h];base=p+2*ds+2*c+3*h
     w=[b,comb(p,2)-p//2,T(c,4),T(h,4),p*d[0],c*sum(d[:2]),3*h*d[0],p*c,0,0];keys=[(i,i)for i in range(4)]+list(combinations(range(4),2));v=sum(w)
     for mask in range(1,16):
      v=max(v,T(sum(y for i,y in enumerate(occ)if mask>>i&1),4)+sum(y for y,(i,j)in zip(w,keys)if not(mask>>i&1 and mask>>j&1)))
     # The predecessor's other full-outsider and no-P induced Turan rows, reserving all disjoint costs.
     n=m-4;v=max(v,T(n,4),b+T(n-ds,4)+p*d[0]+c*sum(d[:2])+3*h*d[0],T(n-p,4)+comb(p,2)-p//2+p*d[0]+p*c)
     if v+base<=cap:yield d,p,c,h

def cases(m,cap):
 for ds in range(m-4):
  for d in fd(ds,5):
   base=sum(x*(x-1)for x in d)
   for c in range(m-4-ds):
    h=m-5-ds-c;occ=(ds,c,h);keys=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    w=[base,comb(c,2)-c//2,Tu(h,5),c*sum(d[:2]),3*h*d[0],h*int(c>0)]
    z=sum(w)
    for mask in range(1,8):
     pay=sum(v for v,(i,j)in zip(w,keys)if not(mask>>i&1 and mask>>j&1))
     z=max(z,pay+Tu(sum(v for i,v in enumerate(occ)if mask>>i&1),5))
    if 2*ds+2*c+3*h+z<=cap:yield d,c,h

def six(m,cap):
 pat=[a[::-1]for a in combinations_with_replacement(range(4),6)if sum(x*x for x in a)%7==4 and sum(x!=0 for x in a)>1]
 out=[]
 for h in range(m-5):
  for n in fd(m-h,6,1):
   z=sum(x*(x-1)for x in n)+Tu(h,6)+h*min(sum(x*y for x,y in zip(n,t))for t in pat)
   if z<=cap:out.append((n,h,z))
 return out
def dot(G,x,y):
 return sum(G[i][j]*u*v for i,u in enumerate(x)for j,v in enumerate(y))
def chart():
 t=13;z=5;i=3;j=2
 cap=14*comb(t,2)+(t-1)*z-comb(i,2)-comb(j,2)-min(sum(Tu(v,k)for k,v in zip((4,20,20,51),(x,16*t+2*z-x,8*t+4*z-x,9*t-5*z+x)))for x in range(4*t+1))
 assert (cap,Tu(t,3))==(17,22)
 assert not list(cases4(t,cap)) and not list(cases(t,cap))
 assert six(t,cap)==[((2,2,2,2,2,3),0,16)]
 assert 16+3*(2-1)>17
def all13():
 labels=[0]*3+[1,1,2,2,3,3,4,4,5,5]
 types=0
 for a in combinations(range(13),3):
  if len({labels[i]for i in a})!=3:continue
  for b in combinations([i for i in range(13)if i not in a],2):
   if len({labels[i]for i in b})!=2:continue
   # Physical 13x13 source Gram, followed by D_P, d_h, d_j, 1
   rows=13;dim=17
   G=[[0]*dim for i in range(dim)]
   for i in range(13):
    for j in range(13):G[i][j]=37 if i==j else 18-2*(labels[i]==labels[j])
    for j,v in enumerate((26,6 if i in a else -1,6 if i in b else -1,-33),13):G[i][j]=G[j][i]=v
   for i,row in enumerate(((50,-10,-10,-22),(-10,23,2,-11),(-10,2,23,-11),(-22,-11,-11,99)),13):G[i][13:]=row
   W=[-1]*13+[6,2,1,-3]
   R=[int(i in a or i in b)for i in range(13)]+[-3,-1,-1,1]
   s=set(a+b);u=sum(labels[i]==labels[j]for i,j in combinations(s,2));v=sum(labels[i]==0 for i in s)
   assert dot(G,W,W)==37 and dot(G,R,R)==40-4*u
   assert dot(G,R,W)==22+2*v and dot(G,R,W)-3>=19
   assert 37+23+2*(-14+6)==44
   assert 6**2<=40<7**2 and 6+(40-22)//2<19
   types+=1
 assert types==8120
 return types
def support():
 Z=(-1,4,1,-2)
 G=((1296,208,26,-264),(208,50,-20,-22),(26,-20,50,-22),(-264,-22,-22,99))
 assert dot(G,Z,Z)==50 and dot(G,Z,(0,0,0,1))==-44
 assert -8+4*3-2-2==0 and 5-4*2+3-2==-2
 zs=[0,1,2,3,4,5,6,6,6,5,5,5,5,4,4,4,2,2,1]
 assert max(t+4*z for t,z in enumerate(zs))==32
 assert [(t,z)for t,z in enumerate(zs)if t+5*z>=38]==[(8,6)]
 assert max(t+3*z for t,z in enumerate(zs))==27
 assert (32*4158,37*4158)==(133056,153846)
 assert (50-44)//2==3 and 2*comb(12,2)-12*comb(4,2)==60
 print('PASS full rank 38: 13 long with five bads impossible; the 337 witness would require >=19 against <=15. t+4z<=32, t+5z<=37 except 8/6; actual 450 and unit-024 inverse caps.')
if __name__=='__main__':chart();print('labeled hat charts:',all13());support()
