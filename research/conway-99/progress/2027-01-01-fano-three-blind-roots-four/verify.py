from math import comb
def allowed(m):
 out=[]
 for h in range(m//2+1):
  for c in range(2):
   e=60-c-12*m+2*h;l=14*m-3*m*(m-1)+2*h
   if e<=0 or e*m<l:continue
   q,r=divmod(l,e);cost=e*comb(q,2)+r*q
   if cost<=comb(m,2)+3*h:out.append((h,c))
 return out
assert not allowed(5)
assert allowed(4)==[(1,0),(1,1),(2,0),(2,1)]
print('PASS',allowed(4),allowed(5))
