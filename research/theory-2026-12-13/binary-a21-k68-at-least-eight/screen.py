
from functools import lru_cache
from math import isqrt
assert __debug__
def pos(n):return max(0,n)
def fits(d,e,n,u):
    return u>=0 and abs(d)<=e*n and d*d<=e*u
def turan(n,m):
    a,b=divmod(n,m)
    return m*a*(a-1)//2+a*b
@lru_cache(None)
def penalty(s,r):
    d=next(d for d in range(s+1)if turan(s-d,5)<=r)
    d3=next(u for u in range(d,s+1)if turan(s-u,4)<=r or 2*(s-u-5)<=r)
    return d,d3
def profiles(E):
 assert 0<=E<=7
 q=2*E
 for h in range(0,37,2):
  w=36-h
  for f in range(1+w//5):
   for j in range(4*f,w-f+1):
    for i in range(w-f-j+1):
     for k in range(w-f-j-i+1):
      t=w-f-j-i-k
      b=3*i+2*j+k-f
      e=96-h-3*b-q
      if b%2 or e<0:continue
      P=42+3*b+3*h
      N=j+2*k-4*f
      L=min(i*min(15,(28+e)//4)+j*min(10,(22+e)//4),
            (22*j+28*i+isqrt(e*(i+j)*(i+j+20)))//4)
      for l in range(t+((t^N)&1),min(N,3*t)+1,2):
       R=N-l
       for z in range(min(j-4*f,k*2,R//2)+1):
        for d in range(min((j-4*f-z)//2,R//2-z)+1):
         J=j-4*f-z-2*d
         C=min(t+J,(l+4*J)//3,l-t+J)
         F=min(k,R-z-2*d)
         G=3*k+F+min(z,F)*(int(e>=4)+int(e>=8))
         if 4*h+L+C+G<P:continue
         m=i+j+min(z,F)
         if pos(4*(P-4*h-C-3*k-F)-22*j-28*i)**2>e*max((i+j)*(i+j+20),m*(m+20)-24*(m-i-j)):continue
         for A in range(max(0,P-L-C-G),4*h+1):
          for y in range(q+1):
           DH=20*h-4*A-2*y
           for r in range(pos(y-E),y//2+1):
            c=y-2*r
            v=E-y+r
            d2,d3=penalty(h//2,r)
            if k*d2>3*c or k*d2+t*d3>4*c:continue
            if not fits(DH,e,h,h*(h+4)-8*pos(2*A-P)-8*r):continue
            if not fits(2*e-DH,e,w,w*(w-16)+12*b-8*pos(P-2*A)-8*v):continue
            for x in range(max(0,P-A-L-G),min(C,P-A)+1):
             B=P-A-x
             for u in range(q-y+1):
              D=10*t-4*x-2*u
              T=t*(t-16)+12*l-8*pos(u-E)
              n=w-t
              H=2*e-DH-D
              U=n*(n+20)-12*(j+2*k+4*f-l)-8*pos(2*B-P)-8*pos(q-y-u-E)
              if not fits(D,e,t,T)or not fits(H,e,n,U):continue
              if pos(D*H-e*(t*n-12*l))**2>(e*T-D**2)*(e*U-H**2):continue
              if k*d2+t*d3>3*c+min(u,c):continue
              need=14-E-v+min((r+2)//3,2)
              yield h,i,j,k,t,f,e,l,z,d,need,v,A,y,r,c,x,u,B,q-y-u



def bound(R,penalty=True):
 h,i,j,k,t,f,e,l,z,d,need,v,A,y,r,c,x,u,B,Q=R
 assert i==d==0 and z<=1
 if f:
  assert (f,j,k,t)==(2,8,0,0)
  return 2
 J=j-z
 assert l>=J+z and (l-J-z)%2==0
 L=min(j*min(10,(22+e)//4),(22*j+isqrt(e*j*(j+20)))//4)
 D=4*k+z*(int(e>=4)+int(e>=8))+L-B
 m=(l-J-z)//2
 assert D>=0
 val=-1
 for loops in range(m+1):
  for a in range(min(m-loops,D)+1):
   for b0 in range(m-loops-a+1):
    cycles=(k-z-2*m-3*loops+a-b0)//6
    if cycles<0:continue
    nr=m-loops-a-b0
    rank=max((nr+2)//3,(x-J-2*(m-nr)-z+1)//2)
    val=max(val,t+loops+nr-2*rank*int(penalty)+cycles*2)
 return val

if __name__=='__main__':
 with open('profiles.txt','w') as out:
  print('E h i j k t f e l z d D0 v A y r c x u B Q bound',file=out)
  print('E assignments z1 stars raw gap')
  for E in range(8):
   R=list(profiles(E))
   G=[]
   for row in R:
    b=bound(row)
    print(E,*row,b,file=out)
    G.append(b-row[10])
   # raw: number NOT yet excluded if the rank subtraction is disabled
   print(E,len(R),sum(p[8]for p in R),sum(p[5]>0 for p in R),
            sum(bound(p,False)>=p[10]for p in R),max(G))
   assert max(G)<0
 print('VERIFIED')
