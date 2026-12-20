"""Two exact finite checks: (i) 49 projected-label matrix mod 7, (ii) old 28-coordinate determinant."""
from itertools import product
F=list(product(range(1,8),repeat=2));B=lambda a,b:(a&b).bit_count()%2
A=[[(12-9*(int(p==q)+int(n==m))-3*(B(p,m)+B(q,n)))%7 for q,m in F]for p,n in F];k=0;piv=[]
for j in range(49):
 a=next((i for i in range(k,49)if A[i][j]),None)
 if a is None:continue
 A[k],A[a]=A[a],A[k];u=pow(A[k][j],-1,7);A[k]=[u*x%7 for x in A[k]]
 for i in range(k+1,49):A[i]=[(v-A[i][j]*w)%7 for v,w in zip(A[i],A[k])]
 piv.append(F[j]);k+=1
assert k==5;print('rank of the 49-label matrix mod 7:',k,'pivot labels:',piv)
# indices 0..6 positive, 7..13 negative, 14..28 triple sites. Omit the final triple point, index 28.
def adj(i,j):
 if i>j:return adj(j,i)
 return B(i+1,j-6)if 0<=i<7 and 7<=j<14 else 0
A=[[27*int(i==j)+1-9*adj(i,j)for j in range(28)]for i in range(28)];last=1
for k in range(27):
 p=A[k][k];assert p>0
 for i in range(k+1,28):
  for j in range(k+1,28):
   v=p*A[i][j]-A[i][k]*A[k][j];assert v%last==0;A[i][j]=v//last
 last=p
det=A[-1][-1];assert det==3**67*7**7;print('det of 28-by-28 physical principal block of 63P_full:',det,'=3^67*7^7; unscaled local valuation = -21')
