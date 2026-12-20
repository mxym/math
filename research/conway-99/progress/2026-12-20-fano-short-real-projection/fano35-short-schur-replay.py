import sympy as s,itertools
fixtures=[[37,3,[13,12,7,10,11,8,9,2,5,6,3,4,1,0],[7,5,6,1,2,1,2,6,3,4,4,3,5,7],[3,5,7,2,7,4,4,1,1,3,5,6,2,6],[[1,6,1,0,3],[2,1,6,0,3],[3,7,1,0,3],[6,7,6,3,8],[6,7,1,12,13]]],[60,0,[13,12,7,11,10,8,9,2,5,6,4,3,1,0],[7,6,5,1,2,1,3,5,2,4,3,4,6,7],[5,1,2,2,7,4,3,7,6,5,1,4,6,3],[[1,6,1,0,3],[1,6,6,0,3],[3,3,6,0,3],[5,4,4,3,9],[5,7,5,12,13]]],[508,28,[10,12,7,9,8,6,5,2,4,3,0,13,1,11],[1,6,3,1,2,7,7,3,4,5,2,4,6,5],[4,1,3,5,7,6,5,7,1,2,2,4,6,3],[[1,6,3,0,4],[3,3,1,0,4],[3,5,5,0,4],[4,6,0,3,10],[7,7,5,12,13]]]]
T0=[t for h,t in enumerate(itertools.combinations(range(7),3))if 2908840579>>h&1]
for g,id,ma,pp,nn,feet in fixtures:
 m=s.Matrix(14,14,lambda i,j:int(ma[i]==j));T=s.Matrix(7,14,lambda i,j:int(i in T0[j]));P=s.Matrix(7,14,lambda i,j:int(pp[j]==i+1));N=s.Matrix(7,14,lambda i,j:int(nn[j]==i+1));B=s.Matrix(7,7,lambda i,j:int((i+1)&(j+1)).bit_count()%2)
 Y=s.zeros(43)
 for i,j,E in [(0,7,B),(0,29,P),(7,29,N),(14,29,T)]:Y[i:i+E.rows,j:j+E.cols]=E;Y[j:j+E.cols,i:i+E.rows]=E.T
 Y[29:43,29:43]=m;D=27*s.eye(43)-9*Y+s.ones(43);ids=list(range(28))+list(range(29,42));d=D.extract(ids,ids);di=d.inv(method='DM')
 X=s.eye(14)[:,:13];X[13,:]=-s.ones(1,13);H=X.T@(63*s.eye(14)-21*m-7*T.T@T-9*(P.T@P+N.T@N)-3*(P.T@B@N+N.T@B.T@P))@X;h=H.inv(method='DM')
 W=X.T@(3*P.T@(3*s.eye(7)).row_join(B)+3*N.T@B.T.row_join(3*s.eye(7)));W=W.row_join(7*X.T@T.T).row_join(21*X.T)
 rows=[]
 for p,n,z,i,j in feet:
  p-=1;n-=1;v=sum((W[:,q]for q in [p,n+7,z+14,i+21,j+21]),s.zeros(13,1));ft=[p,n+7,z+14,i+29,j+29,21,22];u=s.Matrix([1-9*int(j in ft)for j in ids]);rows.append((p,n,z,v,u))
 for p,n,z,v,u in rows:
  for pp,nn,zz,w,t in rows:
   a=1-(u.T@di@t)[0];sig=3*int(p==pp)+3*int(n==nn)+B[p,nn]+B[pp,n];b=s.Rational(3,7)*(-2-3*sig-7*int(z==zz)-(v.T@h@w)[0]);assert a==b
 r=d.det(method='domain-ge')/H.det(method='domain-ge');assert r==s.Rational(3**80,4*7**8);print(g,id,'25 rational Schur checks; determinant ratio exact')

