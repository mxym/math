from itertools import combinations
for g,z,expected in [(17111710956,[0,-2,2,1,-1,0,0,0,0],-486),(17112227564,[0,-3,3,1,-1,0,0,0,0],-162)]:
 H=[[22 if i==j else -5 if g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1 else 4 for j in range(9)]for i in range(9)]
 a=0;h=sum(z[i]*H[a][i] for i in range(9))
 q1=27*sum(z[i]*z[j]*H[i][j] for i in range(9) for j in range(9))+h*h
 B=[(i,j,1 if H[i][j]==-5 else 8) for i,j in combinations(range(9),2) if a in (i,j)]
 assert sum(m for i,j,m in B)==22
 q2=sum(m*(9*(z[i]+z[j])-2*sum(z))**2 for i,j,m in B)
 assert q1-q2==expected<0
 print('PASS',g,'positive budget',q1,'actual cost',q2,'difference',q1-q2)
