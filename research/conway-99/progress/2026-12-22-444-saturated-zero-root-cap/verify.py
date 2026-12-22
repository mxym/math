from math import comb
def balanced(v,s):
 assert 0<=s and v>0
 q,r=divmod(s,v)
 return v*comb(q,2)+r*q
def admissible(T,u):
 for n3 in range(T+1):
  for n2 in range(T-n3+1):
   n1=3*u-3*n3-2*n2;n0=T-n1-n2-n3;e=n2+3*n3
   if min(n0,n1)<0 or e>comb(u,2):continue
   if balanced(u,2*e)+balanced(44,8*u)+max(n2,balanced(55-u,6*u-2*e))<=u*(u-1)-e:
    yield n0,n1,n2,n3
def bound(T):
 return max([0]+[u for u in range(1,T+1)if list(admissible(T,u))])
if __name__=='__main__':
 assert [bound(T)for T in range(12)]==[0,0,0,1,1,2,2,3,4,4,5,6]
 assert list(admissible(11,6))==[(0,4,7,0)]
 print('T=0..11:',*[bound(T)for T in range(12)])
