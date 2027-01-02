from itertools import product
B=lambda u,v:(u[0]*v[1]+u[1]*v[0]+u[2]*v[2]+u[3]*v[3])%7
def table():
 E=(1,0,0,0);V=[v for v in product(range(7),repeat=4)if B(v,v)==2 and next((x for x in v if x),0)in(1,2,3)]
 phi=(0,1,2,-4,4,-2,-1);N=[[-20 if i==j else (0,4,1,-2,2,-1,-4)[B(v,w)]for j,w in enumerate(V)]for i,v in enumerate(V)]
 C=[[16 if i==j else phi[B(v,w)]for j,w in enumerate(V)]for i,v in enumerate(V)]
 for i,r in enumerate(C):assert all(sum(map(int.__mul__,r,t))==392*(i==j)for j,t in enumerate(N))
 a=[phi[B(E,v)]for v in V];w=[(0,20,12,4,-4,-12,-20)[B(E,v)]for v in V]
 assert all(7*z==sum(map(int.__mul__,a,r))for z,r in zip(w,N)) and sum(map(int.__mul__,a,w))==1372
 U=[]
 for x,y in product(range(7),repeat=2):
  v=((6*(2-x*x-y*y))%7,3,x,y); assert B(v,v)==2 and B(E,v)==3
  sign=1 if v in V else -1;u=V.index(tuple((sign*k)%7 for k in v));U.append((u,sign))
 print(*w)
 for u,s in U:print(u,*[s*x for x in N[u]],*[-s*t*N[u][v]for v,t in U])
 for i,r in enumerate(N):print(*[x+56*(i==j)for j,x in enumerate(r)])
if __name__=='__main__':table()
