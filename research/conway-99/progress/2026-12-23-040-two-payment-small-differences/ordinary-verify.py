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
def independent(mask,link,square=False):
 # p=0, old double neighbours 1,2. Independent splits on R=3,4,5,6.
 # Optional opposite pairs 3--6 and 4--5. Remaining negative seats pair to zero seats.
 n=19+int(square)
 Q=[(3,4),(5,6),(3,5),(4,6)]
 E0=[(0,i) for i in range(1,15)]+[(15+j,i) for j,pair in enumerate(Q) for i in pair]+[(15+2*j,16+2*j) for j in range(2) if mask>>j&1]
 if square:E0 +=[(1,19),(2,19)]
 pairs=[(3,6),(4,5)]
 elig=set(range(1,7))
 for j,(a,b) in enumerate(pairs):
  if link>>j&1:E0.append((a,b));elig-={a,b}
 pool=iter(range(7,15))
 E0.extend((a,next(pool)) for a in sorted(elig));E0.extend(zip(pool,pool))
 E={tuple(sorted(e)) for e in E0}
 def y(i):
  v=[0]*n;v[0]=1;v[1]=v[2]=-1
  for r in Q[2*i]:v[r]=-1
  v[15+2*i]=1;v[16+2*i]=-1
  if square:v[19]=1
  return v
 yy,zz=y(0),y(1)
 w=[2,-2,-2,-1,-1,-1,-1]+[0]*12+([2] if square else [])
 T=[[28 if i==j else -8 if (min(i,j),max(i,j)) in E else 1 for j in range(n)]+[yy[i],zz[i]] for i in range(n)]
 T +=[yy+[F(20,63),F(10,63)], zz+[F(10,63),F(20,63)]]
 b=w+[F(20,63),F(20,63)]
 I=list(range(1,n+2));z=solve([[T[i][j] for j in I] for i in I],[b[i] for i in I])
 assert all(sum(T[i][j]*v for j,v in zip(I,z))==b[i] for i in range(n+2))
 return 40-63*sum(b[i]*v for i,v in zip(I,z))

def repeated(tipedge,link,square=False,dot=10):
 # R=(3,4) negative in BOTH y,z; (5,6) negative in BOTH complements.
 # Ordinary: s=16 is y,z lift site. t=15 is common complement-lift site.
 n=17+int(square)
 E0=[(0,i) for i in range(1,15)]+[(15,3),(15,4),(16,5),(16,6)]
 if tipedge:E0.append((15,16))
 if square:E0.extend(((1,17),(2,17)))
 elig=set(range(1,7))
 for j,(a,b) in enumerate(((3,5),(4,6))):
  if link>>j&1:E0.append((a,b));elig-={a,b}
 pool=iter(range(7,15));E0.extend((a,next(pool)) for a in sorted(elig));E0.extend(zip(pool,pool));E={tuple(sorted(e)) for e in E0}
 if square: # the other positive double w is on W only; t,s are ODD and need not miss it!
  pass
 yy=[1,-1,-1,-1,-1,0,0]+[0]*8+[0,-1]+([1] if square else [])
 w=[2,-2,-2,-1,-1,-1,-1]+[0]*8+[-1,-1]+([2] if square else [])
 T=[[28 if i==j else -8 if (min(i,j),max(i,j)) in E else 1 for j in range(n)]+[yy[i],yy[i]] for i in range(n)]
 T +=[yy+[F(20,63),F(dot,63)], yy+[F(dot,63),F(20,63)]]
 b=w+[F(20,63),F(20,63)]
 I=list(range(1,n+2));z=solve([[T[i][j] for j in I] for i in I],[b[i] for i in I])
 assert all(sum(T[i][j]*v for j,v in zip(I,z))==b[i] for i in range(n+2))
 return 40-63*sum(b[i]*v for i,v in zip(I,z))

for sq,want in ((False,F(6364,1003)),(True,F(6068,1125))):
 vals=[independent(m,e,sq) for m in range(4) for e in range(4)];assert max(vals)==want;print('independent square=',sq,'max',max(vals),'PASS')
r=[repeated(m,e) for m in range(2) for e in (0,1,3)];assert max(r)==F(6806,1649) and max(repeated(m,3) for m in range(2))<0
print('repeated max',max(r),'PASS')
