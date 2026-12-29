from fractions import Fraction as F
from itertools import combinations
from math import lcm
def ref(M):
 X=[[F(x) for x in a] for a in M]; nr=len(X);r=0;p=[]
 for j in range(len(X[0])):
  k=next((h for h in range(r,nr)if X[h][j]),None)
  if k is None:continue
  X[k],X[r]=X[r],X[k];a=X[r][j];X[r]=[q/a for q in X[r]]
  for i in range(nr):
   if i!=r and X[i][j]:
    a=X[i][j];X[i]=[s-a*t for s,t in zip(X[i],X[r])]
  r+=1;p.append(j)
  if r==nr:break
 return p,X
def underlying(m):
 E=[(i,j)for k,(i,j)in enumerate(( (i,j)for j in range(10)for i in range(j)))if m>>k&1];assert len(E)==15
 z=[[0]*39 for i in range(39)]
 def put(i,j):z[i][j]=z[j][i]=1
 for i in range(7):
  for j in range(7):
   if(j-i)%7 not in (0,1,3):put(i,j+7)
 for i,j in enumerate([2,4,5,6,0,0,1,1,3,3]):put(29+i,0);put(29+i,7+j)
 for i,j in ((5,6),(7,8),(4,9)):put(29+i,29+j)
 for k,e in enumerate(E):
  for j in e:put(14+k,29+j)
 return z,E
def derive(a,b,c):
 g,E=underlying(15423328747583);k=[[a*(i==j)+b+c*x for j,x in enumerate(q)]for i,q in enumerate(g)];p=ref([u[:29]for u in k[:29]])[0];n=len(p)
 Y=[k[i][29:]for i in p];inv=[u[n:]for u in ref([[k[i][j]for j in p]+y for i,y in zip(p,Y)])[1]]
 G=[[k[i+29][j+29]-sum(Y[t][i]*inv[t][j]for t in range(n))for j in range(10)]for i in range(10)]
 # difference of blind columns v1-v2 belongs to eigenvalue a on the 15 blind subspace. diagonal/product invariants preserved except the incidence-dot-product.
 beta=F(-c*c,a);H=[[v-beta*(i!=j and ((i,j)in E or(j,i)in E)) for j,v in enumerate(q)]for i,q in enumerate(G)];den=lcm(beta.denominator,*(v.denominator for q in H for v in q));print('base',a,'r',n,'den',den,'beta',beta,'max',max(abs(den*v)for q in H for v in q))
 out=[int(den*beta)]+[int(den*v) for q in H for v in q];return out
if __name__=='__main__':
 with open('bases.txt','w')as f:
  for s in ((27,1,-9),(44,-2,11)):print(*derive(*s),file=f)

