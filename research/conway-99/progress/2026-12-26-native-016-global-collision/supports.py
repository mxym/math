from math import comb
def rootedcost(m):
 q,r=divmod(16*m,99)
 return max(0,(99*q*q+(2*q+1)*r-(14*m+2*m*m)+3)//4,(32*m-comb(m,2)-442+5)//6)
def cost(m):
 return max((m*(m-1)*rootedcost(h)+h*(h-1)-1)//(h*(h-1))for h in range(2,m+1))
def upper(s):
 P={(0,0,0):0}
 for e in range(43):
  for k,o,z in [(k,o,z)for (ee,k,o),z in P.items()if ee==e]:
   for m in range(2,min(33,44-e)+1):
    y=o+cost(m)
    if y<=2*s:
     key=e+m-1,k+1,y;P[key]=max(P.get(key,-1),z+comb(m,2))
 best=0
 for(e,k,o),z in P.items():
  r=44-e;cap=15*r*(r+2)//(46-r)
  if r<16:cap=min(cap,15*r//(16-r))
  if e+k+cap>=346+8*s:best=max(best,z)
 return best
if __name__=='__main__':
 z=[upper(s)for s in range(10)]; assert z==[181,196,211,231,231,231,231,210,210,210]
 print('PASS no125 two-supports:',z)
