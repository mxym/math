# Items (real rank, F7 Cartan rank, oriented roots, type). No external packages.
types=[(n,n-int((n+1)%7==0),n*(n+1),'A'+str(n)) for n in range(1,23)]+[(n,n,2*n*(n-1),'D'+str(n)) for n in range(4,12)]
D=[[(0,()) for c in range(39)] for p in range(55)]
for p in range(1,55):
 for c in range(1,39):
  D[p][c]=max([(0,())]+[(w+D[p-a][c-b][0],(t,)+D[p-a][c-b][1]) for a,b,w,t in types if a<=p and b<=c])
assert D[54][38]==(840,('A20','A20'))
print('maximum oriented roots, component types:',D[54][38])
print('projective lines:',840//2,'nonzero words:',3*840)
