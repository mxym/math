from fractions import Fraction as F
from itertools import combinations

def solve(a,b):
 t=[list(map(F,r))+[F(y)] for r,y in zip(a,b)]
 for j in range(len(a)):
  ii=next(i for i in range(j,len(t)) if t[i][j]);t[j],t[ii]=t[ii],t[j]
  x=t[j][j];t[j]=[v/x for v in t[j]]
  for i in range(len(t)):
   if i!=j and t[i][j]:
    x=t[i][j];t[i]=[v-x*w for v,w in zip(t[i],t[j])]
 return [r[-1] for r in t]
def calc(mask,square=False):
 # p=0; opposite W doubles a,b=1,2; four W singletons 3..6.
 # Six zero mates 7..12, and 13-14 are the final link edge. The six tips are 15..20.
 n=21+int(square)
 Q=[(3,4),(5,6),(3,5),(4,6),(3,6),(4,5)]
 E={tuple(sorted(e)) for e in ([(0,i) for i in range(1,15)]+[(i,i+6) for i in range(1,7)]+[(13,14)]+[(15+j,i) for j,pair in enumerate(Q) for i in pair]+[(15+2*j,16+2*j) for j in range(3) if mask>>j&1])}
 if square:E.update([(1,21),(2,21)])
 def y(i):
  v=[0]*n;v[0]=1;v[1]=v[2]=-1
  for r in Q[2*i]:v[r]=-1
  v[15+2*i]=1;v[16+2*i]=-1
  if square:v[21]=1
  return v
 yy,zz=y(0),y(1)
 w=[2,-2,-2,-1,-1,-1,-1]+[0]*14+([2] if square else [])
 T=[[28 if i==j else -8 if (min(i,j),max(i,j)) in E else 1 for j in range(n)]+[yy[i],zz[i]] for i in range(n)]
 T+= [yy+[F(20,63),F(10,63)], zz+[F(10,63),F(20,63)]]
 b=w+[F(20,63),F(20,63)]
 # p is determined by its complete link since the fields have eigenvalue -4.
 I=list(range(1,n+2));z=solve([[T[i][j] for j in I] for i in I],[b[i] for i in I])
 assert all(sum(T[i][j]*v for j,v in zip(I,z))==b[i] for i in range(n+2))
 return 40-63*sum(b[i]*v for i,v in zip(I,z))
if __name__=='__main__':
 r=[calc(i) for i in range(8)]
 assert r==[F(3827,654),F(6296216,1042719),F(6296216,1042719),F(8140,1307),F(21271,3664),F(1448920,242271),F(1448920,242271),F(9916,1611)]
 print('all:',*[str(v) for v in r],'; max',max(r),' < ',F(156,25));assert max(r)<F(156,25)
 s=[calc(i,True) for i in range(8)]
 print('square:',*[str(v) for v in s],'; max',max(s),' vs ',F(46,9))
 assert max(s)==F(39542344,7845653) and max(s)<F(46,9)
