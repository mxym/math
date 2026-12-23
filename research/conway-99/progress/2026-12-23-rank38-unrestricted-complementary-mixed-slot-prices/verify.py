from math import comb
def beta(a,k):
 if k == 0: return 0 if a == 0 else 10**9
 q,r=divmod(a,k)
 return k*(q*(q-1)//2)+q*r
def cap(n,l):
 ans=0
 for m in range(1,l+1):
  if n<4 or 4*m>comb(n,3) or 6*m>n*(n-1): continue
  for e in range(min(2*m,m*(m-1)//2)+1):
   if beta(4*m,n)+beta(2*e,m)+beta(4*m-2*e,l-m)+e <= m*(m-1):
    ans=m;break
 return ans
if __name__=='__main__':
 out=[cap(n,n+22)for n in range(4,13)]
 print(out)
 assert out==[1,1,3,5,8,12,15,18,22]
