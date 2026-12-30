from fractions import Fraction as F
R=(53,77,83,106,154,166,169,212)
from collections import Counter
assert Counter(sum((u&v).bit_count()-1 for v in R if u!=v and v>>j&1) for u in R for j in range(8) if u>>j&1)=={2:16,3:16}
def profiles(pp):
 return [(m,r,e,z,j,k,b,u)for m in (0,1)for r,e,z,j,k in pp for b in range(max(0,3*r-12),min(k,3*r//2)+1)for u in range(min(r,3*r-2*b)+1)]
def target(rec,pp):
 den,h,k,bd,bnloss,emax,fmax,name,lo,hi=rec;assert den>0 and (emax,fmax)==(8,32) and len(k)==5 and len(h)==8 and min(h)>=0
 tags=profiles(pp)
 def S(a,b):return sum(t*v for t,v in zip(a,b))
 def residual(n,aa,bb):return n*den-S(k,aa)-S(h,bb)
 def price(m,r):
  if name=='M'or name.startswith('Mdiv'):return m*r
  if name=='r2mark':return m*int(r>=2)
  raise ValueError(name)
 ww=[residual(price(m,r),(1,r,m,b-4*e,u),(-z,-j,3*e-t,-2*e,-e,0,e,-2*e)) for m,r,e,z,j,t,b,u in tags]
 bp=residual(0,(0,0,0,-4,0),(0,0,3,0,0,-1,1,0));assert bd==max(0,-min(ww))and bnloss==max(0,-bp)
 out=[]
 for i in range(8):
  o,D,g,b0,b1,b2,E,Fano=[F(j==i)for j in range(8)]
  a=(-693*o,-32*D,-g/2,0,-16*D);b=(2*b0,b1,b2,E,5*D,3*Fano,2079*o-28*D,9*D)
  z=(-S(a,k)-S(b,h)-693*bd*o-3*bnloss*Fano)/den
  if name.startswith('Mdiv'):z-=int(name[4:])*D
  out.append(z)
 return out

