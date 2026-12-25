def det(B):
 B=[list(row)for row in B];n=len(B);last=1;s=1
 for i in range(n-1):
  j=next((q for q in range(i,n)if B[q][i]),None)
  if j is None:return 0
  if j!=i:B[i],B[j]=B[j],B[i];s=-s
  p=B[i][i]
  for j in range(i+1,n):
   for k in range(i+1,n):
    a=B[j][k]*p-B[j][i]*B[i][k];assert a%last==0;B[j][k]=a//last
  last=p
 return s*B[-1][-1]
