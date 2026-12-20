"""Standard-library exact 27 x 27 determinant and rank modulo 3."""
B=[[((i&j).bit_count()%2)for j in range(1,8)]for i in range(1,8)]
def G(i,j):
 if i>j:return G(j,i)
 if i<7:return 10*int(i==j)if j<7 else 2-B[i][j-7]if j<14 else 2
 if i<14:return 10*int(i==j)if j<14 else 2
 return 12*int(i==j)+2
I=[i for i in range(29)if i not in(13,28)];M=[[G(i,j)for j in I]for i in I]
A=[w[:]for w in M];last=1
for k in range(26):
 p=A[k][k];assert p>0
 for i in range(k+1,27):
  for j in range(k+1,27):
   v=p*A[i][j]-A[i][k]*A[k][j];assert v%last==0;A[i][j]=v//last
 last=p
d=A[26][26];assert d==2**35*3**13*7**11
A=[[v%3 for v in w]for w in M];h=0
for j in range(27):
 k=next((i for i in range(h,27)if A[i][j]),None)
 if k is None:continue
 A[h],A[k]=A[k],A[h];A[h]=[x*A[h][j]%3 for x in A[h]]
 for i in range(h+1,27):A[i]=[(v-A[i][j]*x)%3 for v,x in zip(A[i],A[h])]
 h+=1
assert h==14
print('fixed row Gram determinant',d,'= 2^35*3^13*7^11, rank mod3 =',h,'; exactly 13 elementary factors of valuation one')
